"""Where does a compiled relF unit's data sit in the original? Compares each data section of build/EU0/src/<unit>.o with the original
split object build/EU0/relF/obj/<unit>.o (relocated words masked). Prints section offsets only (no bytes).

usage: python -I notes/tools/relf_ranges.py <unit>      (run after a build; spm-decomp only)
"""
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
dec = root / 'spm-decomp'
B = root / 'spm-decomp-cleanup/build/binutils'
unit = sys.argv[1].removesuffix('.c')
block = re.search(rf'^{unit}\.c:\n((?:\t.*\n)+)', (dec / 'config/EU0/relF/splits.txt').read_text(encoding='utf-8'), re.M).group(1)
base = {m.group(1): int(m.group(2), 16) for m in re.finditer(r'(\.\w+)\s+start:0x([0-9A-F]+)', block)}


def run(tool, *a):
    return subprocess.run([str(B / f'powerpc-eabi-{tool}.exe'), *a], capture_output=True, text=True, errors='replace').stdout


def section(obj, sec):
    out = bytearray()
    for ln in run('objdump', '-s', '-j', sec, str(obj)).splitlines():
        m = re.match(r' ([0-9a-f]+) ((?:[0-9a-f]{1,8} ?){1,4})', ln)
        if m:
            o, d = int(m.group(1), 16), bytes.fromhex(''.join(m.group(2).split()))
            out.extend(bytes(max(0, o - len(out))))
            out[o:o + len(d)] = d
    return bytes(out)


def relocs(obj, sec):
    got, cur = set(), None
    for ln in run('readelf', '-r', '-W', str(obj)).splitlines():
        m = re.match(r"Relocation section '\.rela?(\.\w+)'", ln)
        if m:
            cur = m.group(1)
        elif cur == sec and re.match(r'^[0-9a-f]{8} ', ln):
            got.add(int(ln[:8], 16))
    return got


mine = dec / f'build/EU0/src/{unit}.o'
orig = dec / f'build/EU0/relF/obj/{unit}.o'
for sec in ('.rodata', '.data'):
    data, full = section(mine, sec), section(orig, sec)
    if not data:
        continue
    skip = {r + k for r in relocs(mine, sec) for k in range(4)}
    idx = [i for i in range(len(data)) if i not in skip]
    hits = [p for p in range(0, len(full) - len(data) + 1, 4) if all(full[p + i] == data[i] for i in idx)]
    print(f'{sec}: compiled {len(data):#x} B, original unit block {len(full):#x} B from {base.get(sec, 0):#x}; matches at ' +
          (', '.join(f'{base.get(sec, 0) + p:#x}' for p in hits[:6]) or 'none') + f' ({len(hits)} hits, {len(skip) // 4} relocated words)')
