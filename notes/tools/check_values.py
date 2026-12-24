"""Data-value check: find functions that are "exactly 100%" but use a wrong constant, call or variable.

usage: python -I notes/tools/check_values.py [--unit <file>.c] [--root spm-decomp] [--funcs a,b]
       python -I notes/tools/check_values.py --wip-table | --wip <branch> --unit <unit> --funcs a,b   (near-misses on wip/ branches, see below)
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
# ---------------------------------------------------------------------------------------------------------------
# --wip mode (2026-12-23, session A): value check for near-misses that live on wip/ branches.
#   check_values.py --wip-table [--root spm-decomp-nw4r]       every function of the boot-path.md tables (15.8, 14, 14 labels)
#   check_values.py --wip <branch> --unit <unit> --funcs a,b   one branch
# For each (function, branch): in the work root (detached at origin/master) take the unit's source file and the
# headers that the branch changed (relative to its merge-base with master), compile the unit (fdiff.py), run
# hybrid_check.py for that function and report CALL / VALUE / EXTERN / DUP / ALIGN findings. The root is restored.
# Needs a clean work root with build/dolphin/sanity/main.dol (the byte-identical original build). Results go to
# notes/phase3-queue/value-check-wip.txt (names and counts only).
# ---------------------------------------------------------------------------------------------------------------
def wip_mode():
    import os
    wroot = here.parents[1] / opt('--root', 'spm-decomp-nw4r')

    def git(*a, check=False):
        r = subprocess.run(['git', '-C', str(wroot), *a], capture_output=True, text=True)
        if check and r.returncode:
            sys.exit(f'git {" ".join(a)} failed: {r.stderr.strip()[-300:]}')
        return r

    if git('status', '--porcelain', '--untracked-files=no').stdout.strip():
        sys.exit(f'{wroot} is not clean: commit your work there first')
    prev = git('branch', '--show-current').stdout.strip() or git('rev-parse', 'HEAD').stdout.strip()
    git('fetch', '-q', 'origin')
    remote = set(x.strip().replace('origin/', '', 1) for x in git('branch', '-r', '--list', 'origin/wip/*').stdout.splitlines())
    jobs = []  # (function, unit, branch)
    if '--wip' in args:
        for fn in opt('--funcs').split(','):
            jobs.append((fn, opt('--unit'), opt('--wip')))
    else:
        text = (here.parents[1] / 'notes/boot-path.md').read_text(encoding='utf-8', errors='replace').splitlines()
        seen = set()
        for ln in text[482:1200]:
            m = re.match(r'^\| `([^`]+)` \| ([\w]+) \|(.*)$', ln)
            if not m:
                continue
            fn, unit, rest = m.groups()
            cols = [c.strip() for c in rest.split('|')]
            if any(c.startswith('exact') or c == 'master' for c in cols[2:4]):
                continue
            br = re.search(r'`(wip/[\w.+-]+)`', ln)
            cands = [br.group(1)] if br else [f'wip/{fn}-{k}' for k in (4, 3, 2)] + [f'wip/{fn}']  # newest revision first
            branch = next((c for c in cands if c in remote), None)
            if (fn, branch) in seen:
                continue
            seen.add((fn, branch))
            jobs.append((fn, unit, branch))
    results, details = [], []
    git('checkout', '-q', '--detach', 'origin/master', check=True)
    try:
        for fn, unit, branch in jobs:
            if not branch or branch not in remote:
                results.append(f'{fn}  {branch}  NOBRANCH')
                continue
            mb = git('merge-base', 'origin/master', f'origin/{branch}').stdout.strip()
            changed = git('diff', '--name-only', mb, f'origin/{branch}').stdout.split()
            unitfile = next((f for f in changed if re.search(rf'(^|/){re.escape(unit)}\.c$', f)), None)
            if not unitfile:
                unitfile = next((f for f in git('ls-files').stdout.split() if re.search(rf'^(src|rel)/{re.escape(unit)}\.c$', f)), None)
            if not unitfile:
                results.append(f'{fn}  {branch}  NOUNIT {unit}')
                continue
            files = sorted(set([unitfile] + [f for f in changed if f.endswith('.h')]))
            added = [f for f in files if git('cat-file', '-e', f'HEAD:{f}').returncode]
            git('checkout', '-q', f'origin/{branch}', '--', *files)
            stem = re.sub(r'^(src|rel)/', '', unitfile)[:-2]
            rel = unitfile.startswith('rel/')
            objp = wroot / 'build/EU0/src' / (stem + '.o')
            before = objp.stat().st_mtime if objp.exists() else 0
            subprocess.run([sys.executable, '-I', str(here / 'fdiff.py'), stem, fn, '--root', str(wroot), '--lines', '1'],
                           capture_output=True, text=True)
            if not objp.exists() or objp.stat().st_mtime == before:
                verdict = 'NOCOMPILE'
            else:
                with tempfile.TemporaryDirectory() as tmp:
                    r = subprocess.run([sys.executable, '-I', str(here / 'hybrid_check.py'), stem + '.c', '--root', str(wroot),
                                        '--funcs', fn, '--out', tmp] + (['--rel'] if rel else []), capture_output=True, text=True)
                    out = Path(tmp) / f'{Path(stem).name}.check.txt'
                    if r.returncode or not out.exists():
                        verdict = 'NOCHECK ' + (r.stderr.strip().splitlines() or ['?'])[-1][:100]
                    else:
                        fl = [x for x in out.read_text(encoding='utf-8').splitlines()[1:] if x.split(' ')[0] in ('VALUE', 'CALL', 'EXTERN', 'DUP', 'ALIGN', 'CONLY')]
                        bad = [x for x in fl if x.split(' ')[0] in ('VALUE', 'CALL', 'EXTERN')]
                        verdict = 'CLEAN' if not fl else (('WRONG ' if bad else 'NOTE ') + f'{len(fl)}: ' + ' || '.join(x[:110] for x in fl[:3]))
                        details.extend(f'{fn}  {branch}  {x}' for x in fl)
            results.append(f'{fn}  {branch}  {verdict}')
            print(results[-1], flush=True)
            git('reset', '-q')
            git('checkout', '-q', '--', '.')
            for f in added:
                p = wroot / f
                if p.exists():
                    os.remove(p)
    finally:
        git('checkout', '-q', prev)
    (here.parent / 'phase3-queue/value-check-wip.txt').write_text(f'{len(results)} wip functions checked\n' + '\n'.join(results) + '\n', encoding='utf-8')
    (here.parent / 'phase3-queue/value-check-wip-detail.txt').write_text('\n'.join(details) + '\n', encoding='utf-8')
    print(f'{len(results)} wip functions checked')
    sys.exit(1 if any('WRONG' in x for x in results) else 0)


if '--wip' in args or '--wip-table' in args:
    wip_mode()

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
