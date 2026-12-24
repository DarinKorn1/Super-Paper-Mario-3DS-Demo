"""Check a hybrid unit's C functions against the original: data VALUES, not just labels, and duplicated variables.

usage: python -I notes/tools/hybrid_check.py <file.c> [--root spm-decomp-test] [--funcs a,b,...] [--positional]
(near-misses: when the relocations of a function are not at the same offsets as the original's, or differ at the same offsets,
they are matched as a bag: every C reference needs an equal original one and vice versa; --positional pairs strictly by position)

Compares every relocation in each C function of build/EU0/src/<stem>.o with the same relocation in the original split
object build/EU0/obj/<stem>.o (paired by offset; by order for near-misses whose relocation offsets differ). For each pair:
  CALL    a call/branch target with a different name
  VALUE   a constant (float, double, string, table word) whose bytes differ from the original's
  DUP     the C object defines its OWN copy of a writable variable (.bss/.sbss/.data/.sdata) that the original code
          keeps elsewhere: the C half and the original-assembly half then use two different variables (the hybrid bug)
  EXTERN  C refers by name to a different object than the original does
  ALIGN   a C data object whose original address had stricter alignment than the C section provides
Original values are read from the sanity build (byte-identical to the game). Prints names, addresses and counts only:
no game bytes or assembly. Writes the same text to hybrid/<stem>.check.txt (never commit: names only, but keep it local).
"""
import struct
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
args = sys.argv[1:]
if not args or args[0].startswith('-'):
    sys.exit(__doc__)
f = args[0]
stem = Path(f).with_suffix('').as_posix()
t = root / (args[args.index('--root') + 1] if '--root' in args else 'spm-decomp-test')
only = set(__import__('re').split(r',(?![^<]*>)', args[args.index('--funcs') + 1])) if '--funcs' in args else None
POSITIONAL = '--positional' in args  # pair relocations strictly by position (old behaviour), no bag matching
RELF = '--rel' in args  # a relF unit: original = build/EU0/relF/obj/<unit>.o, symbols = config/EU0/relF/symbols.txt, values read from that object
WRITABLE = ('.bss', '.sbss', '.data', '.sdata', '.sbss2')
CONST = ('.rodata', '.sdata2')


