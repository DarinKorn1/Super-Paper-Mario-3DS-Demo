"""Bring a spm-decomp checkout up to date with origin/master by rebasing its unpushed commits on top.

usage: python -I notes/tools/sync_master.py [--root spm-decomp]
Used by land.py. Rules: refuses (exit 1, nothing changed) if the working tree has uncommitted changes to tracked files
(it never stashes, resets or commits them), if HEAD is detached, or if the rebase conflicts (the rebase is aborted).
--root must be a worktree directly inside the project named spm-decomp or spm-decomp-<x>, never spm-decomp-ag.
"""
import subprocess
import sys
from pathlib import Path

proj = Path(__file__).resolve().parents[2]
args = sys.argv[1:]
name = args[args.index('--root') + 1] if '--root' in args else 'spm-decomp'
root = (proj / name).resolve()
if root.parent != proj or not root.name.startswith('spm-decomp') or root.name == 'spm-decomp-ag':
    sys.exit('REFUSED: --root must be spm-decomp or a spm-decomp-<x> worktree inside the project (not spm-decomp-ag)')


def run(cmd, timeout=300):
    return subprocess.run(cmd, cwd=root, capture_output=True, text=True, errors='replace', timeout=timeout)


if not run(['git', 'branch', '--show-current']).stdout.strip():
    sys.exit('REFUSED: HEAD is detached')
dirty = run(['git', 'status', '--porcelain', '--untracked-files=no']).stdout.strip().splitlines()
if dirty:
    sys.exit(f'REFUSED: {root.name} has uncommitted changes ({len(dirty)} file(s), e.g. {dirty[0].strip()}); '
             'they are left untouched. Commit or finish that work first, then run again.')
f = run(['git', 'fetch', '-q', 'origin'])
if f.returncode:
    sys.exit('REFUSED: fetch failed: ' + (f.stderr or f.stdout).strip()[:300])
behind = run(['git', 'rev-list', '--count', 'HEAD..origin/master']).stdout.strip()
ahead = run(['git', 'rev-list', '--count', 'origin/master..HEAD']).stdout.strip()
if behind == '0':
    print(f'up to date with origin/master ({ahead} ahead)')
    sys.exit(0)
rb = run(['git', 'rebase', 'origin/master'])
if rb.returncode:
    run(['git', 'rebase', '--abort'])
    sys.exit('REFUSED: rebase onto origin/master conflicts (aborted, nothing changed): ' + (rb.stderr or rb.stdout).strip()[:300])
print(f'rebased {ahead} commit(s) onto origin/master ({behind} new)')
