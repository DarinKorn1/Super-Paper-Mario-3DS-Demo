import re, sys
src, label, out = sys.argv[1], sys.argv[2], sys.argv[3]
data = bytearray(); on = False
for l in open(src, encoding='utf-8', errors='replace').read().splitlines():
    if l.startswith('.obj ' + label + ','): on = True; continue
    if l.startswith('.endobj ' + label): break
    if not on: continue
    m = re.match(r'\s*\.4byte 0x([0-9A-Fa-f]{8})', l)
    if m: data += bytes.fromhex(m.group(1))
    m = re.match(r'\s*\.byte 0x([0-9A-Fa-f]{2})', l)
    if m: data.append(int(m.group(1), 16))
open(out, 'wb').write(bytes(data))
