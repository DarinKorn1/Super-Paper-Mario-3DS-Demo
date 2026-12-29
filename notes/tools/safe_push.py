"""The only way master of spm-decomp is pushed: build, check both checksums, push only if both are OK.

usage: python -I notes/tools/safe_push.py
  Needs spm-decomp on master with a clean tree. Runs `ninja`, then `dtk shasum -c config/EU0/build.sha1`,
  prints the result and runs `git push origin master` only if main.dol and relF.rel are both OK.

usage: python -I notes/tools/safe_push.py --root spm-decomp-merge --merge <branch> [--unit <file>.c --funcs a,b] [--dry-run]
  A merge also refuses if any function that is exact on origin/master is not exact after it (whether the merge touches it or not).
  Since 2026-12-22 a merge also runs check_matches.py on every function whose definition it adds or changes and refuses unless all are exactly 100% with right values (--dry-run does every check and pushes nothing).
  Merge folder mode (since 2026-12-21). spm-decomp-merge is a worktree used only for merging: its HEAD is detached.
  Fetches origin, checks out origin/master there, merges <branch> (a local branch of the repository), builds,
  checks both checksums, optionally runs check_values.py on the named functions, and pushes HEAD to origin master.
  spm-decomp's working tree is never touched. On any failure the merge folder is reset to origin/master and nothing is pushed.
  Exclusive lock (since 2026-12-21): the whole run holds C:/Users/ender/SPM_harness/merge.lock (owner pid + time). A second run waits up to
  30 minutes and then refuses with a message; a lock whose owner process is gone is stale and is taken over.
  After the push it fetches and confirms that origin/master contains the pushed commit; otherwise it reports failure.
  The folder must be named spm-decomp-merge (never spm-decomp, never spm-decomp-ag) and sit inside the project.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

proj = Path(__file__).resolve().parents[2]
args = sys.argv[1:]


def opt(name, default=None):
    return args[args.index(name) + 1] if name in args and args.index(name) + 1 < len(args) else default


root_name = opt('--root')
merge_branch = opt('--merge')
if root_name:
    dec = (proj / root_name).resolve()
    if dec.parent != proj or dec.name != 'spm-decomp-merge':
        sys.exit('REFUSED: --root must be the merge worktree spm-decomp-merge inside the project')
    if not merge_branch:
        sys.exit('REFUSED: --root needs --merge <branch>')
else:
    dec = proj / 'spm-decomp'


def run(cmd, timeout=3600, cwd=None):
    """Run a child; on timeout stop the whole process tree this script started (nothing else), release the lock, refuse."""
    p = subprocess.Popen(cmd, cwd=cwd or dec, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, errors='replace')
    try:
        out, err = p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        # taskkill /T stops the tree rooted at our own child (ninja and its compilers), not any other process
        subprocess.run(['taskkill', '/F', '/T', '/PID', str(p.pid)], capture_output=True)
        try:
            p.communicate(timeout=30)
        except Exception:
            pass
        drop_lock()
        sys.exit(f"REFUSED: {cmd[0]} timed out after {timeout}s; the process tree it started (pid {p.pid}) was stopped and the merge lock released. Nothing pushed.")
    return subprocess.CompletedProcess(cmd, p.returncode, out, err)


LOCK = Path('C:/Users/ender/SPM_harness/merge.lock')
_have_lock = False


def _alive(pid):
    import ctypes
    h = ctypes.windll.kernel32.OpenProcess(0x1000, False, int(pid))
    if not h:
        return False
    code = ctypes.c_ulong()
    ok = ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(code))
    ctypes.windll.kernel32.CloseHandle(h)
    return bool(ok) and code.value == 259


def take_lock(wait=int(os.environ.get('SAFE_PUSH_LOCK_WAIT', 1800))):
    """Exclusive lock for the merge folder; waits, then refuses. Stale locks (dead owner) are removed."""
    import atexit
    import json
    import time
    global _have_lock
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    end = time.time() + wait
    told = False
    while True:
        try:
            fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            with os.fdopen(fd, 'w') as f:
                json.dump({'pid': os.getpid(), 'tool': 'safe_push --root ' + ' '.join(args), 'time': time.strftime('%Y-%m-%d %H:%M:%S')}, f)
            _have_lock = True
            atexit.register(drop_lock)
            return
        except FileExistsError:
            try:
                info = json.loads(LOCK.read_text(encoding='utf-8'))
            except (OSError, ValueError):
                info = {}
            if info.get('pid') and not _alive(info['pid']):
                try:
                    LOCK.unlink()  # stale: the run that held it crashed
                    print('removed stale merge lock of dead pid', info['pid'])
                except OSError:
                    pass
                continue
            if time.time() > end:
                sys.exit(f"REFUSED: the merge folder is in use by another safe_push run ({info.get('tool')}, pid {info.get('pid')}, "
                         f"since {info.get('time')}); nothing was changed. Run again when it has finished.")
            if not told:
                print(f"waiting for the merge folder lock (held by pid {info.get('pid')} since {info.get('time')})", flush=True)
                told = True
            time.sleep(10)


def drop_lock():
    global _have_lock
    if _have_lock:
        try:
            LOCK.unlink()
        except OSError:
            pass
        _have_lock = False


def reset_merge_folder():
    run(['git', 'merge', '--abort'])
    run(['git', 'checkout', '-q', '--detach', 'origin/master'])
    run(['git', 'reset', '-q', '--hard', 'origin/master'])


def exact_set():
    """{unit/function} that measure exactly 100% in the current build's report.json."""
    rep = json.load(open(dec / 'build/EU0/report.json', encoding='utf-8'))
    return sorted(f"{u['name']}/{f['name']}" for u in rep['units'] for f in u.get('functions', []) if f.get('fuzzy_match_percent') == 100)


