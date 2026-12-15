"""Link a partly decompiled main.dol file as a hybrid: our C for the functions we have, original assembly for the rest.
Only for the Dolphin test worktree (spm-decomp-test, branch test/dolphin). Never touches spm-decomp or master.

usage: python -I notes/tools/hybrid.py <file.c> [--rounds N] [--asm f1,f2,...] [--share-data]

  --asm f1,f2     keep these C functions as original assembly (exact-only builds, halving a bug down)
  --share-data    run hybrid_check.py first; every variable C defines a second copy of (its DUP lines) becomes an
                  `extern` of the original, so the C half and the assembly half use ONE variable. Without this, data
                  the two halves share is split in two (e.g. C allocates `wp`, the assembly still reads the NULL original).

How it works:
  1. Lists the file's functions from dtk's disassembly build/EU0/asm/<file>.s (written by every build's split step).
  2. A function is "from C" if src/<file.c> defines it (not a `// NOT_DECOMPILED` stub, not wrapped in HYBRID_ASM).
  3. Writes hybrid/<file>.s: the disassembly minus the "from C" functions (and their exception-table entries).
     Stubs, deferred huge functions and all data stay original assembly, so the game keeps working.
  4. Marks the unit Equivalent in configure.py, builds with --non-matching (tools/project.py links our C object and
     the hybrid assembly object together; that two-object link is a test/dolphin-only patch).
  5. If the link fails, it fixes the cause and builds again, up to N rounds (default 25):
     - our C needs a file-local symbol of the assembly half  -> that symbol is made global in hybrid/<file>.s
     - our C needs a symbol that cannot be reached (compiler `@` names, locals of other files)
                                                             -> that C function is kept as original assembly
     - assembly elsewhere needs a function our C makes static, or a label inside a replaced function
                                                             -> that function is kept as original assembly
     A function kept as assembly is wrapped in `#if 0 // HYBRID_ASM <name>` in src/<file.c> (unless it is static).
  6. Prints which functions come from C and which stayed assembly (with the reason), and writes
     hybrid/<file>.report.txt. Commits the result on test/dolphin. Never prints game assembly.
"""
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
t = root / 'spm-decomp-test'
WRAP_A = '#if 0 // HYBRID_ASM {}\n'
WRAP_B = '#endif // HYBRID_ASM {}\n'


def sh(cmd, timeout=3600, check=False):
    r = subprocess.run(cmd, cwd=t, capture_output=True, text=True, errors='replace', timeout=timeout)
    if check and r.returncode != 0:
        sys.exit(f'FAILED: {" ".join(map(str, cmd))}\n' + '\n'.join((r.stdout + r.stderr).splitlines()[-20:]))
    return r


def find_def(text, name):
    """(start, end, is_static) of the top-level C definition of name, or None."""
    for m in re.finditer(r'^[A-Za-z_][^;{}()\n#]*\b' + re.escape(name) + r'\s*\(|^EVT_DEFINE_USER_FUNC\(\s*' + re.escape(name) + r'(?=\s*\))', text, re.M):
        i, depth = m.end(), 1
        while i < len(text) and depth:
            depth += {'(': 1, ')': -1}.get(text[i], 0)
            i += 1
        j = i
        while j < len(text) and text[j] in ' \t\r\n':
            j += 1
        if j >= len(text) or text[j] != '{':
            continue
        depth, k = 0, j
        while k < len(text):
            depth += {'{': 1, '}': -1}.get(text[k], 0)
            k += 1
            if depth == 0:
                break
        line_start = text.rfind('\n', 0, m.start()) + 1
        return line_start, k, bool(re.match(r'\s*static\b', text[line_start:m.end()]))
    return None


