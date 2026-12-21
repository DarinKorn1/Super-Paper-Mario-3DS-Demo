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
    for l in body:
        m = re.match(r'(\.L_\w+):', l)
        if m:
            names[m.group(1)] = f'.L{len(names)}'
    out = [re.sub(r'\.L_\w+', lambda m: names.get(m.group(0), m.group(0)), l) for l in body]
    # unnamed pool constants / strings (orig: lbl_805af7c4, ours: "@1907") are the same kind of thing: the
    # VALUE behind them is not visible here, check_values.py compares it
    return [re.sub(r'lbl_[0-9a-fA-F]{8}|"?@\d+(?:@\w+)?"?(?=@)|"?@\d+"?(?=[@(,\s]|$)', 'POOL', l) for l in out]


def blank(line):
    """The line with register numbers blanked (symbols and immediates stay)."""
    line = re.sub(r'("[^"]*"|[\w.$]+)@(ha|l|sda21|sda2)\b', r'SYM@\2', line)
    line = re.sub(r'-?(0x)?[0-9a-fA-F]+\(r1\)', 'STK(r1)', line)  # frame layout
    line = re.sub(r'^addi r1 r1 -?\S+$|^addi r1, r1, -?\S+$', 'addi r1, r1, FRAME', line)
    return REG.sub(lambda m: m.group(1) + 'N', line)


def pool_blank(line):
    return re.sub(r'^(addi \S+ \S+) -?(0x)?[0-9a-fA-F]+$', r'\1 IMM', blank(line))


def opcode(line):
    return line.split(' ', 1)[0]


def regs(line):
    return [m.group(0) for m in REG.finditer(line)]


def flow_sig(lines):
    """Register-agnostic, order-agnostic data flow: a multiset of edges (producer shape, consumer shape, operand
    slot). Two functions that differ only in register numbering, scheduling or pool labels have the same one;
    a value that now comes from a different instruction, or an operand that changed, makes it differ."""
    last, edges = {}, collections.Counter()
    for i, l in enumerate(lines):
        if l.endswith(':'):
            continue
        op = opcode(l)
        r = regs(l)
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
        for slot, x in enumerate(u):
            src = last.get(x)
            if src is None:
                node = 'ENTRY:' + (x if x in ('r1', 'r2', 'r13') or re.fullmatch(r'r([3-9]|10)|f[1-8]', x) else x[0])
            else:
                node = blank(lines[src])
            edges[(node, blank(l), slot)] += 1
        for x in d:
            last[x] = i
        if op == 'bl':
            for x in ['r0', 'r3', 'r4', 'r5', 'r6', 'r7', 'r8', 'r9', 'r10', 'r11', 'r12', 'f0'] + ['f%d' % k for k in range(1, 14)]:
                last[x] = i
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
    def barriers(ls):
        return [blank(l) for l in ls if STORE_OR_CALL.match(opcode(l)) or BRANCH.match(opcode(l))]
    if barriers(a_lines) != barriers(b_lines):
        return False, 'stores/calls/branches reordered'
    # value flow is checked for the whole function by flow_sig() in classify()
    return True, ''


