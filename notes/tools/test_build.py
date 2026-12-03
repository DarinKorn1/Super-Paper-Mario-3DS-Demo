"""Build the Dolphin test worktree (spm-decomp-test, branch test/dolphin). Never touches spm-decomp.

usage: python -I notes/tools/test_build.py sanity       matching build; must pass the checksum (identical to the original)
       python -I notes/tools/test_build.py nonmatching  configure --non-matching and link (hybrid files included)

Copies the resulting main.dol to spm-decomp-test/build/dolphin/<mode>/main.dol (build/ is git-ignored: game code,
never commit or upload it). Prints at most the last 30 lines of any failing step.
"""
import shutil
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
t = root / 'spm-decomp-test'
mode = sys.argv[1] if len(sys.argv) > 1 else ''
if mode not in ('sanity', 'nonmatching'):
    sys.exit(__doc__)
br = subprocess.run(['git', 'branch', '--show-current'], cwd=t, capture_output=True, text=True).stdout.strip()
if br != 'test/dolphin':
    sys.exit(f'REFUSED: spm-decomp-test is on {br!r}, not test/dolphin')


def run(cmd, timeout=3600):
    r = subprocess.run(cmd, cwd=t, capture_output=True, text=True, errors='replace', timeout=timeout)
    if r.returncode != 0:
        out = (r.stdout + r.stderr).splitlines()
        first = next((i for i, x in enumerate(out) if x.startswith('FAILED:')), max(0, len(out) - 30))
        print('\n'.join(out[first:first + 30]))
        sys.exit(f'FAILED: {" ".join(map(str, cmd))} (exit {r.returncode})')
    return r


run([sys.executable, 'configure.py'] + (['--non-matching'] if mode == 'nonmatching' else []), timeout=600)
run(['ninja'])
dol = t / 'build/EU0/main.dol'
if mode == 'sanity':
    r = subprocess.run([str(t / 'build/tools/dtk.exe'), 'shasum', '-c', 'config/EU0/build.sha1'], cwd=t,
                       capture_output=True, text=True, errors='replace', timeout=600)
    print(r.stdout.strip()[-300:])
    if r.returncode != 0:
        sys.exit('FAILED: checksum')
out = t / 'build/dolphin' / mode
out.mkdir(parents=True, exist_ok=True)
shutil.copy2(dol, out / 'main.dol')
print(f'OK: {out / "main.dol"} ({dol.stat().st_size} bytes)')