def baseline_exact():
    """The exact functions on origin/master. Cached per commit in the merge folder; otherwise origin/master is built
    first (an incremental build) and measured, so the merge can be compared against it."""
    sha = run(['git', 'rev-parse', 'origin/master']).stdout.strip()
    cache = dec / 'build/EU0/exact-master.json'
    if cache.exists():
        c = json.load(open(cache, encoding='utf-8'))
        if c.get('sha') == sha:
            return set(c['exact'])
    print('measuring origin/master first (needed to compare the merge against it)')
    b0 = run(['ninja'])
    if b0.returncode:
        reset_merge_folder()
        sys.exit('REFUSED: origin/master itself does not build in the merge folder')
    ex = exact_set()
    json.dump({'sha': sha, 'exact': ex}, open(cache, 'w', encoding='utf-8'))
    return set(ex)


if root_name:
    take_lock()
    if run(['git', 'branch', '--show-current']).stdout.strip():
        sys.exit('REFUSED: the merge folder must have a detached HEAD')
    if run(['git', 'status', '--porcelain', '--untracked-files=no']).stdout.strip():
        sys.exit('REFUSED: merge folder has uncommitted changes')
    f = run(['git', 'fetch', '-q', 'origin'], timeout=300)
    if f.returncode:
        sys.exit('fetch failed: ' + (f.stderr or f.stdout).strip()[:300])
    if run(['git', 'rev-parse', '--verify', '-q', merge_branch]).returncode:
        sys.exit(f'REFUSED: no local branch {merge_branch}')
    reset_merge_folder()
    BASE = baseline_exact()
    m = run(['git', 'merge', '--no-edit', '-m', f'Merge {merge_branch}', merge_branch])
    if m.returncode:
        out = (m.stdout + m.stderr).strip()[-400:]
        reset_merge_folder()
        sys.exit('REFUSED: merge failed (merge folder reset, nothing pushed): ' + out)
    print('merged', merge_branch, 'onto origin/master')
    merged_sha = run(['git', 'rev-parse', 'HEAD']).stdout.strip()
else:
    if run(['git', 'branch', '--show-current']).stdout.strip() != 'master':
        sys.exit('REFUSED: spm-decomp is not on master')
    if run(['git', 'status', '--porcelain']).stdout.strip():
        sys.exit('REFUSED: spm-decomp has uncommitted changes')


def fail(msg):
    if root_name:
        reset_merge_folder()
    sys.exit(msg)


b = run(['ninja'])
if b.returncode:
    if os.environ.get('SAFE_PUSH_LOG'):  # debugging aid: keep the whole failed build output
        Path(os.environ['SAFE_PUSH_LOG']).write_text(b.stdout + b.stderr, encoding='utf-8', errors='replace')
    tail = [l for l in (b.stdout + b.stderr).splitlines() if l.strip() and not re.match(r'\[\d+/\d+\]', l)]
    print('\n'.join(tail[-15:]))
    fail('REFUSED: ninja failed')
s = run([str(dec / 'build/tools/dtk.exe'), 'shasum', '-c', 'config/EU0/build.sha1'], timeout=600)
plain = re.sub(r'\x1b\[[0-9;]*m', '', s.stdout + s.stderr)
sums = dict(re.findall(r'(main\.dol|relF\.rel): (\w+)', plain))
print('checksums: ' + ', '.join(f'{k} {sums.get(k, "MISSING")}' for k in ('main.dol', 'relF.rel')))
if sums.get('main.dol') != 'OK' or sums.get('relF.rel') != 'OK' or s.returncode:
    fail('REFUSED: checksums not both OK, nothing pushed')
