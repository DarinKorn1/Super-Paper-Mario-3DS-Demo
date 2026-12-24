"""DRAFT (2026-12-21, not run on the queue): classify a near-miss's differences.

Question it answers: are the remaining differences of a function only register numbering / instruction
ordering / pool offsets ("cosmetic"), or does the function do something different ("logic")?

Usage (python -I notes/tools/classify_diff.py ...):
  --orig-asm FILE --ours-asm FILE --function NAME     both are dtk .s files (original: build/EU0/asm/<unit>.s,
                                                       ours: the same function in our compiled object, disassembled
                                                       the way fdiff.py does it)
  --selftest                                           runs on a few invented snippets (no game code)

Verdict, from the strongest signal to the weakest (the first that applies wins):
  IDENTICAL      the bodies are equal after labels are renamed
  REG_ONLY       same instructions in the same order, only register numbers differ, and the renaming is one
                 consistent mapping (a bijection) inside each hunk
  POOL_ONLY      as REG_ONLY plus differences in `addi rX, rY, imm` that are string-pool offsets
  ORDER_ONLY     the same multiset of instructions (registers blanked) in a different order, and every moved
                 instruction has an unchanged data dependency set (see `moved_is_safe`)
  COSMETIC_MIX   a mix of the three above
  LOGIC          anything else: different opcodes, different call targets, different constants, different
                 branch conditions, an inconsistent register mapping, or instructions added or removed
  Every LOGIC verdict lists the reasons. It is a triage aid: the final judge stays check_values.py (values) and the
  official percentage (bytes). A COSMETIC verdict never means "matched", it means "stop changing the logic;
  only reordering/register tricks remain" and feeds the "good enough" rule (CLAUDE.md, matching rules).

Signals used (all computed on normalised lines):
  1. opcode multiset      added, removed or swapped opcodes -> LOGIC (a swapped bne/beq, lwz/lbz, add/subf ...)
  2. call targets         the sequence of `bl SYM` targets must be equal, in order (calls are side effects)
  3. symbol refs          the multiset of SYM@ha/@l/@sda21 references and float/int pool labels must be equal
  4. immediates           the multiset of immediate operands (li, addi, cmpwi, rlwinm masks ...) must be equal,
                          except `addi` pool offsets
  5. branch shape         the number of branches and the opcode of each (beq/bne/blt ...) in order
  6. register bijection   inside each differing hunk, orig register -> our register must be a function and
                          injective, else a value is being read from a different place -> LOGIC
  7. order-only check     for a reordered hunk, a moved instruction may not cross a store, a call, a branch or
                          an instruction that defines/uses one of its registers (conservative)
"""
import argparse
import collections
import difflib
import re
import sys

REG = re.compile(r'\b(r|f|cr)(\d+)\b')
STORE_OR_CALL = re.compile(r'^(st|bl\b|b\b|bc|bdn|blr|sc\b|sync|isync|eieio|dcb|icb|mt|psq_st)')
BRANCH = re.compile(r'^(b|bl|bc|bdnz|bdz|beq|bne|blt|bgt|ble|bge|bso|bns|blr|bctr|bctrl|bnelr|beqlr|bltlr|bgtlr|blelr|bgelr)\b')


def functions(path):
    """{name: [lines]} from a dtk .s file (the same reader fdiff.py uses)."""
    out, name, body = {}, None, []
    for line in open(path, encoding='utf-8', errors='replace'):
        s = line.strip()
        if s.startswith('.fn '):
            name, body = s[4:].split(',')[0].strip().strip('"'), []
        elif s.startswith('.endfn'):
            if name:
                out[name] = body
            name = None
        elif name and s:
            s = re.sub(r'^/\*.*?\*/\s*', '', s)
            if s and not s.startswith('#'):
                body.append(re.sub(r'\s+', ' ', s))
    return out


