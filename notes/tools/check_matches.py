"""Print only the functions that are NOT exactly 100% in build/EU0/report.json.

usage: python -I notes/tools/check_matches.py [--root DIR] [sources of names]
  name ...             function names on the command line
  --list FILE          names (first word of each line)
  --commits RANGE      names from "Decompile <name>" commit subjects, e.g. master..ag/work
  --ag-results         names of rows marked matched (Yes) in <root>/notes/ag-results.md
  --in UNIT            look the names up only in this source file
  --unit UNIT          every function of one source file (to see if it can be linked)
Exit code 0 = all exactly 100% AND no wrong value (check_values.py; main.dol files). Run `ninja` in the same checkout first.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('names', nargs='*')
ap.add_argument('--root', default=str(Path(__file__).resolve().parents[2] / 'spm-decomp'))
ap.add_argument('--list')
ap.add_argument('--commits')
ap.add_argument('--ag-results', action='store_true')
ap.add_argument('--unit')
ap.add_argument('--in', dest='within')
a = ap.parse_args()
root = Path(a.root)

rep = json.load(open(root / 'build/EU0/report.json', encoding='utf-8'))
pct = {}
only = a.within or a.unit  # two files can have a function of the same name
only = only and ('relF/' if (root / 'rel' / (only if only.endswith('.c') else only + '.c')).exists() else 'main/') + (only[:-2] if only.endswith('.c') else only)
for u in rep['units']:
    if only and u['name'] != only:
        continue
    for f in u.get('functions', []):
        pct.setdefault(f['name'], []).append((u['name'], f.get('fuzzy_match_percent', 0.0)))

names = list(a.names)
if a.list:
    names += [l.split()[0] for l in open(a.list, encoding='utf-8') if l.strip()]
if a.commits:
    log = subprocess.run(['git', 'log', '--format=%s', a.commits], cwd=root, capture_output=True, text=True, check=True).stdout
    for s in log.splitlines():
        m = re.match(r'Decompile (.+)', s)
        if m:
            names += [w for w in re.split(r'[,\s]+', m.group(1)) if re.match(r'^(func_\w+|\w+_\w+|[a-z]+[A-Z]\w*)$', w)]
if a.ag_results:
    for line in open(root / 'notes/ag-results.md', encoding='utf-8'):
        c = [x.strip() for x in line.split('|')]
        if len(c) > 8 and any(x.lower().startswith('yes') for x in c[6:8]):
            names.append(c[3].strip('`'))
if a.unit:
    unit = a.unit[:-2] if a.unit.endswith('.c') else a.unit
    names += [f['name'] for u in rep['units'] if u['name'] in (f'main/{unit}', f'relF/{unit}') for f in u.get('functions', [])]

names = list(dict.fromkeys(names))
if not names:
    sys.exit('no function names to check')
bad = 0
for n in names:
    found = pct.get(n)
    if not found:
        print(f'{n}: NOT IN REPORT')
        bad += 1
        continue
    low = [(u, p) for u, p in found if p != 100.0]
    if low:
        bad += 1
        print(f'{n}: ' + ', '.join(f'{p:.2f}% ({u})' for u, p in low))
# "exact" also means the right values: the % compares constant-pool labels only
units = {}
relf_unchecked = []
for n in names:
    for u, p in pct.get(n, []):
        if p == 100.0 and u.startswith('main/'):
            units.setdefault(u[5:], []).append(n)
        elif p == 100.0 and u.startswith('relF/'):
            relf_unchecked.append(n)  # check_values does not cover relF yet: the % is label-only
for unit, fns in units.items():
    r = subprocess.run([sys.executable, '-I', str(Path(__file__).with_name('check_values.py')), '--root',
                        str(root.resolve()), '--unit', unit + '.c', '--funcs', ','.join(fns)],
                       capture_output=True, text=True, errors='replace')
    if r.returncode:
        wrong = {ln.split()[2].rstrip(':') for ln in r.stdout.splitlines() if ln.startswith(unit + '.c ')}
        bad += max(1, len(wrong))
        print('\n'.join((r.stdout + r.stderr).strip().splitlines()[:12]))
if relf_unchecked:
    print(f'NOTE: {len(relf_unchecked)} relF functions are 100% by label only; their values are not checked yet')
print(f'checked {len(names)}, not exactly 100%: {bad}')
sys.exit(1 if bad else 0)
