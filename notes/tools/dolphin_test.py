"""Boot test builds in a separate Dolphin, replay recorded input, sample memory/screenshots/log and compare.

usage: python -I notes/tools/dolphin_test.py setup               extract an EU0 disc copy, make the test user folder
       python -I notes/tools/dolphin_test.py record <build>      open the TEST Dolphin on that build, to record input
       python -I notes/tools/dolphin_test.py run <buildA> [<buildB>] [--movie FILE] [--every N]
       python -I notes/tools/dolphin_test.py smoke <build> [--seconds N]   boot without input, sample every 5 s

<build> is a folder name under spm-decomp-test/build/dolphin (original, sanity, 4-...), or a folder holding main.dol,
relF.bin and (unless main.dol is the original) main.elf.
Everything lives in C:/Users/ender/SPM_harness (outside the project; game data, never commit or upload it).
The user's own Dolphin folder and .iso files are never given to Dolphin. Only the Dolphin this script starts is closed.
Input must start from BOOT: a save state holds the code in memory and would replace the build under test.
"""
import ctypes as C
import ctypes.wintypes as W
import hashlib
import json
import re
import shutil
import struct
import subprocess
import sys
import time
import zlib
from pathlib import Path

proj = Path(__file__).resolve().parents[2]
HOME = Path.home() / 'SPM_harness'
DOLPHIN = Path.home() / 'Downloads/dolphin-2609a-x64/Dolphin-x64'
BUILDS = proj / 'spm-decomp-test/build/dolphin'
ISO_DIR = proj / 'spm-decomp-test/orig/EU0'
MOVIE = HOME / 'input/spm_test.dtm'
DISC = HOME / 'disc'
TEMPLATE = HOME / 'user'
GAME_ID = b'R8PP01'
# Sample clock: the SDK's screen-refresh count since boot. (gp->frameCounter is restored from the save, so it jumps.)
FRAME = ('@lbl_805aed8c', [0], 'u32')
GAME = ('gp', [0x14], 'u32')  # gp->frameCounter: only used to notice a frozen game
# name: (symbol, [offsets], type). Every offset but the last is added to a pointer that is then followed.
WATCH = {
    'map': ('gp', [0x44], 'str'),
    'gameSpeed': ('gp', [0x1C], 'f32'),
    'mario.x': ('@lbl_80510458', [0x5C], 'f32'),
    'mario.y': ('@lbl_80510458', [0x60], 'f32'),
    'mario.z': ('@lbl_80510458', [0x64], 'f32'),
    'pause.menuId': ('lbl_805ae930', [0x1C], 's32'),
    'pause.itemUseEvtId': ('lbl_805ae930', [0x24], 's32'),
    'pause.useItemId': ('lbl_805ae930', [0x2C], 's32'),
}
CONFIG = {
    'Dolphin.ini': {
        'Core': {'CPUThread': 'False', 'DSPHLE': 'True', 'EnableCustomRTC': 'True', 'CustomRTCValue': '0x5e0be100',
                 'OverclockEnable': 'False', 'WiimoteContinuousScanning': 'False'},
        'Interface': {'ConfirmStop': 'False', 'UsePanicHandlers': 'False'},
        'Analytics': {'Enabled': 'False', 'PermissionAsked': 'True'},
        'AutoUpdate': {'UpdateTrack': ''},
    },
    'Logger.ini': {
        'Options': {'Verbosity': '3', 'WriteToFile': 'True'},
        'Logs': {k: 'True' for k in ('MASTER', 'BOOT', 'CORE', 'CP', 'VIDEO', 'MI', 'PowerPC', 'OSREPORT',
                                     'OSREPORT_HLE', 'MOVIE', 'DVD')},
    },
}


def opt(name, default=None):
    if name not in sys.argv:
        return default
    i = sys.argv.index(name)
    value = sys.argv[i + 1]
    del sys.argv[i:i + 2]
    return value


def write_ini(path, sections):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(''.join(f'[{s}]\n' + ''.join(f'{k} = {v}\n' for k, v in kv.items()) for s, kv in sections.items()),
                    encoding='utf-8')