def normalise(body):
    names = {}
    referenced = {m.group(0) for l in body if not l.endswith(':') for m in re.finditer(r'\.L_\w+', l)}
    body = [l for l in body if not (re.fullmatch(r'\.L_\w+:', l) and l[:-1] not in referenced)]  # labels nothing jumps to
    for l in body:
        m = re.match(r'(\.L_\w+):', l)
        if m:
            names[m.group(1)] = f'.L{len(names)}'
    out = [re.sub(r'\.L_\w+', lambda m: names.get(m.group(0), m.group(0)), l) for l in body]
    # unnamed pool constants / strings (orig: lbl_805af7c4, ours: "@1907") are the same kind of thing: the
    # VALUE behind them is not visible here, check_values.py compares it
    return [re.sub(r'lbl_[0-9a-fA-F]{8}|[A-Za-z_]\w*\$\d+(?=@|\s|,|$)|"?@\d+(?:@\w+)?"?(?=@)|"?@\d+"?(?=[@(,\s]|$)', 'POOL', l) for l in out]


def blank(line):
    """The line with register numbers blanked (symbols and immediates stay)."""
    line = re.sub(r'("[^"]*"|[\w.$]+)@(ha|l|sda21|sda2)\b', r'SYM@\2', line)
    line = re.sub(r'-?(0x)?[0-9a-fA-F]+\(r1\)', 'STK(r1)', line)  # frame layout
    line = re.sub(r'\.L\d+', '.LN', line)
    line = re.sub(r'^addi r1 r1 -?\S+$|^addi r1, r1, -?\S+$', 'addi r1, r1, FRAME', line)
    return REG.sub(lambda m: m.group(1) + 'N', line)


def pool_blank(line):
    return re.sub(r'^(addi \S+ \S+) -?(0x)?[0-9a-fA-F]+$', r'\1 IMM', blank(line))


def opcode(line):
    return line.split(' ', 1)[0]


def regs(line):
    return [m.group(0) for m in REG.finditer(line)]


COMMUTATIVE = {'add', 'mullw', 'mulhw', 'and', 'or', 'xor', 'nor', 'fadd', 'fadds', 'fmul', 'fmuls', 'cmpw', 'cmplw'}
FMA_FAMILY = {'fmadd', 'fmadds', 'fmsub', 'fmsubs', 'fnmadd', 'fnmadds', 'fnmsub', 'fnmsubs'}


def fshape(line):
    """Shape of an instruction for the data-flow signature: registers blanked, and the low half of an address or a
    plain addi constant treated alike (a pool or stack offset, whose value check_values.py judges)."""
    return re.sub(r'^(addi rN, rN,) (SYM@l|-?(0x)?[0-9a-fA-F]+)$', r'\1 IMM', blank(line))