def parse_asm(lines):
    """Function blocks: name -> (first_line, last_line, addr, size, scope)."""
    fns, i = {}, 0
    while i < len(lines):
        m = re.match(r'\.fn (\S+), (\w+)', lines[i])
        if m:
            name, scope = m.group(1), m.group(2)
            start = i
            hdr = re.match(r'# \.text:0x[0-9A-Fa-f]+ \| 0x([0-9A-Fa-f]+) \| size: 0x([0-9A-Fa-f]+)', lines[i - 1]) if i else None
            if hdr:
                start = i - 1
            j = i
            while not lines[j].startswith(f'.endfn {name}'):
                j += 1
            fns[name] = (start, j, int(hdr.group(1), 16) if hdr else 0, int(hdr.group(2), 16) if hdr else 0, scope)
            i = j
        i += 1
    return fns


def write_hybrid(lines, fns, removed, glob):
    out, skip_until = [], None
    starts = {fns[n][0]: n for n in removed}
    # exception index entries that point at removed functions, and the extab blocks they use
    drop_obj = set()
    for k, ln in enumerate(lines):
        m = re.match(r'\.obj "(@eti_[0-9A-F]+)"', ln)
        if m:
            body = ' '.join(lines[k:k + 6])
            f = re.search(r'\.4byte (\S+)', body)
            if f and f.group(1) in removed:
                drop_obj.add(m.group(1))
                e = re.search(r'\.4byte "(@etb_[0-9A-F]+)"', body)
                if e:
                    drop_obj.add(e.group(1))
    k = 0
    while k < len(lines):
        ln = lines[k]
        if k in starts:
            k = fns[starts[k]][1] + 1
            continue
        # jump table of a function that is now C: C builds its own, and this one points at labels that are gone
        m = re.match(r'\.obj "?(jumptable_[0-9A-Fa-f]+)"?,', ln)
        if m and k + 1 < len(lines):
            f = re.match(r'\s*\.rel (\S+),', lines[k + 1])
            if f and f.group(1) in removed:
                while not lines[k].startswith('.endobj'):
                    k += 1
                k += 1
                continue
        m = re.match(r'\.obj "(@et[bi]_[0-9A-F]+)"', ln)
        if m and m.group(1) in drop_obj:
            if out and out[-1].startswith('# extab'):
                out.pop()
            while not lines[k].startswith('.endobj'):
                k += 1
            k += 1
            continue
        m = re.match(r'(\.fn|\.obj) "?([^",]+)"?, local', ln)
        if m and m.group(2) in glob:
            ln = ln.replace(', local', ', global')
        m = re.match(r'\.hidden "?([^"\s]+)"?', ln)
        if m and m.group(1) in glob:
            k += 1
            continue
        m = re.match(r'(lbl_[0-9A-F]+|[A-Za-z_]\w*):\s*$', ln)
        if m and m.group(1) in glob:
            out.append(f'.global {m.group(1)}')
        out.append(ln)
        k += 1
    return '\n'.join(out) + '\n'


def wrap(src_text, name):
    d = find_def(src_text, name)
    if not d or d[2]:
        return src_text, False
    a, b, _ = d
    return src_text[:a] + WRAP_A.format(name) + src_text[a:b] + '\n' + WRAP_B.format(name) + src_text[b:], True


def c_functions(src_text, names):
    plain = re.sub(r'#if 0 // HYBRID_ASM (\S+)\n.*?#endif // HYBRID_ASM \1\n', '', src_text, flags=re.S)
    out = {}
    for n in names:
        d = find_def(plain, n)
        if d:
            out[n] = d[2]
    return out


