"""Data-value check: find functions that are "exactly 100%" but use a wrong constant, call or variable.

usage: python -I notes/tools/check_values.py [--unit <file>.c] [--root spm-decomp] [--funcs a,b]
  no --unit: every source file of main.dol that has a compiled object.
The official % compares constant-pool LABELS, not their values. This compares the values (through hybrid_check.py) for
every function that report.json scores at exactly 100. Run after a master build. relF files are not covered.
Writes notes/phase3-queue/value-check.txt (all files) and exits 1 if any finding.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
args = sys.argv[1:]


def opt(name, default=None):
    return args[args.index(name) + 1] if name in args else default


root = here.parents[1] / opt('--root', 'spm-decomp')
unit = opt('--unit')
only = set(re.split(r',(?![^<]*>)', opt('--funcs'))) if '--funcs' in args else None
rep = json.load(open(root / 'build/EU0/report.json', encoding='utf-8'))
found, checked, files = [], 0, 0
with tempfile.TemporaryDirectory() as tmp:
    for u in rep['units']:
        module, stem = u['name'].split('/', 1)
        rel = module == 'relF'
        if module not in ('main', 'relF') or (unit and stem != Path(unit).with_suffix('').as_posix()):
            continue
        if not (root / f'build/EU0/src/{stem}.o').exists() or not (root / (f'build/EU0/relF/obj/{stem}.o' if rel else f'build/EU0/obj/{stem}.o')).exists():
            continue
        exact = [f['name'] for f in u.get('functions', [])
                 if f.get('fuzzy_match_percent', 0.0) == 100 and (not only or f['name'] in only)]
        if not exact:
            continue
        r = subprocess.run([sys.executable, '-I', str(here / 'hybrid_check.py'), stem + '.c', '--root', str(root),
                            '--funcs', ','.join(exact), '--out', tmp] + (['--rel'] if rel else []), capture_output=True, text=True)
        if r.returncode:
            sys.exit(f'hybrid_check failed on {stem}: {r.stderr.strip()[-400:]}')
        files += 1
        checked += len(exact)
        out = Path(tmp) / f'{Path(stem).name}.check.txt'
        for ln in out.read_text(encoding='utf-8').splitlines()[1:]:
            if ln.split(' ')[0] in ('VALUE', 'CALL', 'EXTERN'):
                found.append(f'{stem}.c  {ln}')
if only and unit and checked < len(only):
    sys.exit(f'CANNOT CHECK: only {checked} of {len(only)} functions of {unit} could be compared')
head = f'{checked} exact functions in {files} files checked; {len(found)} findings'
if not unit and not only:
    (here.parent / 'phase3-queue/value-check.txt').write_text(head + '\n' + '\n'.join(found) + '\n', encoding='utf-8')
print(head)
for ln in found[:30]:
    print(ln)
if len(found) > 30:
    print(f'... {len(found) - 30} more')
sys.exit(1 if found else 0)