def flow_sig(lines):
    """Register-agnostic, order-agnostic data flow: a multiset of edges (producer shape, consumer shape, operand
    slot). Two functions that differ only in register numbering, scheduling or pool labels have the same one;
    a value that now comes from a different instruction, or an operand that changed, makes it differ."""
    last, edges, live = {}, collections.Counter(), set()
    snaps, dead_end = {}, False  # register state at each forward jump, so a label reached only by a jump starts from it
    for i, l in enumerate(lines):
        if l.endswith(':'):
            live.clear()
            if dead_end and l[:-1] in snaps:
                last = dict(snaps[l[:-1]])
            dead_end = False
            continue
        op = opcode(l)
        r = regs(l)
        tgt = re.search(r'\.L\d+', l) if BRANCH.match(op) and op not in ('bl', 'bctrl') else None
        if tgt:
            snaps.setdefault(tgt.group(0), dict(last))
        dead_end = op in ('b', 'blr', 'bctr')
        if op.startswith(('cmp', 'fcmp')):
            d = {r[0] if r and r[0].startswith('cr') else 'cr0'}
            u = [x for x in r if not x.startswith('cr')]
        elif op.startswith('st') or op.startswith('mt') or op.startswith('psq_st') or BRANCH.match(op):
            d, u = set(), list(r)
            if BRANCH.match(op) and op not in ('b', 'bl', 'blr', 'bctr', 'bctrl') and not any(x.startswith('cr') for x in r):
                u.append('cr0')
        elif r:
            d, u = {r[0]}, list(r[1:])
        else:
            d, u = set(), []
        if op.endswith('.'):
            d = set(d) | {'cr0'}
        for x in u:
            if op != 'bl':
                live.discard(x)
        if op == 'bl':
            # the argument registers of a call are consumed here: r3.. and f1.. in sequence, as far as something
            # defined them since the last call
            u = [x for k in range(3, 11) for x in ['r%d' % k]]
            u = [x for x in u if x in live]
            u += [x for x in ['f%d' % k for k in range(1, 9)] if x in live]
        def node_of(x):
            src = last.get(x)
            if src is None:
                return 'ENTRY:' + (x if x in ('r1', 'r2', 'r13') or re.fullmatch(r'r([3-9]|10)|f[1-8]', x) else x[0])
            return src if isinstance(src, str) else fshape(lines[src])
        if op in ('b', 'blr', 'bctr') or l.endswith(':'):
            live.clear()  # nothing flows on from here to the next line in the listing
        if op == 'mr' and len(r) == 2:
            last[r[0]] = node_of(r[1])  # a copy: later readers see where the copied value came from
            live.add(r[0])
            continue
        nodes = [node_of(x) for x in u]
        if op.rstrip('.') in FMA_FAMILY and len(nodes) == 3:
            nodes[:2] = sorted(nodes[:2])  # fmadd fd, a, c, b = a*c+b: the two multiplied operands commute, the added one does not
        elif op.rstrip('.') in COMMUTATIVE:
            nodes.sort()  # the order of the two operands does not matter
        elif re.fullmatch(r'(l|st)(b|h|w|fs|fd)ux?|(l|st)(b|h|w|fs|fd)x', op) and len(nodes) >= 2:
            nodes[-2:] = sorted(nodes[-2:])  # indexed access: base and index add, so their order does not matter
        for slot, node in enumerate(nodes):
            edges[(node, fshape(l), slot)] += 1
        for x in d:
            last[x] = i
            live.add(x)
        if op == 'bl':
            for x in ['r0', 'r3', 'r4', 'r5', 'r6', 'r7', 'r8', 'r9', 'r10', 'r11', 'r12', 'f0'] + ['f%d' % k for k in range(1, 14)]:
                last[x] = i
            live.clear()
            live.update(['r3', 'f1'])  # results
    return edges


def defs_uses(line):
    """Very rough: for most PowerPC forms the first register operand is the destination, except stores,
    compares and branches (no destination)."""
    r = regs(line)
    op = opcode(line)
    if not r:
        return set(), set()
    if op.startswith(('st', 'cmp', 'fcmp', 'mt', 'psq_st')) or BRANCH.match(op):
        return set(), set(r)
    return {r[0]}, set(r[1:])


def immediates(lines, skip_pool):
    out = collections.Counter()
    for l in lines:
        if skip_pool and re.match(r'^addi \S+ \S+ -?(0x)?[0-9a-fA-F]+$', l):
            continue
        if re.match(r'^addi \S+ r1 ', l):
            continue  # address of a stack local: its offset is frame layout, not logic
        l = re.sub(r'-?(0x)?[0-9a-fA-F]+\(r1\)', 'STK(r1)', l)  # stack slot / frame size
        for m in re.finditer(r'(?<![\w@.])-?(?:0x[0-9a-fA-F]+|\d+)\b', REG.sub('', l.split(' ', 1)[1] if ' ' in l else '')):
            out[m.group(0)] += 1
    return out


def calls(lines):
    return [l.split(' ', 1)[1] for l in lines if l.startswith('bl ')]


def symrefs(lines):
    # only the KIND of reference is compared: the same object is `lbl_805af7c4` in the original and `work` or
    # `"@1907"` in ours, so identity and value are left to check_values.py
    out = collections.Counter()
    for l in lines:
        for m in re.finditer(r'@(ha|l|sda21|sda2)\b', l):
            out[m.group(1)] += 1
    return out


