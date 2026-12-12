"""Cleanup track, link test. Works only in the worktree spm-decomp-cleanup (branch cleanup/work); never touches spm-decomp.

usage: python -I notes/tools/cleanup_link.py base               build the branch as it is and check both checksums
       python -I notes/tools/cleanup_link.py flip a.c b.c ...   flip the named files to Matching in configure.py, build, check checksums
       python -I notes/tools/cleanup_link.py reset               restore configure.py from git (undo a flip)
Prints one summary line per step and at most about 15 lines of the first error.
"""
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
dec = root / 'spm-decomp-cleanup'


def run(cmd, timeout=3600):
    return subprocess.run(cmd, cwd=dec, capture_output=True, text=True, errors='replace', timeout=timeout)


if run(['git', 'branch', '--show-current']).stdout.strip() != 'cleanup/work':
    sys.exit('REFUSED: spm-decomp-cleanup is not on cleanup/work')
mode = sys.argv[1] if len(sys.argv) > 1 else ''
if mode == 'reset':
    run(['git', 'checkout', '--', 'configure.py'])
    sys.exit('configure.py restored')
if mode not in ('base', 'flip'):
    sys.exit(__doc__)
if mode == 'flip':
    p = dec / 'configure.py'
    c = p.read_bytes()
    for f in sys.argv[2:]:
        c, n = re.subn(rb'Object\(NonMatching, "' + re.escape(f.encode()) + rb'"\)', f'Object(Matching, "{f}")'.encode(), c)
        if n != 1:
            sys.exit(f'REFUSED: {f} is not a NonMatching entry in configure.py')
    p.write_bytes(c)
r = run([sys.executable, 'configure.py'], timeout=600)
if r.returncode:
    sys.exit('configure failed: ' + (r.stdout + r.stderr)[-600:])
b = run(['ninja'])
if b.returncode and 'build/EU0/ok' not in (b.stdout + b.stderr):
    tail = [l for l in (b.stdout + b.stderr).splitlines() if l.strip() and not re.match(r'\[\d+/\d+\]', l)]
    print('\n'.join(tail[-15:]))
    sys.exit('BUILD FAILED')
# a checksum mismatch stops ninja at the `ok` step; the dol and rel are built, so report the checksums below
s = run([str(dec / 'build/tools/dtk.exe'), 'shasum', '-c', 'config/EU0/build.sha1'], timeout=600)
plain = re.sub(r'\x1b\[[0-9;]*m', '', s.stdout + s.stderr)
sums = dict(re.findall(r'(main\.dol|relF\.rel): (\w+)', plain))
print('checksums: ' + ', '.join(f'{k} {sums.get(k, "MISSING")}' for k in ('main.dol', 'relF.rel')))
