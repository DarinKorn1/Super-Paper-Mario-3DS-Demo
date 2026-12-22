"""Check the layout of relF `_prolog` (relf_03) against the dtk assembly of the user's own build.

usage: python -I notes/tools/check_prolog_table.py [--root spm-decomp-nw4r]
Reads build/EU0/relF/asm/relf_03.s (not committed; made from the user's disc). Prints counts only, never names.
The same four checks are what session D's extractor should run on the real relF.rel: 468 blocks, 442 distinct
targets, every name offset 7-aligned and inside the 3,280-byte pool, every name NUL-terminated inside its slot.
Layout: see notes/relf-data-split.md ("relf_03 _prolog is a table").
"""
import argparse, re, struct, sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--root', default='spm-decomp-nw4r')
a = ap.parse_args()
asm = Path(__file__).resolve().parents[2] / a.root / 'build/EU0/relF/asm/relf_03.s'
if not asm.exists():
    sys.exit(f'{asm} not found')

body, on, pool, inpool = [], False, bytearray(), False
for line in asm.open(encoding='utf-8', errors='replace'):
    s = line.strip()
    if s == '.fn _prolog, global':
        on = True
        continue
    if s == '.endfn _prolog':
        on = False
        continue
    if on and s:
        s = re.sub(r'^/\*.*?\*/\s*', '', s)
        body.append(re.sub(r'\s+', ' ', s))
    if s.startswith('.obj lbl_80cf0600'):
        inpool = True
        continue
    if s.startswith('.endobj lbl_80cf0600'):
        inpool = False
    if inpool:
        m = re.match(r'\.4byte (0x[0-9A-Fa-f]+)', s)
        if m:
            pool += struct.pack('>I', int(m.group(1), 16))
        elif s.startswith('.byte'):
            pool += bytes([int(s.split()[1], 16)])

POOL_LEN = len(pool)
# blocks start at every `lis r3, <pool>@ha`
starts = [i for i, l in enumerate(body) if l.startswith('lis r3, lbl_80cf0600@ha')]
problems = []
targets, count, firsts = [], 0, 0
for n, st in enumerate(starts):
    blk = body[st:st + 10]
    has_off = blk[2].startswith('addi r3, r3, 0x')
    if not has_off:
        firsts += 1
        off, k = 0, 2
    else:
        off, k = int(blk[2].split(',')[-1], 16), 3
    want = ['bl mapDataPtr', 'cmpwi r3, 0x0']
    if blk[k:k + 2] != want or not blk[k + 2].startswith('beq '):
        problems.append(f'block {n}: call/compare/branch shape')
    lis, addi, stw = blk[k + 3], blk[k + 4], blk[k + 5]
    m1, m2 = re.match(r'lis r4, (\S+)@ha$', lis), re.match(r'addi r4, r4, (\S+)@l$', addi)
    if not (m1 and m2 and m1.group(1) == m2.group(1)) or stw != 'stw r4, 0x18(r3)':
        problems.append(f'block {n}: target/store shape')
    else:
        targets.append(m1.group(1))
    if off % 7 or off + 7 > POOL_LEN or pool[off + 6] != 0 or 0 in pool[off:off + 6]:
        problems.append(f'block {n}: name slot at {off:#x} is not a 7-byte NUL-terminated name inside the pool')
    count += 1
print(f'blocks {count} (expected 468), first blocks without the offset addi {firsts} (expected 1)')
print(f'distinct targets {len(set(targets))} (expected 446)')
print(f'name pool {POOL_LEN} bytes (expected 3280 = 468*7 + 4 padding)')
print('problems:', len(problems))
for p in problems[:10]:
    print(' ', p)
ok = count == 468 and firsts == 1 and len(set(targets)) == 446 and not problems
print('OK' if ok else 'MISMATCH')
sys.exit(0 if ok else 1)
