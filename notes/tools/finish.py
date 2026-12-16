"""Finish one function: measure it with a full build and file it where the measurement says.

usage: python -I notes/tools/finish.py <unit> <function> "<short note: what was hard / what fixed it>"
Run once per function, on master, with that function's edits uncommitted in the working tree.
- runs the full `ninja` and reads the official % from build/EU0/report.json (not counted as an attempt)
- exactly 100%: commits "Decompile <function>" on master (local only; the coordinator pushes master)
- anything else: commits on a new branch wip/<function>, pushes that branch, switches back to master
- no edits at all: records "incomplete"
Afterwards no more builds of the function are possible. Prints one line.
"""
import json
import re
import subprocess
import sys
import time
from pathlib import Path

proj = Path(__file__).resolve().parents[2]
dec = proj / 'spm-decomp'


def _sd(unit):
    """Source folder of a unit: relF units (rel/) or main.dol units (src/)."""
    return 'rel' if (dec / 'rel' / f'{unit}.c').exists() else 'src'


def _mod(unit):
    return 'relF' if _sd(unit) == 'rel' else 'main'
store = proj / 'notes/phase3-queue/attempts.json'
BAD = re.compile(r'^(build|orig)/|\.(o|dol|rel|elf|s|iso|rvz|wbfs)$')


def git(*c, check=True):
    r = subprocess.run(['git', *c], cwd=dec, capture_output=True, text=True, errors='replace', timeout=300)
    if check and r.returncode:
        sys.exit(f'BLOCKED: git {c[0]} failed: {(r.stderr or r.stdout).strip()[:400]}')
    return r.stdout.strip()


def official(unit, fn):
    rep = json.load(open(dec / 'build/EU0/report.json', encoding='utf-8'))
    for u in rep['units']:
        if u['name'] == f'{_mod(unit)}/{unit}':
            for f in u.get('functions', []):
                if f['name'] == fn:
                    return f.get('fuzzy_match_percent', 0.0)
    return None


give_up = '--give-up' in sys.argv
if give_up:
    sys.argv.remove('--give-up')
# --retry: re-measure a function that already has a wip branch (e.g. after earlier code filled the string pool). No attempt is
# used. Exact -> committed on master; anything else -> the edit is thrown away and the record is left as it was.
retry = '--retry' in sys.argv
if retry:
    sys.argv.remove('--retry')
if len(sys.argv) != 4:
    sys.exit(__doc__)
unit, fn, note = sys.argv[1][:-2] if sys.argv[1].endswith('.c') else sys.argv[1], sys.argv[2], sys.argv[3]
if git('branch', '--show-current') != 'master':
    sys.exit('BLOCKED: spm-decomp is not on master')
data = json.loads(store.read_text(encoding='utf-8')) if store.exists() else {}
rec = data.get(f'{unit}:{fn}')
if rec is None:
    sys.exit(f'BLOCKED: no builds recorded for {fn}; build only with build.py')
if rec.get('result') and not retry:
    sys.exit(f'BLOCKED: {fn} is already finished ({rec["result"]["ref"]})')
if rec.get('last') == 'build failed' and rec['builds'] < rec['cap']:
    sys.exit(f'REFUSED: the last build of {fn} failed to compile and {rec["cap"] - rec["builds"]} builds are left: '
             f'fix the error and build again with build.py (or put the stub back if you cannot)')
pat = r'^// NOT_DECOMPILED (\S+)'
src_now = (dec / f'{_sd(unit)}/{unit}.c').read_text(encoding='utf-8', errors='replace')
others = sorted(set(re.findall(pat, git('show', f'HEAD:{_sd(unit)}/{unit}.c'), re.M)) - set(re.findall(pat, src_now, re.M)) - {fn})
if others:
    sys.exit(f'BLOCKED: other functions are also edited ({others[:5]}); finish works on one function at a time')
changed = [l.split(None, 1)[1].strip('"') for l in git('status', '--porcelain', '-uall').splitlines()]
bad = [p for p in changed if BAD.search(p)]
if bad:
    sys.exit(f'BLOCKED: refusing to commit {bad[:3]}')

pct, ref = None, '-'
if changed:
    r = subprocess.run(['ninja'], cwd=dec, capture_output=True, text=True, errors='replace', timeout=3600)
    if r.returncode == 0:
        pct = official(unit, fn)
    if pct != 100.0 and retry:
        git('checkout', '--', *changed)
        sys.exit(f'{fn}: retry {"does not build" if pct is None else f"{pct:.2f}%"}: not exact, edit removed, record unchanged')
    if pct != 100.0 and not rec.get('good_enough') and rec['builds'] < rec['cap'] and not give_up:
        what = 'the full build failed' if pct is None else f'official {pct:.2f}%'
        sys.exit(f'REFUSED: {fn} is not exactly 100% ({what}) and {rec["cap"] - rec["builds"]} builds are left: '
                 f'keep trying with build.py (edits kept; only if no idea is left, add --give-up as the last argument)')
    if pct == 100.0:  # the % ignores constant VALUES: check them too
        v = subprocess.run([sys.executable, '-I', str(proj / 'notes/tools/check_values.py'), '--unit', unit + '.c',
                            '--funcs', fn], capture_output=True, text=True, errors='replace', timeout=600)
        if v.returncode:
            found = (v.stdout + v.stderr).strip()[:900]
            if retry:
                git('checkout', '--', *changed)
                sys.exit(f'{fn}: retry 100% but a value differs: edit removed, record unchanged')
            if rec['builds'] < rec['cap'] and not give_up and not rec.get('good_enough'):
                sys.exit(f'REFUSED: {fn} scores 100% but a value differs (fix it, build with build.py):\n{found}')
            pct, note = 99.99, f'100% by objdiff but wrong value: {note}'
    if pct == 100.0:
        git('add', '-A')
        git('commit', '-q', '-m', f'Decompile {fn}')
        ref = git('rev-parse', '--short', 'HEAD')
    else:
        branch = f'wip/{fn}'
        n = 2
        while git('rev-parse', '--verify', '-q', branch, check=False) or \
                git('ls-remote', '--heads', 'origin', branch, check=False):
            branch, n = f'wip/{fn}-{n}', n + 1
        git('switch', '-q', '-c', branch)
        git('add', '-A')
        what = 'does not build' if pct is None else f'measured {pct:.2f}%'
        git('commit', '-q', '-m', f'WIP {fn} ({what})')
        ref = f'{branch} {git("rev-parse", "--short", "HEAD")}'
        pushed = subprocess.run(['git', 'push', '-q', 'origin', branch], cwd=dec, capture_output=True, text=True,
                                timeout=300).returncode == 0
        git('switch', '-q', 'master')
        if not pushed:
            ref += ' (push failed)'
if give_up:
    note = f'gave up at {rec["builds"]}/{rec["cap"]}: {note}'
rec['result'] = {'pct': pct, 'ref': ref, 'note': note, 'logged': False, 'time': int(time.time())}
rec['cap'] = rec['builds']
data[f'{unit}:{fn}'] = rec
store.write_text(json.dumps(data, indent=1, sort_keys=True) + '\n', encoding='utf-8', newline='\n')
shown = 'no edits' if not changed else 'does not build' if pct is None else f'{pct:.2f}%'
print(f'{fn}: {shown}, {rec["builds"]} builds, {ref}')