def bijection(pairs):
    fwd, rev, bad = {}, {}, []
    for o, m in pairs:
        if fwd.setdefault(o, m) != m or rev.setdefault(m, o) != o:
            bad.append((o, m))
    return not bad, bad


def moved_is_safe(a_lines, b_lines):
    """Order-only hunk: same multiset; accept when no store/call/branch changed its position relative to the others
    and the (defs, uses) of the sequence are an order-compatible permutation: for every register, its writes
    keep their relative order against reads."""
    def segments(ls):
        # calls/branches/barriers keep their place; the stores between two of them may swap when no two of them
        # name the same offset (different fields of the same or other objects)
        segs, cur = [], []
        for l in ls:
            if re.match(r'^(st|psq_st)', opcode(l)) and not re.match(r'^st\w*u', opcode(l)):
                cur.append(blank(l))
            elif STORE_OR_CALL.match(opcode(l)) or BRANCH.match(opcode(l)):
                segs.append(cur); segs.append([blank(l)]); cur = []
            elif l.endswith(':'):
                segs.append(cur); segs.append([l]); cur = []
        segs.append(cur)
        return segs
    sa, sb = segments(a_lines), segments(b_lines)
    if [sorted(x) for x in sa] != [sorted(x) for x in sb]:
        return False, 'stores/calls/branches reordered'
    def keyed(seg):
        out = []
        for k, x in enumerate(seg):
            o = re.search(r'(-?(?:0x)?[0-9a-fA-F]+)\(r\w+\)|(\bSYM@\w+)', x)
            out.append(('STK%d' % k) if 'STK(' in x else (o.group(0) if o else x))  # stack slots are separate objects
        return out
    for ga, gb in zip(sa, sb):
        if ga == gb:
            continue
        ka, kb = keyed(ga), keyed(gb)
        for key in set(ka):
            if ka.count(key) > 1:
                # several stores name this offset (the bases may be different objects): their relative order must stay
                if [x for x, y in zip(ga, ka) if y == key] != [x for x, y in zip(gb, kb) if y == key]:
                    return False, 'two stores to the same offset swapped: ' + key
    # value flow is checked for the whole function by flow_sig() in classify()
    return True, ''


