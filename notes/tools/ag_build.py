"""Build spm-decomp-ag (Antigravity's worktree) and check both checksums. Builds only: never commits or pushes.

usage: python -I notes/tools/ag_build.py
Refuses unless the folder is on ag/work. Use it only when Antigravity is stopped (merge routine, step 2).
Prints the last lines of a failed build, or the two checksum results.
"""
import re
import subprocess
import sys
from pathlib import Path

dec = Path(__file__).resolve().parents[2] / 'spm-decomp-ag'


def run(cmd, timeout=3600):
    return subprocess.run(cmd, cwd=dec, capture_output=True, text=True, errors='replace', timeout=timeout)


if run(['git', 'branch', '--show-current']).stdout.strip() != 'ag/work':
    sys.exit('REFUSED: spm-decomp-ag is not on ag/work')
b = run(['ninja'])
if b.returncode:
    tail = [l for l in (b.stdout + b.stderr).splitlines() if l.strip() and not re.match(r'\[\d+/\d+\]', l)]
    print('\n'.join(tail[-15:]))
    sys.exit('ninja failed')
s = run([str(dec / 'build/tools/dtk.exe'), 'shasum', '-c', 'config/EU0/build.sha1'], timeout=600)
plain = re.sub(r'\x1b\[[0-9;]*m', '', s.stdout + s.stderr)
sums = dict(re.findall(r'(main\.dol|relF\.rel): (\w+)', plain))
print('checksums: ' + ', '.join(f'{k} {sums.get(k, "MISSING")}' for k in ('main.dol', 'relF.rel')))
sys.exit(0 if sums.get('main.dol') == 'OK' and sums.get('relF.rel') == 'OK' else 1)
