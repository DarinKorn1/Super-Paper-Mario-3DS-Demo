"""Print an m2c first draft of one function.

usage: python -I notes/tools/m2c_draft.py <file>.c <function> [--no-context]
Uses the original assembly in build/EU0/asm/<file>.s and, as type context, the file's headers (compiler preprocessor).
If m2c cannot parse the context it retries without. Needs C:/Users/<you>/m2c and m2c-venv. Not counted as a build.
The draft is a starting point only: types, float constants and control flow still need checking.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

dec = Path(__file__).resolve().parents[2] / 'spm-decomp'
m2c = Path.home() / 'm2c'
python = Path.home() / 'm2c-venv/Scripts/python.exe'
args = [a for a in sys.argv[1:] if a != '--no-context']
if len(args) != 2:
    sys.exit(__doc__)
stem, fn = args[0].removesuffix('.c'), args[1]
asm = dec / ('build/EU0/relF/asm' if (dec / 'rel' / f'{stem}.c').exists() else 'build/EU0/asm') / f'{stem}.s'
if not (python.exists() and (m2c / 'm2c/main.py').exists() and asm.exists()):
    sys.exit(f'no draft: m2c or {asm.name} missing; carry on without it')


def run(extra):
    # -I hides the script folder, so put the m2c checkout on the path explicitly
    boot = 'import sys; sys.path.insert(0, sys.argv.pop(1)); from m2c.main import main; main()'
    cmd = [str(python), '-I', str(runner), str(m2c), '--target', 'ppc-mwcc-c', '--function', fn, *extra, str(asm)]
    runner.write_text(boot.replace('; ', '\n') + '\n', encoding='utf-8')
    return subprocess.run(cmd, capture_output=True, text=True, errors='replace', timeout=240)


with tempfile.TemporaryDirectory() as tmp:
    runner = Path(tmp) / 'run_m2c.py'
    ctx, out, used = Path(tmp) / 'ctx.c', None, False
    if '--no-context' not in sys.argv:
        src = (dec / ('rel' if (dec / 'rel' / f'{stem}.c').exists() else 'src') / f'{stem}.c').read_text(encoding='utf-8', errors='replace')
        inc = Path(tmp) / 'inc.c'
        inc.write_text(''.join(ln.strip() + '\n' for ln in src.splitlines() if ln.lstrip().startswith('#include')),
                       encoding='utf-8')
        dirs = [x for d in ('include', 'spm-headers/include', 'spm-headers/decomp') for x in ('-i', d)]
        r = subprocess.run([str(dec / 'build/compilers/GC/3.0a5.2/mwcceppc.exe'), '-I-', *dirs, '-d', 'DECOMP', '-d',
                            'SPM_EU0', '-d', 'M2C', '-stderr', '-E', str(inc)], cwd=dec, capture_output=True,
                           text=True, errors='replace', timeout=240)
        if r.returncode == 0:
            text = '\n'.join(ln for ln in r.stdout.splitlines() if not ln.startswith('#'))
            # MWCC lets a struct tag be used as a type name inside the headers; declare those names for m2c
            tags = dict.fromkeys(re.findall(r'\bstruct\s+(_\w+)', text))
            ctx.write_text(''.join(f'typedef struct {t} {t};\n' for t in tags) + text, encoding='utf-8')
        if r.returncode == 0 and ctx.exists():
            for _ in range(15):  # the same shorthand for names without a tag: add them as they are reported
                out = run(['--context', str(ctx), '--no-cache'])
                used = out.returncode == 0 and 'Decompilation failure' not in out.stdout
                bad = re.search(r'before: (\w+) at line', out.stdout + out.stderr)
                if used or not bad:
                    break
                name = bad.group(1)
                ctx.write_text(f'typedef struct {name} {name};\n' + ctx.read_text(encoding='utf-8'), encoding='utf-8')
            if not used:
                print('// header context rejected: ' + ' '.join((out.stdout + out.stderr).split())[:300])
    if not used:
        out = run([])
    lines = out.stdout.splitlines()
    if out.returncode or not lines:
        sys.exit('no draft: ' + (out.stderr or out.stdout).strip()[-300:])
    print(f'// m2c draft ({"with" if used else "without"} header context)')
    print('\n'.join(lines[:250]))
    if len(lines) > 250:
        print(f'// ... {len(lines) - 250} more lines cut')