def elf_symbols(path):
    """({symbol name: (section bytes, offset)}) for the defined symbols of an ELF object (32-bit big-endian)."""
    import struct
    d = open(path, 'rb').read()
    shoff, = struct.unpack('>I', d[0x20:0x24])
    shentsize, shnum, shstrndx = struct.unpack('>HHH', d[0x2e:0x34])
    secs = [struct.unpack('>10I', d[shoff + i * shentsize:shoff + i * shentsize + 40]) for i in range(shnum)]
    out = {}
    for sh in secs:
        if sh[1] != 2:  # SHT_SYMTAB
            continue
        strs = secs[sh[6]]
        names = d[strs[4]:strs[4] + strs[5]]
        for i in range(sh[5] // 16):
            nm, val, size, info, other, shndx = struct.unpack('>IIIBBH', d[sh[4] + i * 16:sh[4] + i * 16 + 16])
            if 0 < shndx < shnum and secs[shndx][1] == 1:
                sec = secs[shndx]
                out[names[nm:names.index(b'\0', nm)].decode('ascii', 'replace')] = (d[sec[4]:sec[4] + sec[5]], val)
    return out


def dol_reader(objpath):
    """A function addr -> bytes reading the original main.dol (orig/EU0/sys/main.dol next to build/), for pool labels
    named lbl_<address> that the split object does not define itself."""
    import struct
    from pathlib import Path
    dol = Path(__file__).resolve().parents[2] / 'spm-decomp/orig/EU0/sys/main.dol'
    if not dol.exists():
        return lambda addr: b''
    d = dol.read_bytes()
    offs, addrs, sizes = struct.unpack('>18I', d[0:72]), struct.unpack('>18I', d[0x48:0x90]), struct.unpack('>18I', d[0x90:0xd8])

    def read(addr):
        for o, a, z in zip(offs, addrs, sizes):
            if z and a <= addr < a + z:
                return d[o + addr - a:o + z]
        return b''
    return read


def referenced_strings(lines, objpath):
    """Multiset of the text strings a function addresses: follows `lis sym@ha` / `addi sym@l` / `addi reg, base, off` and
    reads the NUL-terminated text at sym+off from the object's data. Compared between original and ours, because a string
    behind a pool offset decides what the function does and the opcodes cannot show it."""
    syms = elf_symbols(objpath)
    rd = dol_reader(objpath)
    regs, found = {}, collections.Counter()
    tok = re.compile(r'^"?(.+?)"?(?:\+(0x[0-9a-fA-F]+|\d+))?@(ha|l|sda21)$')

    def note(sym, off):
        mm = re.fullmatch(r'lbl_([0-9A-Fa-f]{8})', sym)
        if sym in syms or mm:
            data, base = syms[sym] if sym in syms else (rd(int(mm.group(1), 16) + off), -off)
            at = base + off
            end = data.find(b'\0', at)
            t = data[at:end] if end > at else b''
            if len(t) >= 2 and all(0x20 <= c < 0x7f or c >= 0x80 for c in t):
                found[t] += 1
    for l in lines:
        op = l.split(' ', 1)[0]
        m = re.match(r'^(\w+) (r\d+), (.*)$', l)
        if op == 'bl':
            for r in ('r0', 'r3', 'r4', 'r5', 'r6', 'r7', 'r8', 'r9', 'r10', 'r11', 'r12'):
                regs.pop(r, None)
            continue
        if not m or op.startswith(('st', 'cmp', 'b', 'mt')):
            continue
        d, rest = m.group(2), [x.strip() for x in m.group(3).split(',')]
        old = dict(regs)
        regs.pop(d, None)
        if op == 'lis' and len(rest) == 1:
            t = tok.match(rest[0])
            if t and t.group(3) == 'ha':
                regs[d] = (t.group(1), int(t.group(2), 0) if t.group(2) else 0)
        elif op == 'addi' and len(rest) == 2:
            t = tok.match(rest[1])
            if t and t.group(3) in ('l', 'sda21'):
                if t.group(3) == 'sda21' or (rest[0] in old and old[rest[0]][0] == t.group(1)):
                    off = int(t.group(2), 0) if t.group(2) else 0
                    regs[d] = (t.group(1), off)
                    note(t.group(1), off)
            elif rest[0] in old and re.fullmatch(r'-?(0x)?[0-9a-fA-F]+', rest[1]):
                sym, o = old[rest[0]]
                off = o + (int(rest[1], 0) if re.fullmatch(r'-?(0x[0-9a-fA-F]+|\d+)', rest[1]) else int(rest[1], 16))
                regs[d] = (sym, off)
                note(sym, off)
        elif op == 'mr' and len(rest) == 1 and rest[0] in old:
            regs[d] = old[rest[0]]
    return found


def string_differences(orig_lines, orig_obj, ours_lines, ours_obj):
    a, b = referenced_strings(orig_lines, orig_obj), referenced_strings(ours_lines, ours_obj)
    return sorted(((a - b) + (b - a)).keys())


def canon_fcmpu(lines):
    """`fcmpu crN, a, b` and `fcmpu crN, b, a` give the same equal/not-equal answer (NaN included: an unordered result
    is "not equal" either way). When every branch that reads that condition register before it is compared again is
    a beq or bne, put the two operands in a fixed order so the swap is not reported. If any other branch (blt, bgt,
    ble, bge, ...) reads it, or none is found, the compare is left alone."""
    out = list(lines)
    for i, l in enumerate(lines):
        m = re.fullmatch(r'fcmpu (cr\d+), (f\d+), (f\d+)', l)
        if not m:
            continue
        cr, a, b = m.groups()
        users = []
        for l2 in lines[i + 1:]:
            if re.match(r'(fcmp[uo]|cmp\w*) ' + cr + r'\b', l2) or (cr == 'cr0' and re.match(r'(cmp\w*) (?!cr)', l2)):
                break
            op = opcode(l2)
            if BRANCH.match(op) and op not in ('b', 'bl', 'blr', 'bctr', 'bctrl', 'bdnz', 'bdz'):
                mc = re.search(r'\bcr\d+\b', l2)
                if (mc.group(0) if mc else 'cr0') == cr:
                    users.append(op)
        if users and all(u in ('beq', 'bne') for u in users):
            x, y = sorted((a, b))
            out[i] = f'fcmpu {cr}, {x}, {y}'
    return out


def classify(orig, ours, string_diff=None):
    """Collects every signal (no early exit) and returns (verdict, [reasons]). Register copies (`mr`) are not a
    signal by themselves: the data-flow signature follows a copy to the value it copied, so a copy only matters when
    some consumer (an operation or a call argument) ends up reading a different value."""
    orig, ours = canon_fcmpu(normalise(orig)), canon_fcmpu(normalise(ours))
    reasons = []
    if orig == ours and not string_diff:
        return 'IDENTICAL', []
    nomr = lambda ls: [l for l in ls if opcode(l) != 'mr']
    mro, mrm = nomr(orig), nomr(ours)
    # 1. opcode multiset (register copies excluded)
    oa, ob = collections.Counter(map(opcode, mro)), collections.Counter(map(opcode, mrm))
    if oa != ob:
        diff = {k: (oa[k], ob[k]) for k in set(oa) | set(ob) if oa[k] != ob[k]}
        reasons.append(f'opcode counts differ (orig, ours): {diff}')
    # 2. call targets in order
    if calls(orig) != calls(ours):
        reasons.append('call sequence differs')
    # 3. symbol refs
    if symrefs(orig) != symrefs(ours):
        reasons.append('symbol/constant references differ')
    # 4. immediates (pool offsets excluded)
    if immediates(mro, True) != immediates(mrm, True):
        reasons.append('immediate operands differ')
    # 5. branch opcodes in order
    bo = [opcode(l) for l in orig if BRANCH.match(opcode(l))]
    bm = [opcode(l) for l in ours if BRANCH.match(opcode(l))]
    if bo != bm and sorted(bo) == sorted(bm):
        reasons.append('branches in a different order (may be a block reorder: check by hand)')
    elif bo != bm:
        reasons.append('branch opcodes differ')
    # 6. hunks (copies left out: the flow signature below judges them)
    sm = difflib.SequenceMatcher(None, mro, mrm, autojunk=False)
    kinds = set()
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        a, b = mro[i1:i2], mrm[j1:j2]
        if len(a) == len(b) and [blank(x) for x in a] == [blank(x) for x in b]:
            kinds.add('REG')
        elif len(a) == len(b) and [pool_blank(x) for x in a] == [pool_blank(x) for x in b]:
            kinds.add('POOL')
        elif sorted(map(pool_blank, a)) == sorted(map(pool_blank, b)):
            ok, why = moved_is_safe(a, b)
            if not ok:
                reasons.append(f'reordered lines {i1 + 1}-{i2}: {why}')
            kinds.add('ORDER')
        else:
            # a moved instruction shows up as a delete here and an insert elsewhere: judge the whole window
            ops = [o for o in sm.get_opcodes() if o[0] != 'equal']
            wa, wb = mro[ops[0][1]:ops[-1][2]], mrm[ops[0][3]:ops[-1][4]]
            if sorted(map(pool_blank, wa)) == sorted(map(pool_blank, wb)):
                ok, why = moved_is_safe(wa, wb)
                if not ok:
                    reasons.append(f'reordered lines {ops[0][1] + 1}-{ops[-1][2]}: {why}')
                kinds.add('ORDER')
                break
            reasons.append(f'hunk at orig line {i1 + 1} changes instructions (not a permutation or renaming)')
    if string_diff:
        reasons.append('string pool contents differ (the strings in the object are not the same): ' + ', '.join(x.decode('latin-1') for x in string_diff[:4]))
    # 7. data flow, with copies followed
    fo, fm = flow_sig(orig), flow_sig(ours)
    if fo != fm:
        miss = fo - fm
        reasons.append('data flow differs (a value comes from another instruction), e.g. ' + str(list(miss)[:2]))
    if reasons:
        return 'LOGIC', reasons
    copies = collections.Counter(map(opcode, orig))['mr'] != collections.Counter(map(opcode, ours))['mr']
    note = ['register copies differ in number only (data flow equal)'] if copies else []
    if kinds == {'REG'} or not kinds:
        return 'REG_ONLY', note
    if kinds <= {'POOL', 'REG'}:
        return 'POOL_ONLY', note
    if kinds <= {'ORDER'}:
        return 'ORDER_ONLY', note
    return 'COSMETIC_MIX', sorted(kinds) + note


SELFTEST = [
    ('IDENTICAL', ['fcmpu cr0, f1, f2', 'beq .L_a', 'li r3, 0x1', '.L_a:', 'blr'], ['fcmpu cr0, f2, f1', 'beq .L_b', 'li r3, 0x1', '.L_b:', 'blr']),
    ('IDENTICAL', ['fcmpu cr0, f1, f2', 'bne .L_a', 'li r3, 0x1', '.L_a:', 'blr'], ['fcmpu cr0, f2, f1', 'bne .L_b', 'li r3, 0x1', '.L_b:', 'blr']),
    ('LOGIC', ['fcmpu cr0, f1, f2', 'blt .L_a', 'li r3, 0x1', '.L_a:', 'blr'], ['fcmpu cr0, f2, f1', 'blt .L_b', 'li r3, 0x1', '.L_b:', 'blr']),
    ('LOGIC', ['fcmpu cr0, f1, f2', 'bgt .L_a', 'li r3, 0x1', '.L_a:', 'blr'], ['fcmpu cr0, f2, f1', 'bgt .L_b', 'li r3, 0x1', '.L_b:', 'blr']),
    ('LOGIC', ['fcmpu cr0, f1, f2', 'beq .L_a', 'bgt .L_a', 'li r3, 0x1', '.L_a:', 'blr'], ['fcmpu cr0, f2, f1', 'beq .L_b', 'bgt .L_b', 'li r3, 0x1', '.L_b:', 'blr']),
    ('REG_ONLY', ['mr r3, r31', 'li r4, 0x1', 'bl foo', 'blr'], ['mr r3, r30', 'li r4, 0x1', 'bl foo', 'blr']),
    ('LOGIC', ['cmpwi r3, 0x0', 'beq .L_a', 'li r3, 0x1', '.L_a:', 'blr'], ['cmpwi r3, 0x0', 'bne .L_b', 'li r3, 0x1', '.L_b:', 'blr']),
    ('LOGIC', ['li r3, 0x1', 'bl foo', 'blr'], ['li r3, 0x2', 'bl foo', 'blr']),
    ('ORDER_ONLY', ['li r3, 0x1', 'li r4, 0x2', 'bl foo', 'blr'], ['li r4, 0x2', 'li r3, 0x1', 'bl foo', 'blr']),
    ('ORDER_ONLY', ['li r3, 0x1', 'stw r3, 0x0(r4)', 'li r3, 0x2', 'stw r3, 0x4(r4)'], ['li r3, 0x2', 'stw r3, 0x4(r4)', 'li r3, 0x1', 'stw r3, 0x0(r4)']),
    ('LOGIC', ['mr r5, r3', 'li r3, 0x0', 'bl foo', 'blr'], ['li r3, 0x0', 'bl foo', 'blr']),
    ('REG_ONLY', ['mr r31, r3', 'li r4, 0x1', 'bl foo', 'mr r3, r31', 'blr'], ['li r4, 0x1', 'bl foo', 'blr']),
    ('REG_ONLY', ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'fmuls f1, f2, f3', 'stfs f1, 0x8(r3)', 'blr'], ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'fmuls f1, f3, f2', 'stfs f1, 0x8(r3)', 'blr']),
    ('REG_ONLY', ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'lfs f4, 0x8(r3)', 'fmadds f1, f2, f3, f4', 'stfs f1, 0xc(r3)', 'blr'], ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'lfs f4, 0x8(r3)', 'fmadds f1, f3, f2, f4', 'stfs f1, 0xc(r3)', 'blr']),
    ('REG_ONLY', ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'lfs f4, 0x8(r3)', 'fmsubs f1, f2, f3, f4', 'stfs f1, 0xc(r3)', 'blr'], ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'lfs f4, 0x8(r3)', 'fmsubs f1, f3, f2, f4', 'stfs f1, 0xc(r3)', 'blr']),
    ('LOGIC', ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'lfs f4, 0x8(r3)', 'fmadds f1, f2, f3, f4', 'stfs f1, 0xc(r3)', 'blr'], ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'lfs f4, 0x8(r3)', 'fmadds f1, f4, f3, f2', 'stfs f1, 0xc(r3)', 'blr']),
    ('LOGIC', ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'lfs f4, 0x8(r3)', 'fmadds f1, f2, f3, f4', 'stfs f1, 0xc(r3)', 'blr'], ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'lfs f4, 0x8(r3)', 'fmadds f1, f2, f4, f3', 'stfs f1, 0xc(r3)', 'blr']),
    ('LOGIC', ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'lfs f4, 0x8(r3)', 'fmsubs f1, f2, f3, f4', 'stfs f1, 0xc(r3)', 'blr'], ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'lfs f4, 0x8(r3)', 'fmsubs f1, f4, f3, f2', 'stfs f1, 0xc(r3)', 'blr']),
    ('LOGIC', ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'fsubs f1, f2, f3', 'stfs f1, 0x8(r3)', 'blr'], ['lfs f2, 0x0(r3)', 'lfs f3, 0x4(r3)', 'fsubs f1, f3, f2', 'stfs f1, 0x8(r3)', 'blr']),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--orig-asm')
    ap.add_argument('--ours-asm')
    ap.add_argument('--function')
    ap.add_argument('--orig-obj', help='original unit object (build/EU0/obj/<unit>.o): also compare the strings in its data sections')
    ap.add_argument('--ours-obj', help='our unit object (build/EU0/src/<unit>.o)')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest:
        bad = 0
        for want, o, m in SELFTEST:
            got, why = classify(o, m)
            print(('ok  ' if got == want else 'FAIL'), want, '->', got, why)
            bad += got != want
        sys.exit(1 if bad else 0)
    if not (a.orig_asm and a.ours_asm and a.function):
        ap.error('give --orig-asm, --ours-asm and --function (or --selftest)')
    o, m = functions(a.orig_asm), functions(a.ours_asm)
    if a.function not in o or a.function not in m:
        side = 'orig' if a.function not in o else 'ours'
        path = a.orig_asm if side == 'orig' else a.ours_asm
        have = sorted((o if side == 'orig' else m))
        near = [n for n in have if a.function.lower() in n.lower() or n.lower() in a.function.lower()][:5]
        hint = ''
        if side == 'ours':
            hint = ('. Usual cause: the file %TEMP%\\decomp-matcher\\<unit>.ours.s is shared by every session and was overwritten '
                    'by another session\'s fdiff run (another branch or another unit state). Run fdiff again and classify at once, or '
                    'use the per-checkout copy %TEMP%\\decomp-matcher\\<checkout folder>\\<unit>.ours.s that fdiff now also writes')
        sys.exit(f'{a.function} missing in {side}: {path} holds {len(have)} functions' + (f' (similar names: {", ".join(near)})' if near else '') + hint)
    sd = string_differences(o[a.function], a.orig_obj, m[a.function], a.ours_obj) if a.orig_obj and a.ours_obj else None
    verdict, why = classify(o[a.function], m[a.function], sd)
    print(f'{a.function}: {verdict}' + (' | ' + '; '.join(map(str, why)) if why else ''))


if __name__ == '__main__':
    main()