class Elf:
    def __init__(self, path):
        b = self.b = Path(path).read_bytes()
        shoff, = struct.unpack_from('>I', b, 0x20)
        shnum, shstrndx = struct.unpack_from('>HH', b, 0x30)
        sh = [struct.unpack_from('>IIIIIIIIII', b, shoff + i * 40) for i in range(shnum)]
        names = sh[shstrndx][4]
        self.sec = [dict(name=self.cstr(names + s[0]), type=s[1], off=s[4], size=s[5], link=s[6], info=s[7],
                         align=s[8]) for s in sh]
        self.syms = []
        for s in self.sec:
            if s['type'] == 2:
                strtab = self.sec[s['link']]['off']
                for i in range(s['size'] // 16):
                    n, v, sz, info, _, shndx = struct.unpack_from('>IIIBBH', b, s['off'] + i * 16)
                    self.syms.append(dict(name=self.cstr(strtab + n), value=v, size=sz, type=info & 15,
                                          bind=info >> 4, shndx=shndx))
        self.rela = {}  # target section index -> [(offset, type, sym, addend)]
        for s in self.sec:
            if s['type'] == 4:
                lst = self.rela.setdefault(s['info'], [])
                for i in range(s['size'] // 12):
                    o, inf, a = struct.unpack_from('>IIi', b, s['off'] + i * 12)
                    lst.append((o, inf & 255, self.syms[inf >> 8], a))
                lst.sort(key=lambda r: r[0])

    def cstr(self, o):
        return self.b[o:self.b.index(b'\0', o)].decode('latin-1')

    def funcs(self):
        return {s['name']: s for s in self.syms if s['type'] == 2 and s['shndx'] and s['size']}

    def secname(self, i):
        return self.sec[i]['name'] if 0 < i < len(self.sec) else ''

    def data(self, shndx, off, n):
        s = self.sec[shndx]
        if s['type'] == 8:
            return bytes(n)
        return self.b[s['off'] + off:s['off'] + off + n]


def load_symbols():
    out = {}
    for ln in (t / ('config/EU0/relF/symbols.txt' if RELF else 'config/EU0/symbols.txt')).read_text(encoding='utf-8', errors='replace').splitlines():
        if ' = ' not in ln or ':0x' not in ln:
            continue
        name, rest = ln.split(' = ', 1)
        sec, addr = rest.split(';')[0].strip().split(':0x')
        size = int(rest.split('size:0x')[1].split()[0], 16) if 'size:0x' in rest else 0
        out[name.strip()] = (sec, int(addr, 16), size, 'scope:local' in rest)
    return out


class Dol:
    def __init__(self, path):
        b = self.b = Path(path).read_bytes()
        offs = struct.unpack_from('>18I', b, 0)
        addrs = struct.unpack_from('>18I', b, 0x48)
        sizes = struct.unpack_from('>18I', b, 0x90)
        self.segs = [(a, s, o) for o, a, s in zip(offs, addrs, sizes) if s]

    def read(self, addr, n):
        for a, s, o in self.segs:
            if a <= addr < a + s:
                return self.b[o + addr - a:o + addr - a + n]
        return bytes(n)  # .bss/.sbss: zero at load


# header names (e.g. npcTribes) that symbols.txt lists under a placeholder: "address:name" lines
lst = t / 'spm-headers/linker/spm.eu0.lst'
named = {n: int(a, 16) for a, _, n in (ln.strip().partition(':') for ln in lst.read_text().splitlines())
         if len(a) == 8 and n and all(x in '0123456789abcdefABCDEF' for x in a)}
c = Elf(t / f'build/EU0/src/{stem}.o')
o = Elf(t / (f'build/EU0/relF/obj/{stem}.o' if RELF else f'build/EU0/obj/{stem}.o'))
syms = load_symbols()
main_syms = {}
if RELF:
    for ln in (t / 'config/EU0/symbols.txt').read_text(encoding='utf-8', errors='replace').splitlines():
        if ' = ' in ln and ':0x' in ln:
            nm, rest = ln.split(' = ', 1)
            sc, ad = rest.split(';')[0].strip().split(':0x')
            main_syms[nm.strip()] = (sc, int(ad, 16))
sanity = t / 'build/dolphin/sanity/main.dol'
if RELF:
    sanity = t / 'build/EU0/main.dol'  # unused for relF values
# on master the normal build is byte-identical to the game when its checksums are OK
dol = Dol(sanity if sanity.exists() else t / 'build/EU0/main.dol')
cf, of = c.funcs(), o.funcs()
lines, counts, dups = [], {}, {}


by_addr = sorted((a, n, s) for n, (_, a, s, _) in syms.items())


def name_at(addr):
    """Original symbol at (or containing) addr, for messages."""
    import bisect
    i = bisect.bisect_right(by_addr, (addr, '￿', 0)) - 1
    if i >= 0:
        a, n, s = by_addr[i]
        if a == addr:
            return n
        if a < addr < a + max(s, 1):
            return f'{n}+{addr - a:#x}'
    return f'{addr:#010x}'


def note(kind, fn, text):
    ln = f'{kind:6} {fn}: {text}'
    if ln in lines:
        return  # the same pair seen again (e.g. the @ha and @l halves of one address)
    counts[kind] = counts.get(kind, 0) + 1
    lines.append(ln)


def show(bs):
    if len(bs) == 4:
        return f'{struct.unpack(">f", bs)[0]!r}f/0x{bs.hex()}'
    if len(bs) == 8:
        return f'{struct.unpack(">d", bs)[0]!r}'
    if len(bs) % 4 == 0 and len(bs) <= 16:
        return '{' + ', '.join(f'{struct.unpack(">f", bs[i:i + 4])[0]!r}f' for i in range(0, len(bs), 4)) + '}'
    if bs == bytes(len(bs)):
        return f'{len(bs)} zero bytes'
    s = bs.split(b'\0')[0]
    return repr(s[:24].decode('latin-1')) if s and all(32 <= x < 127 or x in (9, 10) for x in s) else f'{len(bs)} bytes'


# bytes read by a PowerPC load, by primary opcode (lwz, lbz, lhz, lha, lfs, lfd and their update forms)
LOADS = {32: 4, 33: 4, 34: 1, 35: 1, 40: 2, 41: 2, 42: 2, 43: 2, 48: 4, 49: 4, 50: 8, 51: 8}


def compare(fn, cr, orr, text):
    at, ctype, cs, ca = cr
    width = LOADS.get(c.data(text, at & ~3, 4)[0] >> 2)
    _, otype, osym, oa = orr
    cname = cs['name'] if cs['type'] != 3 else c.secname(cs['shndx'])
    if osym['shndx']:  # original refers to something inside its own object (local label, extab): offset-level only
        if not RELF:
            return
        osn = o.secname(osym['shndx'])
        oname = osym['name']
        if osn not in ('.rodata', '.sdata2', '.data', '.sdata') or oname.startswith('jumptable_'):
            return
        if cs['shndx'] == 0:
            if cname == oname and oname:  # same label: the unit's own split data is linked from the original bytes, so it is the same data
                return
            note('EXTERN', fn, f'C uses {cname}+{ca:#x}, original uses its own {oname or osn}+{oa:#x}')
            return
        base = osym['value'] + oa
        n = width or (osym['size'] - oa if osym['size'] > oa else 8)
        n = min(n, 64)
        cnt = cs['size'] - ca if cs['type'] != 3 and cs['size'] > ca else n
        n = min(n, cnt)
        orel = {r[0] - base for r in o.rela.get(osym['shndx'], []) if base <= r[0] < base + n}
        crel = {r[0] - (cs['value'] + ca) for r in c.rela.get(cs['shndx'], []) if cs['value'] + ca <= r[0] < cs['value'] + ca + n}
        cb, ob = c.data(cs['shndx'], cs['value'] + ca, n), o.data(osym['shndx'], base, n)
        if not width:
            first = ob.split(bytes(1))[0]
            if first and all(32 <= x < 127 or x in (9, 10) for x in first):
                cb, ob = c.data(cs['shndx'], cs['value'] + ca, len(first) + 1), ob[:len(first) + 1]
        bad = [k for k in range(0, len(ob) - len(ob) % 4, 4) if k not in orel and k not in crel and cb[k:k + 4] != ob[k:k + 4]]
        if orel != crel:
            note('VALUE', fn, f'{cname}+{ca:#x}: relocated words differ (C {sorted(crel)}, original {sorted(orel)})')
        elif bad or (len(ob) % 4 and cb[-(len(ob) % 4):] != ob[-(len(ob) % 4):]):
            note('VALUE', fn, f'{cname}+{ca:#x} = {show(cb)} but original {oname or osn}+{oa:#x} = {show(ob)}')
        return
    oname = osym['name']
    tail = oname.rsplit('_', 1)[-1]
    if oname not in syms and len(tail) == 8 and tail.startswith('80'):  # dtk suffixes repeated local names
        addr = int(tail, 16)
        for n2, v in syms.items():
            if v[1] == addr:
                oname = n2
                break
    if oname not in syms and RELF and cs['shndx'] == 0:  # relF: the target is in main.dol (or another module): compare names / addresses
        if cname != oname:
            ma = main_syms.get(oname, (None, -1))[1]
            mc = main_syms.get(cname, (None, -2))[1]
            if ma != mc:
                note('CALL', fn, f'C refers to {cname}, original refers to {oname}')
        return
    if oname not in syms:
        note('NOSYM', fn, f'original target {oname} not in symbols.txt (not compared)')
        return
    osec, oaddr, osize, olocal = syms[oname]
    if osec == '.text':
        if cname != oname and cs['shndx'] == 0:
            note('CALL', fn, f'C calls {cname}, original calls {oname}')
        return
    if cs['shndx'] == 0:  # C extern: same object if same name, or an alias at the same address
        if cname != oname and syms.get(cname, (0, -1))[1] != oaddr and named.get(cname) != oaddr:
            note('EXTERN', fn, f'C uses {cname}+{ca:#x}, original uses {oname}+{oa:#x}')
        return
    csec = c.secname(cs['shndx'])
    coff = cs['value'] + ca
    if oname.startswith('jumptable_'):
        return  # a switch table: C's own copy points at C's own code, which is correct
    if csec in WRITABLE and not (csec == '.data' and cname.startswith('@stringBase')):
        if osec in WRITABLE:
            key = (cname, oname)
            if key not in dups:
                dups[key] = (fn, olocal)
                init = ''
                if osec in ('.data', '.sdata'):
                    word = dol.read(oaddr, 4)
                    if osize == 4 and word != bytes(4):
                        init = f'; the original starts as {name_at(struct.unpack(">I", word)[0])}, C starts at 0'
                note('DUP', fn, f'C defines its own {cname} ({csec}, {cs["size"]:#x} bytes); the original code uses '
                                f'{oname} ({osec} {oaddr:#010x}{", scope:local" if olocal else ""}) - two variables'
                                + init)
            return
    # constant (or string pool): compare the bytes that the original object holds at that spot
    n = max(1, osize - oa) if osize else 8
    if csec == '.data' and cname.startswith('@stringBase'):
        n = len(dol.read(oaddr + oa, 256).split(b'\0')[0]) + 1
    n = min(n, 64)
    if cs['type'] != 3 and cs['size'] > ca and not cs['name'].startswith('@stringBase'):
        n = min(n, cs['size'] - ca)  # do not read past C's own object into its neighbour
    if width:
        n = width  # a direct load: only these bytes are used
    else:  # address taken: if the original holds a string here, compare just the string
        first = dol.read(oaddr + oa, 256).split(b'\0')[0]
        if first and all(32 <= x < 127 or x in (9, 10) for x in first):
            n = len(first) + 1
    cb, ob = c.data(cs['shndx'], coff, n), dol.read(oaddr + oa, n)
    ptrs = {r[0] - coff: r for r in c.rela.get(cs['shndx'], []) if coff <= r[0] < coff + n and r[1] == 1}
    if ptrs:  # a table of pointers: compare what each entry points at, word by word
        for k in range(0, n - 3, 4):
            ow = struct.unpack('>I', ob[k:k + 4])[0]
            if k not in ptrs:
                if cb[k:k + 4] != ob[k:k + 4]:
                    note('VALUE', fn, f'{cname}+{ca + k:#x} = {show(cb[k:k + 4])} but original {oname}+{oa + k:#x} = '
                                      f'{show(ob[k:k + 4])}')
                continue
            _, _, ts, ta = ptrs[k]
            tname = ts['name'] if ts['type'] != 3 else c.secname(ts['shndx'])
            if ts['shndx'] == 0:
                same = syms.get(tname, (0, -1))[1] + ta == ow
            else:
                tsec = c.secname(ts['shndx'])
                cstr = c.data(ts['shndx'], ts['value'] + ta, 256).split(b'\0')[0]
                same = tsec in ('.data', '.rodata', '.sdata', '.sdata2') and cstr == dol.read(ow, 256).split(b'\0')[0]
            if not same:
                note('VALUE', fn, f'{cname}+{ca + k:#x} points at {tname}+{ta:#x}, original {oname}+{oa + k:#x} '
                                  f'points at {name_at(ow)}')
        return
    if cb != ob:
        note('VALUE', fn, f'{cname}+{ca:#x} = {show(cb)} but original {oname}+{oa:#x} = {show(ob)}')
    al = c.sec[cs['shndx']]['align'] or 1
    need = 8 if (oaddr + oa) % 8 == 0 and n == 8 else 4 if (oaddr + oa) % 4 == 0 and n >= 4 else 1
    if al < need:
        note('ALIGN', fn, f'{cname} in {csec} aligned {al}, original {oname} at {oaddr + oa:#x} needs {need}')



BAD = ('VALUE', 'CALL', 'EXTERN')


def pair_ok(fn, a, b, text):
    """True if comparing C relocation a with original relocation b finds no wrong value/call/extern (notes about
    duplicated variables and alignment are kept). Findings of a failed trial are discarded."""
    n0 = len(lines)
    saved = dict(counts)
    compare(fn, a, b, text)
    new = lines[n0:]
    if any(x.split(' ')[0] in BAD for x in new):
        del lines[n0:]
        counts.clear()
        counts.update(saved)
        return False
    return True


def bag_compare(fn, cr, orr, text):
    """Near-misses schedule instructions differently, so relocation k of C is not relocation k of the original.
    Match each C relocation to some unmatched original relocation it agrees with (same call target, same value);
    whatever stays unmatched is reported. Pairs at the same position are tried first."""
    if len(cr) > 600:
        for a, b in zip(cr, orr):
            compare(fn, a, b, text)
        return
    free = list(range(len(orr)))
    left = []
    for i, a in enumerate(cr):
        order = ([i] if i in free else []) + [j for j in free if j != i]
        for j in order:
            if pair_ok(fn, a, orr[j], text):
                free.remove(j)
                break
        else:
            left.append(i)
    # leftovers: a reference may be made one time more or less (an address built as lis+addi vs lis+lbz@l, a value loaded
    # again), so a leftover is fine when an equal one exists on the other side; otherwise it is a real difference
    for i in left:
        if not any(pair_ok(fn, cr[i], orr[j], text) for j in range(len(orr))):
            note('VALUE', fn, f'C refers to {cr[i][2]["name"] or "a section"}+{cr[i][3]:#x}, nothing like it in the original')
    for j in free:
        if not any(pair_ok(fn, cr[i], orr[j], text) for i in range(len(cr))):
            note('VALUE', fn, f'the original refers to {orr[j][2]["name"] or "a section"}+{orr[j][3]:#x}, nothing like it in C')


checked = 0
for fn, s in sorted(cf.items(), key=lambda kv: kv[1]['value']):
    if only and fn not in only:
        continue
    if fn not in of:
        note('SKIP', fn, 'not in the original object (renamed?)')
        continue
    so = of[fn]
    cr = [r for r in c.rela.get(s['shndx'], []) if s['value'] <= r[0] < s['value'] + s['size']]
    orr = [r for r in o.rela.get(so['shndx'], []) if so['value'] <= r[0] < so['value'] + so['size']]
    if [r[0] - s['value'] for r in cr] != [r[0] - so['value'] for r in orr]:
        note('LAYOUT', fn, f'{len(cr)} relocations in C, {len(orr)} in original at different offsets: matched as a bag (order ignored)')
        if POSITIONAL:
            for a, b in zip(cr, orr):
                compare(fn, a, b, s['shndx'])
        else:
            bag_compare(fn, cr, orr, s['shndx'])
    else:
        n0, saved, dsaved = len(lines), dict(counts), dict(dups)
        for a, b in zip(cr, orr):
            compare(fn, a, b, s['shndx'])
        if not POSITIONAL and any(x.split(' ')[0] in BAD for x in lines[n0:]):  # same offsets but a difference: maybe only a permuted pool or schedule
            del lines[n0:]
            counts.clear()
            counts.update(saved)
            dups.clear()
            dups.update(dsaved)
            bag_compare(fn, cr, orr, s['shndx'])
    checked += 1

# data defined by C that no C function maps to an original symbol (C-only copies, e.g. tables used only by asm)
mapped = {k[0] for k in dups}
for s in c.syms:
    sec = c.secname(s['shndx'])
    if sec in WRITABLE and s['type'] == 1 and s['name'] not in mapped and not s['name'].startswith('@'):
        note('CONLY', '-', f'C defines {s["name"]} ({sec}, {s["size"]:#x} bytes) that no compared function maps to '
                           f'an original variable: check it by hand')

head = f'{f}: {checked} C functions checked; ' + ', '.join(f'{k} {v}' for k, v in sorted(counts.items())) if counts \
    else f'{f}: {checked} C functions checked; no differences'
outdir = Path(args[args.index('--out') + 1]) if '--out' in args else t / 'hybrid'
out = outdir / f'{Path(stem).name}.check.txt'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(head + '\n' + '\n'.join(lines) + '\n', encoding='utf-8')
# for hybrid.py --share-data: "<C name> <original name> <global|local>" per duplicated variable
(out.parent / f'{Path(stem).name}.dups.txt').write_text(
    ''.join(f'{cn} {on} {"local" if lo else "global"}\n' for (cn, on), (_, lo) in dups.items()), encoding='utf-8')
print(head)
for ln in lines[:40]:
    print(ln)
if len(lines) > 40:
    print(f'... {len(lines) - 40} more in {out}')
