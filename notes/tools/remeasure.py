"""Re-measure every wip/ branch's function, unchanged, on today's master. No AI, no attempt counters.

usage:
  python -I notes/tools/remeasure.py [--limit N] [--only SUBSTR] [--redo]   measure (safe to interrupt and rerun)
  python -I notes/tools/remeasure.py --report                              rewrite notes/remeasure.md only
  python -I notes/tools/remeasure.py --land [--limit N]                    land the exact + value-clean ones on master

How it works (measure mode)
- Scratch checkout: C:\\Users\\ender\\SPM_remeasure\\wt (a git worktree on branch remeasure/scratch, own build folder; no other
  session uses it). Before every branch it is forced back to master, so nothing carries over.
- For each local wip/<function> branch: take the branch's own change (merge-base..tip, src/ rel/ spm-headers/ only) and put the
  function into the scratch copy of master: first `git apply --3way`; if that conflicts, move just the function body (and the new
  lines outside it) over by text, in place of its `// NOT_DECOMPILED <function>` stub.
- Compile and compare with notes/tools/fdiff.py --root <scratch> (compiles the unit, disassembles, diffs against the original).
  Measured % here = 100 * (1 - differing lines / longer side); it is a line score, not the official objdiff %.
  Only when there are 0 differing lines does it run `fdiff.py --score` for the official % and the checksum state.
- State is notes/remeasure.json (written after every branch, atomically), so killing it loses at most the branch in progress.
  A branch is skipped when its tip sha is unchanged and it was measured against the same master (use --redo to force).
- Nothing in spm-decomp (master) is touched in measure mode. Never pushes, never deletes a branch.

--land mode (main tree, master must be clean and nothing building): for every branch whose official % is 100 on scratch, put
the same function into spm-decomp, run `finish.py --retry` (full build, value check; commits only if exact and value clean),
then land.py for that unit. The log note is "exact on re-measure".
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

here = Path(__file__).resolve().parent
proj = here.parents[1]
main = proj / 'spm-decomp'
scratch = Path(r'C:\Users\ender\SPM_remeasure\wt')
state_path = proj / 'notes/remeasure.json'
table_path = proj / 'notes/remeasure.md'
tmpdir = Path(r'C:\Users\ender\SPM_remeasure\tmp')

ap = argparse.ArgumentParser()
ap.add_argument('--limit', type=int, default=0)
ap.add_argument('--only', default='')
ap.add_argument('--redo', action='store_true')
ap.add_argument('--report', action='store_true')
ap.add_argument('--land', action='store_true')
a = ap.parse_args()


def git(root, *c, check=False):
    r = subprocess.run(['git', '-C', str(root), *c], capture_output=True, text=True, errors='replace')
    if check and r.returncode:
        raise RuntimeError(f'git {c[0]} failed: {(r.stdout + r.stderr).strip()[-300:]}')
    return r


def load():
    return json.loads(state_path.read_text(encoding='utf-8')) if state_path.exists() else {}


def save(d):
    tmp = state_path.with_suffix('.tmp')
    tmp.write_text(json.dumps(d, indent=1, sort_keys=True) + '\n', encoding='utf-8', newline='\n')
    for _ in range(30):  # Windows: another program (git, an editor) may hold the file for a moment
        try:
            os.replace(tmp, state_path)
            return
        except PermissionError:
            time.sleep(1)
    os.replace(tmp, state_path)


def fn_of(branch):
    return re.sub(r'-(\d+|cleanup)$', '', branch[len('wip/'):])


def read(root, rel):
    return (root / rel).read_bytes().decode('utf-8', errors='replace').replace('\r\n', '\n')


def write(root, rel, text):
    p = root / rel
    crlf = b'\r\n' in p.read_bytes()
    p.write_bytes((text.replace('\n', '\r\n') if crlf else text).encode('utf-8'))


def function_span(text, fn):
    """(start, end) character range of the definition of fn (signature line to the closing brace at column 0)."""
    m = re.search(r'^[A-Za-z_][^\n;{}]*\b' + re.escape(fn) + r'\s*\([^;{}]*\)\s*\n?\{', text, re.M)
    if not m:
        m = re.search(r'^[A-Za-z_][^\n;{}]*\b' + re.escape(fn) + r'\s*\([^;{}]*\)\s*\{', text, re.M)
        if not m:
            return None
    # include comment/attribute lines directly above? keep it simple: start at the signature line
    end = text.find('\n}', m.end())
    if end < 0:
        return None
    return m.start(), end + 2


def transplant(root, branch, fn, srcfile):
    """Move fn from the wip branch's version of srcfile into root's (master) version. Returns an error text or ''."""
    theirs = git(main, 'show', f'{branch}:{srcfile}')
    if theirs.returncode:
        return f'{srcfile} not in {branch}'
    theirs = theirs.stdout.replace('\r\n', '\n')
    ours = read(root, srcfile)
    sp = function_span(theirs, fn)
    if not sp:
        return 'function body not found in the wip file'
    body = theirs[sp[0]:sp[1]]
    stub = re.search(r'^// NOT_DECOMPILED ' + re.escape(fn) + r'[ \t]*\n', ours, re.M)
    if not stub:
        return 'no stub for it in master (already decompiled there?)'
    # new lines the branch added outside the function (declarations, structs, includes): take them from the branch's own diff
    base = git(main, 'merge-base', 'master', branch).stdout.strip()
    old = git(main, 'show', f'{base}:{srcfile}')
    extra = []
    if not old.returncode:
        oldlines = set(old.stdout.replace('\r\n', '\n').splitlines())
        inbody = set(body.splitlines())
        have = set(ours.splitlines())
        for ln in theirs.splitlines():
            if ln.strip() and ln not in oldlines and ln not in inbody and ln not in have and not ln.startswith('// NOT_DECOMPILED'):
                extra.append(ln)
    block = ('\n'.join(extra) + '\n' if extra else '') + body + '\n'
    write(root, srcfile, ours[:stub.start()] + block + ours[stub.end():])
    return ''


def apply_branch(root, branch, fn):
    """Put the branch's function into root. Returns (srcfile, error)."""
    base = git(main, 'merge-base', 'master', branch).stdout.strip()
    if not base:
        return None, 'no merge-base'
    names = git(main, 'diff', '--name-only', base, branch, '--', 'src', 'rel', 'spm-headers').stdout.split()
    srcs = [n for n in names if re.match(r'(src|rel)/[^/]+\.c$', n)]
    if len(srcs) != 1:
        return None, f'expected one source file, found {srcs[:4]}'
    patch = git(main, 'diff', '--binary', base, branch, '--', 'src', 'rel', 'spm-headers').stdout
    pf = tmpdir / 'cur.patch'
    pf.write_bytes(patch.encode('utf-8'))
    r = git(root, 'apply', '--3way', '--whitespace=nowarn', str(pf))
    if r.returncode == 0 and 'NOT_DECOMPILED ' + fn not in read(root, srcs[0]):
        return srcs[0], ''
    git(root, 'reset', '-q', '--hard', 'HEAD')  # drop the half-applied patch (scratch, or main that was checked clean first)
    err = transplant(root, branch, fn, srcs[0])
    return srcs[0], err


