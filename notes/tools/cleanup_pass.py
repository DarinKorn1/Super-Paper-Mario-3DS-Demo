"""Cleanup track: systematic data-range pass for fully exact files (worktree spm-decomp-cleanup only).

For each NonMatching file with no NOT_DECOMPILED stub left, work out where the compiled object's constants and data sit in the ORIGINAL main.dol
(search the compiled section bytes, relocation words masked, near the labels the file uses), add those ranges to the unit in splits.txt, flip the file to
Matching, build, and keep the change only if main.dol and relF.rel both stay OK. Failing sections are dropped one at a time. Prints one line per file.

usage: python -I notes/tools/cleanup_pass.py [--dry] [file.c ...]     (no names: every eligible file)
--dry only prints the ranges it would add, builds nothing. Needs a build of spm-decomp-cleanup (build/EU0/src/*.o, build/EU0/asm).
"""
import re
import struct
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
dec = root / 'spm-decomp-cleanup'
BIN = dec / 'build/binutils'
DSEC = ('.rodata', '.data', '.sdata', '.sdata2')
BSEC = ('.bss', '.sbss')
dry = '--dry' in sys.argv
names = [a for a in sys.argv[1:] if not a.startswith('--')]


def run(cmd, **kw):
    return subprocess.run(cmd, cwd=dec, capture_output=True, text=True, errors='replace', **kw)


# original image, by address
raw = (dec / 'orig/EU0/sys/main.dol').read_bytes()
offs, addrs, sizes = struct.unpack('>18I', raw[0:72]), struct.unpack('>18I', raw[72:144]), struct.unpack('>18I', raw[144:216])
regions = [(addrs[i], sizes[i], offs[i]) for i in range(18) if sizes[i]]


def image(lo, hi):
    out = bytearray(hi - lo)
    for a, s, o in regions:
        x0, x1 = max(a, lo), min(a + s, hi)
        if x0 < x1:
            out[x0 - lo:x1 - lo] = raw[o + x0 - a:o + x1 - a]
    return bytes(out)


syms = {}
starts = {s: [] for s in DSEC + BSEC}
for line in (dec / 'config/EU0/symbols.txt').read_text(encoding='utf-8', errors='replace').splitlines():
    m = re.match(r'(\S+) = (\.\w+):0x([0-9A-Fa-f]+); // type:(\w+) size:0x([0-9A-Fa-f]+)', line)
    if m and m.group(2) in starts:
        syms[m.group(1)] = (m.group(2), int(m.group(3), 16), int(m.group(5), 16))
        starts[m.group(2)].append(int(m.group(3), 16))
asm = {p.stem: p.read_text(encoding='utf-8', errors='replace') for p in (dec / 'build/EU0/asm').glob('*.s') if not p.stem.startswith('auto_')}
users = {}
for unit, text in asm.items():
    for t in set(re.findall(r'\b([A-Za-z_]\w*)(?:@(?:ha|l|sda21))?\b', text)):
        if t in syms:
            users.setdefault(t, set()).add(unit)


def compiled(stem, sec):
    """(bytes, set of relocation offsets) of a section of the compiled object, or (None, set())."""
    obj = dec / f'build/EU0/src/{stem}.o'
    d = run([str(BIN / 'powerpc-eabi-objdump.exe'), '-s', '-j', sec, str(obj)]).stdout
    buf = {}
    for ln in d.splitlines():
        m = re.match(r' ([0-9a-f]+) ((?:[0-9a-f]{1,8} ?){1,4})', ln)
        if m:
            o = int(m.group(1), 16)
            data = bytes.fromhex(''.join(m.group(2).split()))
            buf[o] = data
    if not buf:
        return None, set()
    end = max(o + len(b) for o, b in buf.items())
    out = bytearray(end)
    for o, b in buf.items():
        out[o:o + len(b)] = b
    r = run([str(BIN / 'powerpc-eabi-readelf.exe'), '-r', str(obj)]).stdout
    rel, cur = set(), None
    for ln in r.splitlines():
        m = re.match(r"Relocation section '\.rela?(\.\w+)'", ln)
        if m:
            cur = m.group(1)
        elif cur == sec and re.match(r'^[0-9a-f]{8} ', ln):
            rel.add(int(ln[:8], 16))
    return bytes(out), rel


def find(stem, sec):
    """Return (start, end) in the original for the compiled section, or None / 'ambiguous'."""
    data, rel = compiled(stem, sec)
    if not data:
        return None
    mine = [syms[t][1] for t in users if users[t] == {stem} and syms[t][0] == sec]
    near = [a for t in users if stem in users[t] and syms[t][0] == sec for a in [syms[t][1]]]
    if not near:
        return None
    lo, hi = min(near) - 0x400, max(near) + 0x400 + len(data)
    win = image(lo, hi)
    hits = []
    L = len(data)
    mask = [i for i in range(L) if not any(r <= i < r + 4 for r in rel)]
    for p in range(0, len(win) - L + 1):
        if all(win[p + i] == data[i] for i in mask[:8]) and all(win[p + i] == data[i] for i in mask):
            hits.append(lo + p)
    if len(hits) > 1 and mine:
        own = [h for h in hits if any(h <= a < h + L for a in mine)]
        hits = own if len(own) == 1 else hits
    if len(hits) == 1:
        return hits[0], hits[0] + L
    return 'ambiguous' if hits else None