def setup():
    isos = list(ISO_DIR.glob('*.iso'))
    if not (DISC / 'sys/main.dol').exists():
        if len(isos) != 1:
            sys.exit(f'FAILED: expected one .iso in {ISO_DIR}')
        print('extracting a disc copy (reads the .iso, never changes it) ...')
        raw = HOME / 'extract'
        r = subprocess.run([str(DOLPHIN / 'DolphinTool.exe'), 'extract', '-i', str(isos[0]), '-o', str(raw), '-q'],
                           capture_output=True, text=True, errors='replace', timeout=1800)
        data = raw / 'DATA' if (raw / 'DATA').exists() else raw
        if not (data / 'sys/main.dol').exists():
            sys.exit('FAILED: extraction: ' + (r.stdout + r.stderr).strip()[-600:])
        data.rename(DISC)
    for name, sections in CONFIG.items():
        if not (TEMPLATE / 'Config' / name).exists():
            write_ini(TEMPLATE / 'Config' / name, sections)
    MOVIE.parent.mkdir(parents=True, exist_ok=True)
    print(f'OK: disc copy {DISC}\nOK: test user folder {TEMPLATE}\nrecording goes to {MOVIE}')


def build_dir(name):
    d = Path(name) if Path(name).is_dir() else BUILDS / name
    if not (d / 'main.dol').exists() or not (d / 'relF.bin').exists():
        sys.exit(f'FAILED: {d} needs main.dol and relF.bin')
    return d


def prepare_disc(build):
    """A disc folder per build: a copy of the pristine extraction with this build's main.dol and relF.bin."""
    d = HOME / 'discs' / build.name
    if not d.exists():
        shutil.copytree(DISC, d, ignore=shutil.ignore_patterns('*.iso', '*.wbfs', '*.rvz'))
    shutil.copy2(build / 'main.dol', d / 'sys/main.dol')
    shutil.copy2(build / 'relF.bin', d / 'files/rel/relF.bin')
    return d / 'sys/main.dol'


def symbols(build):
    """name -> address for this build. Hybrid builds move data, so they need their own main.elf."""
    table = {}
    for ln in (proj / 'spm-decomp/config/EU0/symbols.txt').read_text(encoding='utf-8', errors='replace').splitlines():
        if ' = ' in ln and ':0x' in ln:
            table[ln.split(' = ')[0]] = int(ln.split(':0x')[1].split(';')[0], 16)
    sha = lambda p: hashlib.sha1(p.read_bytes()).hexdigest()
    if sha(build / 'main.dol') == sha(DISC.parent / 'original.dol'):
        return table
    elf = build / 'main.elf'
    if not elf.exists():
        sys.exit(f'FAILED: {build} differs from the original but has no main.elf: rebuild it with test_build.py')
    nm = proj / 'spm-decomp-test/build/binutils/powerpc-eabi-nm.exe'
    out = subprocess.run([str(nm), str(elf)], capture_output=True, text=True, check=True).stdout
    real = {p[2]: int(p[0], 16) for p in (ln.split() for ln in out.splitlines()) if len(p) == 3}
    missing = [s for s, *_ in [FRAME, GAME, *WATCH.values()] if s.lstrip('@') not in real]
    if missing:
        sys.exit(f'FAILED: symbols not in {elf}: {missing}')
    return real


# ---- reading the emulated memory of our own Dolphin ----
k32, u32, gdi = C.WinDLL('kernel32', use_last_error=True), C.WinDLL('user32'), C.WinDLL('gdi32')


class MBI(C.Structure):
    _fields_ = [('Base', C.c_void_p), ('AllocationBase', C.c_void_p), ('AllocationProtect', W.DWORD),
                ('PartitionId', W.WORD), ('Size', C.c_size_t), ('State', W.DWORD), ('Protect', W.DWORD),
                ('Type', W.DWORD)]


k32.OpenProcess.restype = W.HANDLE
k32.VirtualQueryEx.argtypes = [W.HANDLE, C.c_void_p, C.POINTER(MBI), C.c_size_t]
k32.VirtualQueryEx.restype = C.c_size_t
k32.ReadProcessMemory.argtypes = [W.HANDLE, C.c_void_p, C.c_void_p, C.c_size_t, C.c_void_p]


