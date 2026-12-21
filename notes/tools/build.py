"""The only way a matching subagent builds a function: counts every build and refuses past the cap.

usage: python -I notes/tools/build.py <unit> <function> [--variants PREFIX] [--lines N]
Runs fdiff.py (compile + diff) once and counts it as one attempt, even if the compile fails.
Cap from the function's real size (symbols.txt): up to 64 B 4, 65-128 B 6, 129-640 B 10, 641-2,044 B 14, bigger 20.
Good-enough: once a build shows only register/label/pool differences and 3 builds are used, no more builds.
Counts live in notes/phase3-queue/attempts.json; finish.py and land.py read them for the log.

Whole-tree Wii check (coordinator only, no attempt counted, no unit/function):
  python -I notes/tools/build.py --wii-check --root <worktree>      e.g. spm-decomp-port
Runs `python configure.py` if build.ninja is missing, the full `ninja`, then `dtk shasum -c config/EU0/build.sha1` in that
worktree and prints whether main.dol and relF.rel are OK. The worktree must be a git worktree of spm-decomp inside the project
(never spm-decomp-ag). Same process rules as everywhere: it first sets the run mark (stop_proc.py --mark), starts nothing
but ninja/dtk, and on a timeout it stops and prints the PIDs left over for the coordinator to clear with stop_proc.py.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

proj = Path(__file__).resolve().parents[2]
dec = proj / 'spm-decomp'


def _sd(unit):
    """Source folder of a unit: relF units (rel/) or main.dol units (src/)."""
    return 'rel' if (dec / 'rel' / f'{unit}.c').exists() else 'src'


def _mod(unit):
    return 'relF' if _sd(unit) == 'rel' else 'main'
store = proj / 'notes/phase3-queue/attempts.json'


def size_of(fn):
    for line in list(open(dec / 'config/EU0/symbols.txt', encoding='utf-8')) + list(open(dec / 'config/EU0/relF/symbols.txt', encoding='utf-8')):
        m = re.match(r'(\S+) = \.text:0x[0-9A-F]+; // type:function size:0x([0-9A-F]+)', line)
        if m and m.group(1) == fn:
            return int(m.group(2), 16)
    return None


def cap_of(size):
    # title-path run (2026-12-21, user-approved): raised caps tiny 4, small 6, medium 10, large 14, huge 20
    return 4 if size <= 64 else 6 if size <= 128 else 10 if size <= 640 else 14 if size <= 2044 else 20


def other_open(unit, fn):
    """Stubs removed in the working tree (vs HEAD) for functions other than fn: one function at a time."""
    pat = r'^// NOT_DECOMPILED (\S+)'
    head = subprocess.run(['git', 'show', f'HEAD:{_sd(unit)}/{unit}.c'], cwd=dec, capture_output=True, text=True,
                          errors='replace').stdout
    now = (dec / f'{_sd(unit)}/{unit}.c').read_text(encoding='utf-8', errors='replace')
    return sorted(set(re.findall(pat, head, re.M)) - set(re.findall(pat, now, re.M)) - {fn})


def load():
    return json.loads(store.read_text(encoding='utf-8')) if store.exists() else {}


def wii_check(args):
    """Full Wii build + checksum check in another worktree of spm-decomp (see the module docstring)."""
    if '--root' not in args or args.index('--root') + 1 >= len(args):
        sys.exit('usage: build.py --wii-check --root <worktree>')
    root = (proj / args[args.index('--root') + 1]).resolve()
    if root.parent != proj or not root.name.startswith('spm-decomp') or root.name == 'spm-decomp-ag':
        sys.exit('REFUSED: --root must be a spm-decomp worktree directly inside the project (not spm-decomp-ag)')
    if not (root / 'configure.py').exists() or not (root / 'build/tools/dtk.exe').exists():
        sys.exit(f'REFUSED: {root.name} has no configure.py or build/tools/dtk.exe (copy build/tools and build/compilers first)')
    subprocess.run([sys.executable, '-I', str(proj / 'notes/tools/stop_proc.py'), '--mark'], capture_output=True)
    try:
        if not (root / 'build.ninja').exists():
            c = subprocess.run([sys.executable, 'configure.py']  # not -I: configure.py imports its sibling tools package
                               , cwd=root, capture_output=True, text=True,
                               errors='replace', timeout=600)
            if c.returncode:
                sys.exit('configure failed:\n' + '\n'.join((c.stdout + c.stderr).splitlines()[-15:]))
        b = subprocess.run(['ninja'], cwd=root, capture_output=True, text=True, errors='replace', timeout=3600)
    except subprocess.TimeoutExpired:
        sys.exit('TIMEOUT: build did not finish; list leftovers and clear them only with notes/tools/stop_proc.py PID')
    out = [l for l in (b.stdout + b.stderr).splitlines() if l.strip() and not re.match(r'\[\d+/\d+\]', l)]
    s = subprocess.run([str(root / 'build/tools/dtk.exe'), 'shasum', '-c', 'config/EU0/build.sha1'], cwd=root,
                       capture_output=True, text=True, errors='replace', timeout=600)
    plain = re.sub(r'\x1b\[[0-9;]*m', '', s.stdout + s.stderr)
    sums = dict(re.findall(r'(main\.dol|relF\.rel): (\w+)', plain))
    print('ninja exit', b.returncode)
    print('\n'.join(out[-15:]) if b.returncode else '', end='\n' if b.returncode else '')
    print('checksums: ' + ', '.join(f'{k} {sums.get(k, "MISSING")}' for k in ('main.dol', 'relF.rel')))
    sys.exit(0 if sums.get('main.dol') == 'OK' and sums.get('relF.rel') == 'OK' else 1)


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--wii-check' in args:
        wii_check(args)
    if len(args) < 2 or args[0].startswith('-') or args[1].startswith('-'):
        sys.exit(__doc__)
    if any(x in args for x in ('--score', '--no-build', '--root')):
        sys.exit('REFUSED: --score/--no-build/--root are not allowed here (finish.py measures the result)')
    unit, fn = args[0][:-2] if args[0].endswith('.c') else args[0], args[1]
    size = size_of(fn)
    if size is None:
        sys.exit(f'REFUSED: {fn} is not a function in symbols.txt')
    cap = cap_of(size)
    others = other_open(unit, fn)
    if others:
        sys.exit(f'REFUSED: one function at a time. The stubs of {others[:5]} are removed but not finished: '
                 f'finish that function with finish.py (or put its stub back) before building {fn}.')
    data = load()
    rec = data.setdefault(f'{unit}:{fn}', {'builds': 0, 'size': size, 'cap': cap, 'good_enough': False, 'last': '', 'regime': 2})
    if rec.get('regime') != 2:
        # record from before the raised caps: reopen it (builds already used still count toward the new cap, at least 3 more)
        if rec.get('result'):
            rec['previous'] = rec.pop('result')
        rec['cap'] = max(cap, rec['builds'] + 3)
        rec['good_enough'] = False
        rec['regime'] = 2
    if rec['builds'] >= rec['cap']:
        sys.exit(f'CAP REACHED: {fn} used {rec["builds"]}/{rec["cap"]} builds. No more builds: run finish.py now.')
    rec['builds'] += 1
    store.write_text(json.dumps(data, indent=1, sort_keys=True) + '\n', encoding='utf-8', newline='\n')
    r = subprocess.run([sys.executable, '-I', str(proj / 'notes/tools/fdiff.py'), unit, fn, *args[2:]],
                       capture_output=True, text=True, errors='replace', timeout=900)
    out = (r.stdout + r.stderr).rstrip()
    m = re.search(rf'^{re.escape(fn)}: orig (\d+) lines, ours (\d+) lines, (\d+) differing', out, re.M)
    if m and m.group(3) == '0':
        rec['last'] = 'no differing lines'
    elif 'only numbering/labels/pool' in out and not re.search(r'^best variants', out, re.M):
        rec['last'] = 'only numbering/labels/pool'
        if rec['builds'] >= 3:
            rec['good_enough'] = True
            rec['cap'] = rec['builds']
    elif r.returncode:
        rec['last'] = 'build failed'
    else:
        rec['last'] = 'differs'
    store.write_text(json.dumps(data, indent=1, sort_keys=True) + '\n', encoding='utf-8', newline='\n')
    print(out)
    left = rec['cap'] - rec['builds']
    note = ' GOOD-ENOUGH reached: stop and run finish.py.' if rec['good_enough'] else ''
    print(f'[build {rec["builds"]}/{rec["cap"]} for {fn}; {left} left]{note}')
    sys.exit(r.returncode)
