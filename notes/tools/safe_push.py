"""The only way master of spm-decomp is pushed: build, check both checksums, push only if both are OK.

usage: python -I notes/tools/safe_push.py
  Needs spm-decomp on master with a clean tree. Runs `ninja`, then `dtk shasum -c config/EU0/build.sha1`,
  prints the result and runs `git push origin master` only if main.dol and relF.rel are both OK.

usage: python -I notes/tools/safe_push.py --root spm-decomp-merge --merge <branch> [--unit <file>.c --funcs a,b]
  Merge folder mode (since 2026-12-21). spm-decomp-merge is a worktree used only for merging: its HEAD is detached.
  Fetches origin, checks out origin/master there, merges <branch> (a local branch of the repository), builds,
  checks both checksums, optionally runs check_values.py on the named functions, and pushes HEAD to origin master.
  spm-decomp's working tree is never touched. On any failure the merge folder is reset to origin/master and nothing is pushed.
  The folder must be named spm-decomp-merge (never spm-decomp, never spm-decomp-ag) and sit inside the project.
"""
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
    return subprocess.run(cmd, cwd=cwd or dec, capture_output=True, text=True, errors='replace', timeout=timeout)


def reset_merge_folder():
    run(['git', 'merge', '--abort'])
    run(['git', 'checkout', '-q', '--detach', 'origin/master'])
    run(['git', 'reset', '-q', '--hard', 'origin/master'])


if root_name:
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
    m = run(['git', 'merge', '--no-edit', '-m', f'Merge {merge_branch}', merge_branch])
    if m.returncode:
        out = (m.stdout + m.stderr).strip()[-400:]
        reset_merge_folder()
        sys.exit('REFUSED: merge failed (merge folder reset, nothing pushed): ' + out)
    print('merged', merge_branch, 'onto origin/master')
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
if root_name and opt('--unit'):
    cv = run([sys.executable, '-I', str(proj / 'notes/tools/check_values.py'), '--root', str(dec), '--unit', opt('--unit'),
              *(['--funcs', opt('--funcs')] if opt('--funcs') else [])])
    print('\n'.join((cv.stdout + cv.stderr).strip().splitlines()[-10:]))
    if cv.returncode:
        fail('REFUSED: value check found a wrong value, nothing pushed')
p = run(['git', 'push', '-q', 'origin', 'HEAD:master' if root_name else 'master'], timeout=300)
if p.returncode:
    fail(f'push failed: {(p.stderr or p.stdout).strip()[:400]}')
print('pushed master to origin' + (' from the merge folder' if root_name else ''))
