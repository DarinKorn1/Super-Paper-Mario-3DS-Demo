"""Cleanup track: list how the data of the compiled C differs from the original for fully exact files that still do not link.
Prints markdown; edits nothing. Run after a build in spm-decomp-cleanup.

usage: python -I notes/tools/cleanup_diffdata.py file.c [file.c ...]
For each section it shows: bytes in the compiled object, bytes the original units use only (label range), the original labels in that range
(offset:size:type) and the first 64 compiled bytes, so a person can see whether the C defines strings, tables or variables differently.
"""
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
dec = root / 'spm-decomp-cleanup'
SEC = ('.rodata', '.data', '.sdata', '.sdata2', '.bss', '.sbss')
syms = {}
for line in (dec / 'config/EU0/symbols.txt').read_text(encoding='utf-8', errors='replace').splitlines():
    m = re.match(r'(\S+) = (\.\w+):0x([0-9A-Fa-f]+); // type:(\w+) size:0x([0-9A-Fa-f]+)(.*)', line)
    if m and m.group(2) in SEC:
        syms[m.group(1)] = (m.group(2), int(m.group(3), 16), int(m.group(5), 16), m.group(4), m.group(6).strip())
asm = {p.stem: p.read_text(encoding='utf-8', errors='replace') for p in (dec / 'build/EU0/asm').glob('*.s') if not p.stem.startswith('auto_')}
users = {}
for unit, text in asm.items():
    for t in set(re.findall(r'\b([A-Za-z_]\w*)(?:@(?:ha|l|sda21))?\b', text)):
        if t in syms:
            users.setdefault(t, set()).add(unit)
nm_dir = dec / 'build/binutils'
for f in sys.argv[1:]:
    stem = f[:-2]
    obj = dec / f'build/EU0/src/{stem}.o'
    print(f'### {f}\n')
    size = subprocess.run([str(nm_dir / 'powerpc-eabi-size.exe'), '-A', str(obj)], capture_output=True, text=True).stdout
    comp = {m.group(1): int(m.group(2)) for m in re.finditer(r'^(\.\w+)\s+(\d+)', size, re.M)}
    for s in SEC:
        mine = sorted((syms[t][1], syms[t][2], syms[t][3], syms[t][4], t) for t in users if users[t] == {stem} and syms[t][0] == s)
        c = comp.get(s, 0)
        if not mine and not c:
            continue
        lo = mine[0][0] if mine else 0
        hi = max(a + sz for a, sz, *_ in mine) if mine else 0
        verdict = 'same size' if hi - lo == c else ('C defines no such data (original stays as asm: fine)' if c == 0 else 'DIFFERENT')
        print(f'- `{s}`: compiled {c} B; original labels used only by this file {hi - lo} B ({len(mine)} labels): {verdict}')
        if mine and verdict != 'C defines no such data (original stays as asm: fine)':
            print('  - original: ' + ', '.join(f'+0x{a - lo:X}:{sz:#x}:{ty}{(" " + ex) if ex else ""}' for a, sz, ty, ex, _ in mine[:14]))
        if c and verdict == 'DIFFERENT':
            d = subprocess.run([str(nm_dir / 'powerpc-eabi-objdump.exe'), '-s', '-j', s, str(obj)], capture_output=True, text=True).stdout
            rows = [ln[1:5] + ' ' + ln[6:41].replace(' ', '') for ln in d.splitlines() if re.match(r' [0-9a-f]{4} ', ln)][:4]
            print('  - compiled first bytes: ' + ' | '.join(rows))
    print()