def fdiff(unit, fn, score=False):
    env = dict(os.environ, TEMP=str(tmpdir), TMP=str(tmpdir))
    cmd = [sys.executable, '-I', str(here / 'fdiff.py'), unit, fn, '--root', str(scratch), '--lines', '3']
    if score:
        cmd.append('--score')
    r = subprocess.run(cmd, capture_output=True, text=True, errors='replace', env=env, timeout=7200)
    return r.stdout + r.stderr


def official(unit, fn):
    try:
        rep = json.load(open(scratch / 'build/EU0/report.json', encoding='utf-8'))
    except Exception:
        return None
    for u in rep['units']:
        if u['name'] in (f'main/{unit}', f'relF/{unit}'):
            for f in u.get('functions', []):
                if f['name'] == fn:
                    return round(f.get('fuzzy_match_percent', 0.0), 2)
    return None


def measure(branch, rec):
    fn = fn_of(branch)
    master = git(main, 'rev-parse', '--short', 'master').stdout.strip()
    git(scratch, 'checkout', '-q', '-f', '--detach', master, check=True)
    srcfile, err = apply_branch(scratch, branch, fn)
    if err:
        rec.update(status='not applied', note=err[:200])
        return
    unit = Path(srcfile).stem
    rec['unit'] = unit
    out = fdiff(unit, fn)
    if 'compile FAILED' in out:
        errs = [l.lstrip('# ').strip() for l in out.splitlines() if re.search(r'^#\s+(\(\d+\)|File:|\d+:)|^#\s+[a-z].*(does not|undefined|not declared|illegal|expected)', l)][:4]
        rec.update(status='does not build', note=' | '.join(e.strip()[:120] for e in errs) or out[:200].replace('\n', ' '))
        return
    if 'is not in our object' in out:
        rec.update(status='function missing', note='not in the compiled object (inlined away or wrong name)')
        return
    m = re.search(r'orig (\d+) lines, ours (\d+) lines, (\d+) differing', out)
    if not m:
        rec.update(status='unreadable', note=out[:200].replace('\n', ' '))
        return
    o, u, d = (int(x) for x in m.groups())
    rec['lines'] = d
    rec['linepct'] = round(100.0 * (1 - d / max(o, u, 1)), 2)
    m2 = re.search(r'register/label-only (\d+), pool-offset (\d+), other (\d+)', out)
    if m2:
        rec['kinds'] = [int(x) for x in m2.groups()]
    if d == 0:
        out2 = fdiff(unit, fn, score=True)
        rec['official'] = official(unit, fn)
        rec['checksums'] = 'OK' if re.search(r'main\.dol OK', out2) and re.search(r'relF\.rel OK', out2) else out2.strip()[-120:].replace('\n', ' ')
        rec['status'] = 'exact candidate' if rec['official'] == 100.0 else 'zero lines, % unclear'
    else:
        rec['status'] = 'near' if d <= 6 else 'far'
    rec['note'] = ''


