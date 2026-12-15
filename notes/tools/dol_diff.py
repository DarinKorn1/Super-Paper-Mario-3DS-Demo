import struct, sys
a = open(sys.argv[1], 'rb').read(); b = open(sys.argv[2], 'rb').read()
def secs(d):
    off = struct.unpack('>18I', d[0:72]); adr = struct.unpack('>18I', d[72:144]); sz = struct.unpack('>18I', d[144:216])
    return [(adr[i], off[i], sz[i]) for i in range(18) if sz[i]]
sa, sb = secs(a), secs(b)
print('sections', len(sa), len(sb))
n = 0
for (aa, ao, asz), (ba, bo, bsz) in zip(sa, sb):
    if aa != ba or asz != bsz:
        print('section differs: %08X %X vs %08X %X' % (aa, asz, ba, bsz)); continue
    x, y = a[ao:ao+asz], b[bo:bo+bsz]
    if x == y: continue
    i = 0
    while i < asz and n < 12:
        if x[i] != y[i]:
            j = i
            while j < asz and x[j] != y[j]: j += 1
            print('diff at %08X..%08X (%d bytes)' % (aa + i, aa + j, j - i)); n += 1; i = j
        else: i += 1
