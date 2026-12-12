"""Cleanup track: find the data ranges a fully exact file needs in splits.txt before it can be linked as Matching.

Why: a split that lists only .text leaves the file's constants, strings and variables in the unassigned gaps; linking the compiled C then adds a
second copy of them and the checksums fail. This reads the unit's original asm, finds the data labels only this unit uses, and compares the total
with what the compiled object really contains (size -A). It only prints; it edits nothing.

usage: python -I notes/tools/cleanup_data.py <file.c> [<file.c> ...]      (run after one build in spm-decomp-cleanup)
"""
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
dec = root / 'spm-decomp-cleanup'
SEC = ('.rodata', '.data', '.sdata', '.sdata2', '.bss', '.sbss')

syms = {}
sect_labels = {s: [] for s in SEC}
for line in (dec / 'config/EU0/symbols.txt').read_text(encoding='utf-8', errors='replace').splitlines():
    m = re.match(r'(\S+) = (\.\w+):0x([0-9A-Fa-f]+); // type:(\w+) size:0x([0-9A-Fa-f]+)', line)
    if m and m.group(2) in SEC:
        a = int(m.group(3), 16)
        syms[m.group(1)] = (m.group(2), a, int(m.group(5), 16))
        sect_labels[m.group(2)].append((a, int(m.group(5), 16), m.group(1)))
for s in SEC:
    sect_labels[s].sort()

# which units reference each label
asm = {p.stem: p.read_text(encoding='utf-8', errors='replace') for p in (dec / 'build/EU0/asm').glob('*.s')}
users = {}
for unit, text in asm.items():
    if unit.startswith('auto_'):
        continue  # these only define the labels
    for t in set(re.findall(r'\b([A-Za-z_]\w*)(?:@(?:ha|l|sda21))?\b', text)):
        if t in syms:
            users.setdefault(t, set()).add(unit)

for f in sys.argv[1:]:
    stem = f[:-2]
    text = asm.get(stem)
    if text is None:
        print(f, 'no asm found (build first)')
        continue
    size = subprocess.run([str(dec / 'build/binutils/powerpc-eabi-size.exe'), '-A', str(dec / f'build/EU0/src/{stem}.o')],
                          capture_output=True, text=True, errors='replace').stdout
    compiled = {m.group(1): int(m.group(2)) for m in re.finditer(r'^(\.\w+)\s+(\d+)', size, re.M)}
    print(f'== {f}')
    for s in SEC:
        mine = sorted((syms[t][1], syms[t][2], t) for t in users if users[t] == {stem} and syms[t][0] == s)
        want = compiled.get(s, 0)
        if not mine and not want:
            continue
        if mine:
            lo = mine[0][0]
            hi = max(a + sz for a, sz, _ in mine)
            inside = [x for x in sect_labels[s] if lo <= x[0] < hi]
            foreign = [x[2] for x in inside if users.get(x[2]) and users[x[2]] != {stem}]
            print(f'  {s}: labels only this unit uses {len(mine)}, range 0x{lo:08X}-0x{hi:08X} = {hi - lo} B, compiled object has {want} B, '
                  f'foreign labels inside {len(foreign)}')
        else:
            print(f'  {s}: no label only this unit uses, compiled object has {want} B')
