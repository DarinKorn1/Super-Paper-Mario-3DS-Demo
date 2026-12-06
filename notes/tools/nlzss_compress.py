"""Compress a file with Nintendo LZ10 ("NLZSS", header byte 0x10), the format of the disc's files/rel/relF.bin.

usage: python -I notes/tools/nlzss_compress.py <input> <output>

dtk can only decompress this format, so a rebuilt relF.rel needs this to go back on an extracted test disc.
Optimal parsing (window 4096, lengths 3-18): finds the longest earlier match at every position, then picks the cheapest
mix of literals and copies working backwards, so the result is at least as small as a greedy compressor's (the game's
own relF.bin is 927,026 bytes; a larger file uses more of the game's memory). No padding is added.
Check a result with `dtk nlzss decompress` (round trip). The output is game data: keep it out of git, never upload it.
"""
import sys
from pathlib import Path

CHAIN = 48  # earlier positions tried per position


def longest_matches(data):
    n = len(data)
    blen = bytearray(n)  # longest match length at i (0 = none)
    bdisp = [0] * n
    heads = {}
    for i in range(n - 2):
        key = data[i:i + 3]
        cands = heads.get(key)
        if cands:
            maxlen = min(18, n - i)
            best, bd = 0, 0
            for p in reversed(cands[-CHAIN:]):
                d = i - p
                if d > 4096:
                    break
                ln = 3
                while ln < maxlen and data[p + ln] == data[i + ln]:
                    ln += 1
                if ln > best:
                    best, bd = ln, d
                    if ln == maxlen:
                        break
            blen[i], bdisp[i] = best, bd
            cands.append(i)
            if len(cands) > 4 * CHAIN:
                del cands[:2 * CHAIN]
        else:
            heads[key] = [i]
    return blen, bdisp


def compress(data):
    n = len(data)
    if n >= 1 << 24:
        sys.exit('input too large for LZ10 (16 MiB max)')
    blen, bdisp = longest_matches(data)
    # cost in bits from i to the end: literal = 1 flag + 8, copy = 1 flag + 16 (any length 3..longest at that distance)
    cost = [0] * (n + 1)
    choice = bytearray(n + 1)  # 0 = literal, else copy length
    for i in range(n - 1, -1, -1):
        best, ch = cost[i + 1] + 9, 0
        for ln in range(3, blen[i] + 1):
            c = cost[i + ln] + 17
            if c < best:
                best, ch = c, ln
        cost[i], choice[i] = best, ch
    out = bytearray([0x10, n & 255, (n >> 8) & 255, (n >> 16) & 255])
    i = 0
    while i < n:
        flag_at = len(out)
        out.append(0)
        flags = 0
        for bit in range(8):
            if i >= n:
                break
            ln = choice[i]
            if ln:
                flags |= 0x80 >> bit
                d = bdisp[i] - 1
                out.append(((ln - 3) << 4) | (d >> 8))
                out.append(d & 255)
                i += ln
            else:
                out.append(data[i])
                i += 1
        out[flag_at] = flags
    return bytes(out)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src = Path(sys.argv[1]).read_bytes()
    res = compress(src)
    Path(sys.argv[2]).write_bytes(res)
    print(f'{sys.argv[1]}: {len(src)} -> {len(res)} bytes')