def share_data(src_text, stem):
    """Point C's own copies of variables at the originals the assembly half uses (hybrid/<stem>.dups.txt, written by
    hybrid_check.py). Returns (text, shared names, names that could not be shared)."""
    p = t / 'hybrid' / f'{Path(stem).name}.dups.txt'
    shared, failed = [], []
    for ln in (p.read_text(encoding='utf-8').splitlines() if p.exists() else []):
        cname, oname, scope = ln.split()
        if scope != 'global':
            failed.append(f'{cname} (original {oname} is file-local)')
            continue
        m = re.search(r'^(?!extern\b)(static\s+)?([A-Za-z_][^;=(){}\n#]*?)\b' + re.escape(cname) + r'\b(\s*(?:\[[^\]]*\])*)\s*;[^\n]*\n',
                      src_text, re.M)
        if not m:
            failed.append(f'{cname} (no plain top-level definition: initialised or function-local)')
            continue
        if cname != oname and re.search(r'\b' + re.escape(oname) + r'\b', src_text[:m.start()]):
            failed.append(f'{cname} ({oname} is already used earlier in the file under another name/type)')
            continue
        new = f'// HYBRID_DATA {cname}: use the original variable the assembly half uses\n'
        new += f'extern {m.group(2)}{oname}{m.group(3)};\n'
        if cname != oname and m.group(3).strip():
            new += f'#define {cname} {oname}\n'
        elif cname != oname:  # keeps C's own type even where a later #define below views oname as another type
            new += f'#define {cname} (*({m.group(2).strip()} *) &{oname})\n'
        # the file may already declare the original under another type (two names for one variable): from that
        # declaration on, view the variable through a cast (a macro does not re-expand its own name)
        later = re.search(r'^\s*extern\s+([^;]*?)\b' + re.escape(oname) + r'\s*;[^\n]*\n', src_text[m.end():], re.M)
        if cname != oname and later:
            a, b = m.end() + later.start(), m.end() + later.end()
            src_text = src_text[:a] + f'#define {oname} (*({later.group(1).strip()} *) &{oname}) // HYBRID_DATA\n' + \
                src_text[b:]
        src_text = src_text[:m.start()] + new + src_text[m.end():]
        shared.append(f'{cname} -> {oname}' if cname != oname else cname)
    return src_text, shared, failed


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    f = sys.argv[1]
    rounds = int(sys.argv[sys.argv.index('--rounds') + 1]) if '--rounds' in sys.argv else 25
    force_asm = sys.argv[sys.argv.index('--asm') + 1].split(',') if '--asm' in sys.argv else []
    stem = f[:-2]
    if not sh(['git', 'branch', '--show-current']).stdout.strip().startswith('test/dolphin'):
        sys.exit('REFUSED: spm-decomp-test is not on test/dolphin')
    asm_path = t / 'build/EU0/asm' / f'{stem}.s'
    srcp = t / 'src' / f
    if not asm_path.exists() or not srcp.exists():
        sys.exit(f'missing {asm_path} or {srcp} (run a build first)')
    lines = asm_path.read_text(encoding='utf-8', errors='replace').splitlines()
    if not any(re.match(r'\.text\b|\.section \.text', ln) for ln in lines):
        sys.exit(f'{f} has no .text in the original (not a code file)')
    fns = parse_asm(lines)

    cfg = t / 'configure.py'
    c = cfg.read_text(encoding='utf-8')
    for st in ('NonMatching', 'Matching', 'Equivalent'):
        old = f'Object({st}, "{f}")'
        if old in c:
            c = c.replace(old, f'Object(Equivalent, "{f}")')
            break
    else:
        sys.exit(f'configure.py has no simple Object(..., "{f}") line')
    cfg.write_text(c, encoding='utf-8', newline='\n')

    hy = t / 'hybrid'
    hy.mkdir(exist_ok=True)
    keep, glob = {}, set()  # keep: name -> reason
    src_text = srcp.read_text(encoding='utf-8', errors='replace')
    for n in force_asm:
        src_text, done = wrap(src_text, n)
        if done:
            keep[n] = 'asked for (--asm)'
        else:
            print(f'--asm {n}: not wrapped (static, already wrapped, or no definition)')
    shared, unshared = [], []
    if '--share-data' in sys.argv:
        src_text, shared, unshared = share_data(src_text, stem)
    srcp.write_text(src_text, encoding='utf-8', newline='\n')
    for rnd in range(1, rounds + 1):
        src_text = srcp.read_text(encoding='utf-8', errors='replace')
        cf = c_functions(src_text, fns)
        removed = {n for n in cf if n not in keep}
        (hy / f'{stem}.s').write_text(write_hybrid(lines, fns, removed, glob), encoding='utf-8', newline='\n')
        sh([sys.executable, 'configure.py', '--non-matching'], timeout=600, check=True)
        r = sh(['ninja'])
        log = r.stdout + r.stderr
        if r.returncode == 0:
            break
        und = re.findall(r'Undefined\s*:\s*"([^"]+)"\s*(?:#|>>>)?\s*Referenced from "([^"]+)" in "?([^"\s]+?)"?\s', log)
        dup = re.findall(r'"([^"]+)"[^\n]*(?:multiply|already)[- ]defined', log)
        if not und and not dup:
            import os
            if os.environ.get('HYBRID_LOG'):                 # debugging aid: keep the whole build output
                Path(os.environ['HYBRID_LOG']).write_text(log, encoding='utf-8', errors='replace')
            print('\n'.join([x for x in log.splitlines() if 'rror' in x or 'FAILED' in x][-15:]))
            sys.exit(f'round {rnd}: build failed for a reason this script does not handle (see lines above)')
        changed = False
        local_asm = {n for n, v in fns.items() if v[4] == 'local'} | set(re.findall(r'^\.obj "?([^",]+)"?, local', '\n'.join(lines), re.M)) \
            | set(re.findall(r'^(lbl_[0-9A-F]+):', '\n'.join(lines), re.M))
        for sym, ref, obj in und:
            mine_c = Path(obj).stem == stem and not obj.startswith('hybrid')
            if sym in removed and cf.get(sym):           # asm needs a function our C made static
                keep[sym] = 'static in C; original assembly still calls it'
                changed = True
            elif sym in removed:
                keep[sym] = f'symbol needed by {ref}'
                changed = True
            elif re.match(r'(?:\.L_|lbl_)([0-9A-F]{8})$', sym) and not sym.startswith('@'):
                a = int(sym[-8:], 16)
                owner = next((n for n in removed if fns[n][2] <= a < fns[n][2] + fns[n][3]), None)
                if owner:
                    keep[owner] = f'label {sym} inside it is used elsewhere (e.g. a jump table)'
                    changed = True
                elif sym in local_asm and sym not in glob:
                    glob.add(sym)
                    changed = True
                elif mine_c and ref in removed:
                    keep[ref] = f'C needs unreachable symbol {sym}'
                    changed = True
            elif sym in local_asm and not sym.startswith('@') and sym not in glob:
                glob.add(sym)
                changed = True
            elif ref in removed:
                keep[ref] = f'C needs unreachable symbol {sym}'
                changed = True
        for sym in dup:
            if sym in removed:
                keep[sym] = 'defined twice'
                changed = True
        for n in list(keep):
            if n in removed:
                src_text, done = wrap(src_text, n)
        srcp.write_text(src_text, encoding='utf-8', newline='\n')
        if not changed:
            print('\n'.join(log.splitlines()[-15:]))
            sys.exit(f'round {rnd}: link errors this script cannot resolve (see above)')
    else:
        sys.exit(f'gave up after {rounds} rounds')

    src_text = srcp.read_text(encoding='utf-8', errors='replace')
    cf = c_functions(src_text, fns)
    from_c = sorted(n for n in cf if n not in keep)
    stubs = sorted(n for n in fns if n not in cf and n not in keep)
    rep = [f'{f}: hybrid link OK after {rnd} round(s)',
           f'from C ({len(from_c)}): ' + ', '.join(from_c),
           f'kept as original assembly because C could not be linked ({len(keep)}):'] + \
          [f'  {n}: {why}' for n, why in sorted(keep.items())] + \
          [f'original assembly because not decompiled ({len(stubs)}): ' + ', '.join(stubs),
           f'local symbols made global in hybrid/{stem}.s: {len(glob)}']
    if '--share-data' in sys.argv:
        rep += [f'variables shared with the assembly half ({len(shared)}): ' + ', '.join(shared),
                f'variables that could NOT be shared ({len(unshared)}): ' + ', '.join(unshared)]
    (hy / f'{stem}.report.txt').write_text('\n'.join(rep) + '\n', encoding='utf-8', newline='\n')
    print('\n'.join(rep))
    sh(['git', 'add', 'configure.py', 'src', f'hybrid/{stem}.report.txt'], check=True)
    sh(['git', 'commit', '-q', '-m', f'test/dolphin: hybrid {f}'], check=False)


if __name__ == '__main__':
    main()