def report(d):
    rows = sorted(d.items(), key=lambda kv: (-(kv[1].get('official') or kv[1].get('linepct') or -1), kv[0]))
    cnt = {}
    for _, r in d.items():
        cnt[r['status']] = cnt.get(r['status'], 0) + 1
    L = ['# Re-measure of every wip/ branch on master', '',
         f'Generated by `notes/tools/remeasure.py` (no AI). Last update {time.strftime("%Y-%m-%d %H:%M")}. '
         '"Line %" = 100 x (1 - differing asm lines / longer side), from fdiff on a scratch checkout of master; '
         '"Official %" only where 0 lines differ (full build in the scratch folder). Use these numbers, not the ones from when each was parked.', '',
         'Counts: ' + ', '.join(f'{k} {v}' for k, v in sorted(cnt.items())), '',
         '| Branch | Unit | Status | Line % | Diff lines | Official % | Parked at | Note |', '|---|---|---|---|---|---|---|---|']
    for b, r in rows:
        L.append(f'| `{b}` | {r.get("unit", "-")} | {r["status"]} | {r.get("linepct", "-")} | {r.get("lines", "-")} | '
                 f'{r.get("official", "-")} | {r.get("parked", "-")} | {r.get("note", "").replace("|", "/")[:110]} |')
    table_path.write_text('\n'.join(L) + '\n', encoding='utf-8', newline='\n')


def main_measure():
    tmpdir.mkdir(parents=True, exist_ok=True)
    d = load()
    master = git(main, 'rev-parse', '--short', 'master').stdout.strip()
    branches = [l.strip() for l in git(main, 'for-each-ref', '--format=%(refname:short)', 'refs/heads/wip/').stdout.splitlines()]
    todo, done = [b for b in branches if a.only in b], 0
    for b in todo:
        tip = git(main, 'rev-parse', '--short', b).stdout.strip()
        rec = d.get(b)
        if rec and rec.get('tip') == tip and rec.get('master') == master and not a.redo and rec.get('status') != 'interrupted':
            continue
        if a.limit and done >= a.limit:
            break
        pm = re.search(r'\(measured ([\d.]+)%\)', git(main, 'log', '-1', '--format=%s', b).stdout)
        rec = {'tip': tip, 'master': master, 'parked': pm.group(1) if pm else '-', 'status': 'interrupted'}
        d[b] = rec
        save(d)
        try:
            measure(b, rec)
        except Exception as e:  # keep going; record why
            rec.update(status='script error', note=str(e)[:200])
        rec['tip'], rec['master'] = tip, master
        d[b] = rec
        save(d)
        done += 1
        if done % 25 == 0:
            report(d)
        print(f'{b}: {rec["status"]} {rec.get("linepct", "")} {rec.get("official", "")}', flush=True)
    report(d)
    exact = [b for b, r in d.items() if r['status'] == 'exact candidate']
    print(f'measured {done} this run; {len(d)} in table; exact candidates: {len(exact)}')


def main_land():
    d = load()
    if git(main, 'branch', '--show-current').stdout.strip() != 'master' or git(main, 'status', '--porcelain').stdout.strip():
        sys.exit('BLOCKED: spm-decomp must be on a clean master')
    cands = [b for b, r in sorted(d.items()) if r['status'] == 'exact candidate' and not r.get('landed')]
    n = 0
    for b in cands:
        if a.limit and n >= a.limit:
            break
        fn, rec = fn_of(b), d[b]
        srcfile, err = apply_branch(main, b, fn)
        if err:
            rec['note'] = 'land: ' + err[:150]
            save(d)
            git(main, 'checkout', '-q', '--', '.')
            continue
        r = subprocess.run([sys.executable, '-I', str(here / 'finish.py'), rec['unit'], fn, 'exact on re-measure', '--retry'],
                           capture_output=True, text=True, errors='replace', timeout=7200)
        line = (r.stdout + r.stderr).strip().splitlines()[-1:] or ['']
        rec['land'] = line[0][:160]
        if re.search(r': 100\.00%', line[0]):
            rec['landed'] = True
            subprocess.run([sys.executable, '-I', str(here / 'land.py'), rec['unit'] + '.c'], capture_output=True, text=True, timeout=7200)
        else:
            git(main, 'checkout', '-q', '--', '.')
        save(d)
        n += 1
        print(f'{b}: {rec["land"]}', flush=True)
    report(d)


if a.report:
    report(load())
elif a.land:
    main_land()
else:
    main_measure()
