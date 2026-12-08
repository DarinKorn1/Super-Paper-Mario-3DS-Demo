"""Pad a hybrid unit's data sections to a multiple of 32 bytes, so all later game data keeps its 32-byte alignment.

usage: python -I notes/tools/pad_object.py <object.o>
The hybrid's C object adds data in front of the game's own. If the added size is not a multiple of 32, display lists and
other graphics data move off their 32-byte boundaries (Dolphin: "GFX FIFO: Unknown Opcode"). Rewrites the object in
place; running it twice changes nothing.
"""
import os
import struct
import sys
from pathlib import Path

DATA = {'.rodata', '.data', '.bss', '.sdata', '.sbss', '.sdata2', '.sbss2'}
p = Path(sys.argv[1])
b = bytearray(p.read_bytes())
shoff, = struct.unpack_from('>I', b, 0x20)
shnum, shstrndx = struct.unpack_from('>HH', b, 0x30)
names = struct.unpack_from('>I', b, shoff + shstrndx * 40 + 16)[0]
done = []
for i in range(shnum):
    at = shoff + i * 40
    name_off, kind, _, _, off, size = struct.unpack_from('>IIIIII', b, at)
    name = bytes(b[names + name_off:b.index(0, names + name_off)]).decode('latin-1')
    if name not in DATA or size % 32 == 0:
        continue
    new = size + 32 - size % 32
    if kind != 8:  # not NOBITS: move the contents to the end of the file, with zeros after them
        b += bytes(-len(b) % 8)
        moved = len(b)
        b += b[off:off + size] + bytes(new - size)
        struct.pack_into('>I', b, at + 16, moved)
    struct.pack_into('>I', b, at + 20, new)
    # the linker lays data out symbol by symbol, so the last symbol of the section must cover the padding
    last = None
    for j in range(shnum):
        _, k2, _, _, soff, ssize = struct.unpack_from('>IIIIII', b, shoff + j * 40)
        if k2 == 2:
            for e in range(soff, soff + ssize, 16):
                value, sz, info, _, sec = struct.unpack_from('>IIBBH', b, e + 4)
                if sec == i and sz and info & 15 == 1 and (last is None or value > last[1]):
                    last = (e, value)
    if last:
        struct.pack_into('>I', b, last[0] + 8, new - last[1])
    done.append(f'{name} {size:#x}->{new:#x}')
if done:
    before = p.stat()
    p.write_bytes(bytes(b))
    os.utime(p, ns=(before.st_atime_ns, before.st_mtime_ns))  # or ninja would recompile it
print(f'{p.name}: ' + (', '.join(done) or 'already padded'))