class Memory:
    def __init__(self, pid):
        self.h = k32.OpenProcess(0x0410, False, pid)  # query information + read memory only
        self.mem1 = self.mem2 = None

    def raw(self, host, n):
        buf = C.create_string_buffer(n)
        return buf.raw if k32.ReadProcessMemory(self.h, host, buf, n, None) else None

    def find(self):
        at, info, maps = 0, MBI(), []
        while k32.VirtualQueryEx(self.h, at, C.byref(info), C.sizeof(info)):
            if info.Type == 0x40000 and info.State == 0x1000:  # committed, mapped
                maps.append((info.Base or 0, info.Size))
            at = (info.Base or 0) + info.Size
        for base, size in maps:
            if size >= 0x1800000 and self.raw(base, 6) == GAME_ID:
                self.mem1 = base
                self.mem2 = next((b for b, s in maps if b == base + 0x10000000), None)
                return True
        return False

    def read(self, addr, n):
        if 0x80000000 <= addr < 0x81800000 - n:
            return self.raw(self.mem1 + addr - 0x80000000, n)
        if self.mem2 and 0x90000000 <= addr < 0x94000000 - n:
            return self.raw(self.mem2 + addr - 0x90000000, n)
        return None

    def value(self, table, symbol, offsets, kind):
        addr = table[symbol.lstrip('@')]
        if not symbol.startswith('@'):  # the symbol is a pointer variable: follow it
            b = self.read(addr, 4)
            addr = struct.unpack('>I', b)[0] if b else 0
        b = self.read(addr + offsets[0], 32 if kind == 'str' else 4) if addr else None
        if b is None:
            return None
        if kind == 'str':
            return b.split(b'\0')[0].decode('latin-1')
        v = struct.unpack({'u32': '>I', 's32': '>i', 'f32': '>f'}[kind], b)[0]
        return round(v, 3) if kind == 'f32' else v


# ---- screenshots of our own Dolphin's render window ----
def screenshot(pid, path):
    found = []

    @C.WINFUNCTYPE(W.BOOL, W.HWND, W.LPARAM)
    def each(hwnd, _):
        owner = W.DWORD()
        u32.GetWindowThreadProcessId(hwnd, C.byref(owner))
        if owner.value == pid and u32.IsWindowVisible(hwnd):
            r = W.RECT()
            u32.GetClientRect(hwnd, C.byref(r))
            found.append((r.right * r.bottom, hwnd, r.right, r.bottom))
        return True

    u32.EnumWindows(each, 0)
    if not found or max(found)[0] == 0:
        return None
    _, hwnd, w, h = max(found)
    u32.GetDC.restype, gdi.CreateCompatibleDC.restype = W.HDC, W.HDC
    gdi.CreateCompatibleBitmap.restype, gdi.SelectObject.restype = W.HBITMAP, W.HGDIOBJ
    gdi.CreateCompatibleDC.argtypes = [W.HDC]
    gdi.CreateCompatibleBitmap.argtypes = [W.HDC, C.c_int, C.c_int]
    gdi.SelectObject.argtypes = [W.HDC, W.HGDIOBJ]
    u32.PrintWindow.argtypes = [W.HWND, W.HDC, W.UINT]
    gdi.GetDIBits.argtypes = [W.HDC, W.HBITMAP, W.UINT, W.UINT, C.c_void_p, C.c_void_p, W.UINT]
    screen = u32.GetDC(None)
    dc = gdi.CreateCompatibleDC(screen)
    bmp = gdi.CreateCompatibleBitmap(screen, w, h)
    gdi.SelectObject(dc, bmp)
    u32.PrintWindow(hwnd, dc, 3)  # client area only, full content
    head = C.create_string_buffer(struct.pack('<IiiHHIIiiII', 40, w, -h, 1, 32, 0, 0, 0, 0, 0, 0))
    pix = C.create_string_buffer(w * h * 4)
    gdi.GetDIBits(dc, bmp, 0, h, pix, head, 0)
    gdi.DeleteObject(W.HGDIOBJ(bmp))
    gdi.DeleteDC(W.HDC(dc))
    u32.ReleaseDC(None, W.HDC(screen))
    raw = pix.raw
    rgb = bytearray(w * h * 3)
    rgb[0::3], rgb[1::3], rgb[2::3] = raw[2::4], raw[1::4], raw[0::4]
    rows = b''.join(b'\0' + bytes(rgb[y * w * 3:(y + 1) * w * 3]) for y in range(h))

    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data))

    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) +
                     chunk(b'IDAT', zlib.compress(rows, 6)) + chunk(b'IEND', b''))
    return (w, h, bytes(rgb))


