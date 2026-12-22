"""One Dolphin and one Azahar at a time (separate locks: the two harnesses use separate folders, so they may run together). Used by dolphin_test.py and azahar_test.py.

Used by dolphin_test.py and azahar_test.py. The locks are C:/Users/ender/SPM_harness/emulator-dolphin.lock and emulator-azahar.lock (chosen from the tool name), created atomically and holding
{"pid", "tool", "time"} of the owner. A lock whose owner process no longer exists is stale and is taken over. A second run waits (polling) up to
`wait` seconds and then gives up with a message; it never stops the other emulator.

    import emu_lock; emu_lock.acquire('dolphin_test run')    # released automatically when the script ends
    emu_lock.set_owner(pid)                                   # record mode: the Dolphin that outlives the script owns the lock
"""
import atexit
import ctypes
import json
import os
import sys
import time
from pathlib import Path

LOCK_DIR = Path("C:/Users/ender/SPM_harness")
LOCK = Path(os.environ.get("EMU_LOCK_FILE") or LOCK_DIR / "emulator.lock")  # replaced per emulator by acquire()
_mine = False


def alive(pid):
    h = ctypes.windll.kernel32.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return False
    code = ctypes.c_ulong()
    ok = ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(code))
    ctypes.windll.kernel32.CloseHandle(h)
    return bool(ok) and code.value == 259  # STILL_ACTIVE


def _write(pid, tool):
    fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    with os.fdopen(fd, 'w') as f:
        json.dump({'pid': pid, 'tool': tool, 'time': time.strftime('%Y-%m-%d %H:%M:%S')}, f)


def acquire(tool, wait=3600):
    global _mine, LOCK
    if not os.environ.get('EMU_LOCK_FILE'):
        LOCK = LOCK_DIR / ('emulator-azahar.lock' if tool.startswith('azahar') else 'emulator-dolphin.lock')  # one lock per emulator (separate folders)
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    end = time.time() + wait
    shown = False
    while True:
        try:
            _write(os.getpid(), tool)
            _mine = True
            atexit.register(release)
            return
        except FileExistsError:
            try:
                info = json.loads(LOCK.read_text(encoding='utf-8'))
            except (OSError, ValueError):
                info = {}
            if info.get('pid') == os.getpid():
                return  # this process already holds it (several runs in one script)
            if info.get('pid') and not alive(info['pid']):
                try:
                    LOCK.unlink()  # stale: its owner is gone
                except OSError:
                    pass
                continue
            if not shown:
                print(f"emulator lock held by {info.get('tool', '?')} (pid {info.get('pid', '?')}, since {info.get('time', '?')}); waiting...", flush=True)
                shown = True
            if time.time() > end:
                sys.exit('FAILED: emulator lock still held after waiting; nothing was started')
            time.sleep(15)


def set_owner(pid):
    """Hand the lock to a process that outlives this script (record mode)."""
    global _mine
    if _mine:
        info = {'pid': pid, 'tool': 'dolphin record', 'time': time.strftime('%Y-%m-%d %H:%M:%S')}
        LOCK.write_text(json.dumps(info), encoding='utf-8')
        _mine = False


def release():
    global _mine
    if _mine:
        try:
            LOCK.unlink()
        except OSError:
            pass
        _mine = False
