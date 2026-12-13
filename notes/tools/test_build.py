"""Build the Dolphin test worktree (spm-decomp-test, branch test/dolphin). Never touches spm-decomp.

usage: python -I notes/tools/test_build.py sanity       matching build; must pass the checksum (identical to the original)
       python -I notes/tools/test_build.py nonmatching  configure --non-matching and link (hybrid files included)
       ... [--out NAME]   copy to build/dolphin/NAME/main.dol instead of build/dolphin/<mode>/main.dol

Copies the resulting main.dol to spm-decomp-test/build/dolphin/<mode>/main.dol (build/ is git-ignored: game code,
never commit or upload it). Prints at most the last 30 lines of any failing step.
"""
import os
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
if not br.startswith('test/dolphin'):
    sys.exit(f'REFUSED: spm-decomp-test is on {br!r}, not test/dolphin')


def run(cmd, timeout=3600):
    r = subprocess.run(cmd, cwd=t, capture_output=True, text=True, errors='replace', timeout=timeout)
    if r.returncode != 0:
        out = (r.stdout + r.stderr).splitlines()
        first = next((i for i, x in enumerate(out) if x.startswith('FAILED:')), max(0, len(out) - 30))
        print('\n'.join(out[first:first + 30]))
        sys.exit(f'FAILED: {" ".join(map(str, cmd))} (exit {r.returncode})')
    return r


# padding edits object files in place and ninja does not notice: drop the ones padded by the last run so they are compiled afresh
padded = t / 'build/padded.txt'
if padded.exists():
    for rel in padded.read_text(encoding='utf-8').split():
        (t / rel).unlink(missing_ok=True)
    padded.unlink()
run([sys.executable, 'configure.py'] + (['--non-matching'] if mode == 'nonmatching' else []), timeout=600)
run(['ninja'])
if mode == 'nonmatching':  # keep later data 32-byte aligned (graphics data), then link again
    # only units this branch really builds as hybrids (Equivalent); hybrid/ also holds leftovers of earlier runs, and padding a
    # linked Matching unit moves all later data (the game then misbehaves even with no C swapped in)
    cfg = (t / 'configure.py').read_text(encoding='utf-8')
    hybrids = [h for h in sorted((t / 'hybrid').rglob('*.s'))
               if f'Object(Equivalent, "{h.relative_to(t / "hybrid").with_suffix(".c").as_posix()}"' in cfg]
    for h in hybrids:
        obj = t / 'build/EU0/src' / h.relative_to(t / 'hybrid').with_suffix('.o')
        with padded.open('a', encoding='utf-8') as fh:
            fh.write(obj.relative_to(t).as_posix() + '\n')
        print(run([sys.executable, '-I', str(root / 'notes/tools/pad_object.py'), str(obj)]).stdout.strip())
    os.utime(t / 'build/EU0/main.elf', (1, 1))  # older than its inputs: link again
    run(['ninja'])
dol = t / 'build/EU0/main.dol'
if mode == 'sanity':
    r = subprocess.run([str(t / 'build/tools/dtk.exe'), 'shasum', '-c', 'config/EU0/build.sha1'], cwd=t,
                       capture_output=True, text=True, errors='replace', timeout=600)
    print(r.stdout.strip()[-300:])
    if r.returncode != 0:
        sys.exit('FAILED: checksum')
out = t / 'build/dolphin' / (sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else mode)
out.mkdir(parents=True, exist_ok=True)
shutil.copy2(dol, out / 'main.dol')
if (t / 'build/EU0/main.elf').exists():  # dolphin_test.py needs the addresses of builds that move data
    shutil.copy2(t / 'build/EU0/main.elf', out / 'main.elf')
print(f'OK: {out / "main.dol"} ({dol.stat().st_size} bytes)')
# relF.rel refers to main.dol's code and data by fixed address, so it is rebuilt against every new main.dol and must
# go on the test disc with it (files/rel/relF.bin, LZ10-compressed), or relF reads moved data once a save is loaded.
rel = t / 'build/EU0/relF/relF.rel'
r = subprocess.run([sys.executable, '-I', str(root / 'notes/tools/nlzss_compress.py'), str(rel), str(out / 'relF.bin')],
                   capture_output=True, text=True, timeout=600)
if r.returncode != 0:
    sys.exit('FAILED: compressing relF.rel: ' + (r.stdout + r.stderr).strip()[-300:])
chk = out / 'relF.check'
r = subprocess.run([str(t / 'build/tools/dtk.exe'), 'nlzss', 'decompress', str(out / 'relF.bin'), '-o', str(chk)],
                   capture_output=True, text=True, timeout=600)
same = r.returncode == 0 and chk.exists() and chk.read_bytes() == rel.read_bytes()
chk.unlink(missing_ok=True)
if not same:
    sys.exit('FAILED: relF.bin does not decompress back to relF.rel')
print(f'OK: {out / "relF.bin"} (round trip checked)')