def log_lines(user):
    """Warnings and errors from Dolphin's log, without timestamps, with counts."""
    seen = {}
    log = user / 'Logs/dolphin.log'
    if log.exists():
        for ln in log.read_text(encoding='utf-8', errors='replace').splitlines():
            low = ln.lower()
            if ' e[' in low or ' w[' in low or 'invalid read' in low or 'invalid write' in low or 'unknown opcode' in low:
                text = ln.split(' ', 1)[1] if ' ' in ln else ln
                text = re.sub(r'0x[0-9a-fA-F]{6,}', '0x..', text)[:240]  # same warning, different address
                seen[text] = seen.get(text, 0) + 1
    return seen


def movie_frames(path):
    head = path.read_bytes()[:0x30]
    if head[:4] != b'DTM\x1a':
        sys.exit(f'FAILED: {path} is not a Dolphin recording')
    if head[0x0C]:
        sys.exit('FAILED: this recording starts from a save state; record from boot instead (stop the game first)')
    return struct.unpack_from('<Q', head, 0x0D)[0]


def emu_lock():
    """The shared one-emulator-at-a-time lock (emu_lock.py), loaded by path because python -I has no script folder on sys.path."""
    import runpy
    return runpy.run_path(str(Path(__file__).with_name('emu_lock.py')))


def play(build, out, movie, targets, limit):
    emu_lock()['acquire']('dolphin_test play')  # released when this script ends
    table = symbols(build)
    dol = prepare_disc(build)
    user = out / 'user'
    for sub in ('Config', 'Wii'):
        if (TEMPLATE / sub).exists():
            shutil.copytree(TEMPLATE / sub, user / sub)
    cmd = [str(DOLPHIN / 'Dolphin.exe'), '-u', str(user), '-b', '-e', str(dol)]
    if movie:
        cmd += ['-m', str(movie)]
    proc = subprocess.Popen(cmd, cwd=out)
    mem, samples, shots, notes = Memory(proc.pid), [], [], []
    start = time.time()
    last_frame, moved, todo, next_time = None, time.time(), list(targets or []), 5.0
    try:
        while time.time() - start < limit and (movie is None or todo):
            time.sleep(0.005)
            if proc.poll() is not None:
                notes.append(f'Dolphin closed by itself (exit code {proc.returncode})')
                break
            if mem.mem1 is None:
                if not mem.find():
                    if time.time() - start > 60:
                        notes.append('emulated memory not found within 60 s')
                        break
                    time.sleep(0.5)
                continue
            frame = mem.value(table, *FRAME)
            game = mem.value(table, *GAME)
            if game != last_frame:
                last_frame, moved = game, time.time()
            elif game and time.time() - moved > 20:
                notes.append(f'FROZEN: game frame counter stuck at {game} (screen refresh {frame}) for 20 s')
                break
            due = (frame is not None and todo and frame >= todo[0]) if movie else time.time() - start >= next_time
            if not due:
                continue
            key = todo.pop(0) if movie else int(next_time)
            next_time += 5.0
            values = {n: mem.value(table, *spec) for n, spec in WATCH.items()}
            samples.append({'at': key, 'frame': frame, 'values': values})
            shots.append(screenshot(proc.pid, out / f'{key:06d}.png'))
        if notes:
            screenshot(proc.pid, out / 'stopped.png')
    finally:
        if proc.poll() is None:
            proc.terminate()  # our own child only
            proc.wait(timeout=30)
    if movie and todo and not notes:
        notes.append(f'time limit reached with {len(todo)} sample points left')
    result = {'build': str(build), 'samples': samples, 'notes': notes, 'log': log_lines(user)}
    (out / 'result.json').write_text(json.dumps(result, indent=1), encoding='utf-8')
    return result, shots