def bss_range(stem, sec):
    size = run([str(BIN / 'powerpc-eabi-size.exe'), '-A', str(dec / f'build/EU0/src/{stem}.o')]).stdout
    c = {m.group(1): int(m.group(2)) for m in re.finditer(r'^(\.\w+)\s+(\d+)', size, re.M)}.get(sec, 0)
    mine = sorted((syms[t][1], syms[t][2]) for t in users if users[t] == {stem} and syms[t][0] == sec)
    if not c or not mine:
        return None
    lo, hi = mine[0][0], max(a + s for a, s in mine)
    return (lo, hi) if hi - lo == c else None


def unit_block(text, f):
    m = re.search(r'^' + re.escape(f) + r':\n((?:\t.*\n)+)', text, re.M)
    return m


def splits_text():
    return (dec / 'config/EU0/splits.txt').read_text(encoding='utf-8')


def eligible():
    cfg = (dec / 'configure.py').read_text(encoding='utf-8')
    out = []
    for f in re.findall(r'Object\(NonMatching, "([\w.]+\.c)"\)', cfg):
        p = dec / 'src' / f
        if p.exists() and 'NOT_DECOMPILED' not in p.read_text(encoding='utf-8', errors='replace') and unit_block(splits_text(), f):
            out.append(f)
    return out


def checksums():
    r = run([sys.executable, str(root / 'notes/tools/cleanup_link.py'), 'flip'] + cur_files)
    m = re.search(r'checksums: main\.dol (\w+), relF\.rel (\w+)', r.stdout)
    return bool(m and m.group(1) == 'OK' and m.group(2) == 'OK'), (r.stdout + r.stderr)[-300:]


for f in (names or eligible()):
    stem = f[:-2]
    found = {}
    for sec in DSEC:
        r = find(stem, sec)
        if r:
            found[sec] = r
    for sec in BSEC:
        r = bss_range(stem, sec)
        if r:
            found[sec] = r
    show = ', '.join(f'{s} {"ambiguous" if r == "ambiguous" else f"0x{r[0]:08X}-0x{r[1]:08X}"}' for s, r in found.items()) or 'nothing found'
    ok_found = {s: r for s, r in found.items() if r != 'ambiguous'}
    if dry or not ok_found:
        print(f'{f}: {show}')
        continue
    base = splits_text()
    keep = dict(ok_found)
    result = None
    while True:
        text = base
        m = unit_block(text, f)
        lines = m.group(1).rstrip('\n').split('\n') + [f'\t{s:<11} start:0x{a:08X} end:0x{b:08X}' for s, (a, b) in keep.items()]
        (dec / 'config/EU0/splits.txt').write_text(text[:m.start(1)] + '\n'.join(lines) + '\n' + text[m.end(1):], encoding='utf-8', newline='\n')
        cur_files = [f]
        run([sys.executable, str(root / 'notes/tools/cleanup_link.py'), 'reset'])
        good, tail = checksums()
        run([sys.executable, str(root / 'notes/tools/cleanup_link.py'), 'reset'])
        if good:
            result = f'LINKS with {", ".join(keep)}'
            break
        if len(keep) <= 1:
            (dec / 'config/EU0/splits.txt').write_text(base, encoding='utf-8', newline='\n')
            result = f'does not link (tried {show})'
            break
        # drop one section at a time: remember the first that makes it link
        dropped = False
        for s in list(keep):
            trial = {k: v for k, v in keep.items() if k != s}
            text = base
            m = unit_block(text, f)
            lines = m.group(1).rstrip('\n').split('\n') + [f'\t{k:<11} start:0x{a:08X} end:0x{b:08X}' for k, (a, b) in trial.items()]
            (dec / 'config/EU0/splits.txt').write_text(text[:m.start(1)] + '\n'.join(lines) + '\n' + text[m.end(1):], encoding='utf-8', newline='\n')
            good, tail = checksums()
            run([sys.executable, str(root / 'notes/tools/cleanup_link.py'), 'reset'])
            if good:
                keep, result, dropped = trial, f'LINKS after dropping {s}; kept {", ".join(trial)}', True
                break
        if dropped:
            break
        (dec / 'config/EU0/splits.txt').write_text(base, encoding='utf-8', newline='\n')
        result = f'does not link (tried {show})'
        break
    print(f'{f}: {result}', flush=True)