def definition_names(diff_text):
    """{unit report name: identifiers that appear before a '(' in a non-indented added line} from a -U0 diff."""
    out, cur = {}, None
    for line in diff_text.splitlines():
        if line.startswith('+++ b/'):
            m = re.match(r'(src|rel)/(.+)\.(c|cpp)$', line[6:])
            cur = (('relF/' if m.group(1) == 'rel' else 'main/') + m.group(2)) if m else None
            if cur:
                out.setdefault(cur, set())
        elif cur and line.startswith('@@'):
            out[cur].update(re.findall(r'~?(\w+)\s*\(', line.split('@@')[-1]))  # git names the function a hunk sits in
        elif cur and line.startswith('+') and not line.startswith('+++'):
            t = line[1:]
            if not t or t[0] in ' \t#/}{' or t.rstrip().endswith(';'):
                continue  # indented lines are bodies and calls, not definitions
            out[cur].update(re.findall(r'~?(\w+)\s*\(', t))
    return out


def base_names(sym):
    """Source names a mangled symbol can be defined under: the function name, or the class for a constructor/destructor."""
    if sym.startswith(('__ct__', '__dt__')):
        rest = sym[6:]
        m = re.match(r'Q(\d)', rest)
        n, rest = (int(m.group(1)), rest[2:]) if m else (1, rest)
        ident = None
        for _ in range(n):
            d = re.match(r'(\d+)', rest)
            if not d:
                break
            ln = int(d.group(1))
            ident, rest = rest[len(d.group(1)):len(d.group(1)) + ln], rest[len(d.group(1)) + ln:]
        return {ident} if ident else set()
    return {sym if sym.startswith('func_') else sym.split('__')[0]}


def check_nothing_lost():
    """Every function that is exact on origin/master must still be exact after the merge, changed by it or not."""
    now = set(exact_set())
    lost = sorted(BASE - now)
    print(f'exact on origin/master: {len(BASE)}; exact after the merge: {len(now)}; lost: {len(lost)}')
    if lost:
        print('\n'.join('  lost: ' + x[:110] for x in lost[:20]))
        fail('REFUSED: the merge makes a function that is exact on origin/master not exact (or removes it); nothing pushed. Build the branch as a patch of your own changes on top of origin/master')


def check_changed_functions():
    """Every function this merge adds or changes must be exactly 100% (the land.py rule): a near-miss cannot reach master."""
    names = definition_names(run(['git', 'diff', '--unified=0', 'origin/master', 'HEAD', '--', 'src', 'rel']).stdout)
    rep = json.load(open(dec / 'build/EU0/report.json', encoding='utf-8'))
    checked = bad = 0
    for u in rep['units']:
        if u['name'] not in names:
            continue
        fns = [f['name'] for f in u.get('functions', []) if base_names(f['name']) & names[u['name']]]
        if not fns:
            continue
        checked += len(fns)
        cm = run([sys.executable, '-I', str(proj / 'notes/tools/check_matches.py'), '--root', str(dec), '--in', u['name'].split('/', 1)[1], *fns])
        print('\n'.join((cm.stdout + cm.stderr).strip().splitlines()[-8:]))
        bad += cm.returncode != 0
    print(f'changed functions checked (exactly 100% and right values): {checked}')
    if bad:
        fail('REFUSED: the merge changes a function that is not exactly 100%, nothing pushed (put near-misses on a wip/ branch)')


if root_name:
    check_nothing_lost()
    check_changed_functions()
if root_name and opt('--unit'):
    cv = run([sys.executable, '-I', str(proj / 'notes/tools/check_values.py'), '--root', str(dec), '--unit', opt('--unit'),
              *(['--funcs', opt('--funcs')] if opt('--funcs') else [])])
    print('\n'.join((cv.stdout + cv.stderr).strip().splitlines()[-10:]))
    if cv.returncode:
        fail('REFUSED: value check found a wrong value, nothing pushed')
if root_name and run(['git', 'rev-parse', 'HEAD']).stdout.strip() != merged_sha:
    sys.exit('REFUSED: the merge folder HEAD moved during the run (someone else used it); nothing pushed, folder left as it is')
pushed_sha = run(['git', 'rev-parse', 'HEAD' if root_name else 'master']).stdout.strip()
if '--dry-run' in args:
    print('dry run: all checks passed, nothing pushed (merge folder reset)')
    if root_name:
        reset_merge_folder()
    sys.exit(0)
p = run(['git', 'push', '-q', 'origin', 'HEAD:master' if root_name else 'master'], timeout=300)
if p.returncode:
    fail(f'push failed: {(p.stderr or p.stdout).strip()[:400]}')
f2 = run(['git', 'fetch', '-q', 'origin'], timeout=300)
inc = run(['git', 'merge-base', '--is-ancestor', pushed_sha, 'origin/master'])
if f2.returncode or inc.returncode:
    sys.exit(f'FAILED: push reported success but origin/master does not contain {pushed_sha[:9]}. Do not assume it landed.')
if root_name:
    json.dump({'sha': pushed_sha, 'exact': exact_set()}, open(dec / 'build/EU0/exact-master.json', 'w', encoding='utf-8'))
print(f'pushed master to origin' + (' from the merge folder' if root_name else '') + f'; verified: origin/master contains {pushed_sha[:9]}')