def report(r):
    print(f'{Path(r["build"]).name}: {len(r["samples"])} samples; {len(r["log"])} distinct warnings/errors')
    for n in r['notes']:
        print('  NOTE ' + n)
    for text, count in list(r['log'].items())[:8]:
        print(f'  LOG x{count} {text[:170]}')


def compare(a, sa, b, sb):
    if not a['samples'] or not b['samples']:
        print('INVALID: a run took no samples, so nothing was compared')
        return True
    diffs, looks = [], []
    for i, (x, y) in enumerate(zip(a['samples'], b['samples'])):
        d = [f'{k} {x["values"][k]!r} -> {y["values"][k]!r}' for k in x['values'] if x['values'][k] != y['values'][k]]
        if sa[i] and sb[i] and sa[i][:2] == sb[i][:2]:
            changed = sum(p != q for p, q in zip(sa[i][2][::97], sb[i][2][::97])) / len(sa[i][2][::97])
            if changed > 0.05:
                looks.append(f'{x["at"]} ({changed:.0%})')  # view only: capture is not frame-exact
        if d:
            diffs.append(f'  at frame {x["at"]}: ' + '; '.join(d))
    if len(a['samples']) != len(b['samples']):
        diffs.append(f'  sample count {len(a["samples"])} -> {len(b["samples"])}')
    diffs += [f'  run {k + 1}: {n}' for k, r in enumerate((a, b)) for n in r['notes']]
    new = [t for t in b['log'] if t not in a['log']]
    diffs += [f'  new log line: {t[:170]}' for t in new[:8]]
    if looks:
        print('screenshots to look at (not judged): ' + ', '.join(looks[:20]))
    print('DIFFERENCES:' if diffs else 'NO DIFFERENCES in memory values, log or freeze detection')
    print('\n'.join(diffs[:25]))
    return bool(diffs)


def main():
    movie = Path(opt('--movie', MOVIE))
    every = int(opt('--every', 300))
    seconds = int(opt('--seconds', 60))
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    mode, names = sys.argv[1], sys.argv[2:]
    if mode == 'setup':
        setup()
        shutil.copy2(DISC / 'sys/main.dol', DISC.parent / 'original.dol')
        return
    if not (DISC / 'sys/main.dol').exists():
        sys.exit('FAILED: run "setup" first')
    builds = [build_dir(n) for n in names]
    u32.SetProcessDPIAware()
    if mode == 'record' and len(builds) == 1:
        dol = prepare_disc(builds[0])
        lk = emu_lock()
        lk['acquire']('dolphin_test record')
        rec = subprocess.Popen([str(DOLPHIN / 'Dolphin.exe'), '-u', str(TEMPLATE)])
        lk['set_owner'](rec.pid)  # the Dolphin window outlives this script and keeps the lock until it is closed
        print(f'TEST Dolphin opened (user folder {TEMPLATE}).\nGame to open after "Start Recording Input": {dol}\n'
              f'Export the recording to: {MOVIE}')
        return
    stamp = time.strftime('%Y%m%d-%H%M%S')
    if mode == 'smoke' and len(builds) == 1:
        out = HOME / 'runs' / f'{stamp}-smoke-{builds[0].name}'
        out.mkdir(parents=True)
        r, _ = play(builds[0], out, None, None, seconds)
        report(r)
        for s in r['samples'][-3:]:
            print(f'  {s["at"]}s frame {s["frame"]} {s["values"]}')
        print(f'files: {out}')
        return
    if mode != 'run' or not 1 <= len(builds) <= 2:
        sys.exit(__doc__)
    if not movie.exists():
        sys.exit(f'FAILED: no recording at {movie}')
    frames = movie_frames(movie)
    targets = list(range(every, frames - 60, every))
    results = []
    for i, b in enumerate(builds):
        out = HOME / 'runs' / f'{stamp}-{i + 1}-{b.name}'
        out.mkdir(parents=True)
        results.append(play(b, out, movie, targets, frames / 50 * 1.5 + 90))
        report(results[-1][0])
        print(f'  files: {out}')
    if len(results) == 2:
        sys.exit(1 if compare(results[0][0], results[0][1], results[1][0], results[1][1]) else 0)


if __name__ == '__main__':
    main()
