"""Copy finished functions from origin/wip/<name> branches into the Dolphin test worktree (branch test/dolphin).

usage: python -I notes/tools/wip_import.py <file.c> <function> [<function> ...]

For each function: takes its body from `origin/wip/<function>:src/<file.c>` (brace counting), replaces the line
`// NOT_DECOMPILED <function>` in spm-decomp-test/src/<file.c>, applies the branch's header changes (if they apply
cleanly), and commits one commit per function on test/dolphin. Never touches spm-decomp's master checkout.
"""
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
t = root / 'spm-decomp-test'


def git(*args, check=True, inp=None):
    r = subprocess.run(['git', *args], cwd=t, capture_output=True, text=True, errors='replace', input=inp)
    if check and r.returncode != 0:
        sys.exit(f'git {" ".join(args)} failed: {r.stderr.strip()[-300:]}')
    return r


def find_def(text, name):
    """Return (start, end) of the top-level definition of name, or None."""
    for m in re.finditer(r'^[A-Za-z_][^;{}()\n]*\b' + re.escape(name) + r'\s*\(', text, re.M):
        i = m.end()
        depth = 1
        while i < len(text) and depth:
            depth += {'(': 1, ')': -1}.get(text[i], 0)
            i += 1
        j = i
        while j < len(text) and text[j] in ' \t\r\n':
            j += 1
        if j >= len(text) or text[j] != '{':
            continue  # a prototype, not a definition
        depth = 0
        k = j
        while k < len(text):
            depth += {'{': 1, '}': -1}.get(text[k], 0)
            k += 1
            if depth == 0:
                break
        return m.start(), k
    return None


if len(sys.argv) < 3:
    sys.exit(__doc__)
if git('branch', '--show-current').stdout.strip() != 'test/dolphin':
    sys.exit('REFUSED: spm-decomp-test is not on test/dolphin')
f = sys.argv[1]
src = t / 'src' / f
git('fetch', '-q', 'origin')
for name in sys.argv[2:]:
    br = f'origin/wip/{name}'
    other = git('show', f'{br}:src/{f}', check=False)
    if other.returncode != 0:
        print(f'{name}: SKIPPED (no {br}:src/{f})')
        continue
    span = find_def(other.stdout, name)
    if not span:
        print(f'{name}: SKIPPED (no definition on {br})')
        continue
    body = other.stdout[span[0]:span[1]]
    text = src.read_text(encoding='utf-8', errors='replace')
    stub = f'// NOT_DECOMPILED {name}\n'
    if text.count(stub) != 1:
        print(f'{name}: SKIPPED (stub line not found exactly once in test branch)')
        continue
    src.write_text(text.replace(stub, body + '\n'), encoding='utf-8', newline='\n')
    base = git('merge-base', 'HEAD', br).stdout.strip()
    hdr = git('diff', base, br, '--', 'spm-headers', 'include').stdout
    note = 'no header changes'
    if hdr.strip():
        ok = git('apply', '--3way', '-', check=False, inp=hdr)
        note = 'header changes applied' if ok.returncode == 0 else 'header changes did NOT apply (check compile)'
        if ok.returncode != 0:
            git('checkout', '--', 'spm-headers', check=False)
    git('add', '-A', 'src', 'spm-headers', 'include')
    git('commit', '-q', '-m', f'test/dolphin: import {name} from {br}')
    print(f'{name}: imported ({note})')