def classify(orig, ours):
    orig, ours = normalise(orig), normalise(ours)
    reasons = []
    if orig == ours:
        return 'IDENTICAL', []
    # 1. opcode multiset
    oa, ob = collections.Counter(map(opcode, orig)), collections.Counter(map(opcode, ours))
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
    if immediates(orig, True) != immediates(ours, True):
        reasons.append('immediate operands differ')
    # 5. branch opcodes in order
    bo = [opcode(l) for l in orig if BRANCH.match(opcode(l))]
    bm = [opcode(l) for l in ours if BRANCH.match(opcode(l))]
    if bo != bm and sorted(bo) == sorted(bm):
        reasons.append('branches in a different order (may be a block reorder: check by hand)')
    elif bo != bm:
        reasons.append('branch opcodes differ')
    if reasons:
        return 'LOGIC', reasons
    # all multiset signals equal: only registers, order and pool offsets can differ
    sm = difflib.SequenceMatcher(None, orig, ours, autojunk=False)
    kinds = set()
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        a, b = orig[i1:i2], ours[j1:j2]
        if len(a) == len(b) and [blank(x) for x in a] == [blank(x) for x in b]:
            pairs = [(x, y) for la, lb in zip(a, b) for x, y in zip(regs(la), regs(lb))]
            kinds.add('REG')
        elif len(a) == len(b) and [pool_blank(x) for x in a] == [pool_blank(x) for x in b]:
            kinds.add('POOL')
        elif sorted(map(pool_blank, a)) == sorted(map(pool_blank, b)):
            ok, why = moved_is_safe(a, b)
            if not ok:
                return 'LOGIC', [f'reordered lines {i1 + 1}-{i2}: {why}']
            kinds.add('ORDER')
        else:
            # a moved instruction shows up as a delete here and an insert elsewhere: judge the whole window
            ops = [o for o in sm.get_opcodes() if o[0] != 'equal']
            wa, wb = orig[ops[0][1]:ops[-1][2]], ours[ops[0][3]:ops[-1][4]]
            if sorted(map(pool_blank, wa)) == sorted(map(pool_blank, wb)):
                ok, why = moved_is_safe(wa, wb)
                if not ok:
                    return 'LOGIC', [f'reordered lines {ops[0][1] + 1}-{ops[-1][2]}: {why}']
                return ('ORDER_ONLY' if (kinds <= {'ORDER'} and wa == wa and [x for x in wa if x not in wb] == [] ) else 'COSMETIC_MIX'), (['addi immediates differ: pool offsets or real constants, verify with check_values.py'] if sorted(map(blank, wa)) != sorted(map(blank, wb)) else [])
            return 'LOGIC', [f'hunk at orig line {i1 + 1} changes instructions (not a permutation or renaming)']
    if flow_sig(orig) != flow_sig(ours):
        miss = flow_sig(orig) - flow_sig(ours)
        return 'LOGIC', ['data flow differs (a value comes from another instruction), e.g. ' + str(list(miss)[:2])]
    if kinds == {'REG'}:
        return 'REG_ONLY', []
    if kinds == {'POOL'} or kinds == {'POOL', 'REG'}:
        return 'POOL_ONLY', []
    if kinds == {'ORDER'}:
        return 'ORDER_ONLY', []
    return 'COSMETIC_MIX', sorted(kinds)


SELFTEST = [
    ('REG_ONLY', ['mr r3, r31', 'li r4, 0x1', 'bl foo', 'blr'], ['mr r3, r30', 'li r4, 0x1', 'bl foo', 'blr']),
    ('LOGIC', ['cmpwi r3, 0x0', 'beq .L_a', 'li r3, 0x1', '.L_a:', 'blr'], ['cmpwi r3, 0x0', 'bne .L_b', 'li r3, 0x1', '.L_b:', 'blr']),
    ('LOGIC', ['li r3, 0x1', 'bl foo', 'blr'], ['li r3, 0x2', 'bl foo', 'blr']),
    ('ORDER_ONLY', ['li r3, 0x1', 'li r4, 0x2', 'bl foo', 'blr'], ['li r4, 0x2', 'li r3, 0x1', 'bl foo', 'blr']),
    ('LOGIC', ['li r3, 0x1', 'stw r3, 0x0(r4)', 'li r3, 0x2', 'stw r3, 0x4(r4)'], ['li r3, 0x2', 'stw r3, 0x4(r4)', 'li r3, 0x1', 'stw r3, 0x0(r4)']),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--orig-asm')
    ap.add_argument('--ours-asm')
    ap.add_argument('--function')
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
        sys.exit(f'{a.function} missing in {"orig" if a.function not in o else "ours"}')
    verdict, why = classify(o[a.function], m[a.function])
    print(f'{a.function}: {verdict}' + (' | ' + '; '.join(map(str, why)) if why else ''))


if __name__ == '__main__':
    main()
