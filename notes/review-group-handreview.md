# Review group: hand review of near-miss versions (2026-12-22)

Method: each branch's own change (`git diff master...origin/wip/<b>`) applied to master's file, one `fdiff.py` compile,
then compared by hand: calls, constants and float values, branch conditions, memory accesses (offset/size/kind), pool
string contents, jump tables. A scratch value-check (base register + offset resolved to the actual bytes, original read
from main.dol) and a jump-table check backed this up. No matcher builds counted; tree restored after each.

| Function | Branch | Verdict | Reason |
|---|---|---|---|
| JUTFont_CodeToGlyph | wip/JUTFont_CodeToGlyph-2 (93.70%) | USABLE (preferred) | Only register numbering plus one stack byte re-read instead of kept in a register (same value); applies cleanly to current master |
| JUTFont_CodeToGlyph | wip/JUTFont_CodeToGlyph (96.01%) | USABLE | Equivalent rewrites: `n != 0` vs unsigned `n <= 0`, inverted if/else with swapped 0x40/0x41, an extra u16 mask on a value already in range (guarded start<=code<=end); file is from an old base and conflicts with master |
| FontDrawMessageMtx | wip/FontDrawMessageMtx-2 (99.26%) | USABLE | All 100 value refs equal ("icon", "%d%f%d%d%d", "%s%f%d%d%d", 0.0f/0.5f, colour table); string offsets differ only because col/%x//col are not in our pool yet; stack slots permuted consistently; fontColor+N via base register |
| FontGetMessageWidthLine | wip/FontGetMessageWidthLine-2 (96.66%) | USABLE | Same strings and constants; u16 mask done at load instead of at compare; one sum re-associated (integer add, same result) |
| cam3dMain | wip/cam3dMain-2 (99.65%) | USABLE | All 178 value refs equal (rodata/string offsets differ by a constant layout shift only); two independent loop increments swapped; counter reused in place of a copy (same value) |
| camMain | wip/camMain-2 | USABLE | Register numbering only, plus operands of one float multiply swapped (a*b = b*a exactly) |
| fadeEntry | wip/fadeEntry-2 | USABLE | All 74 value refs equal (all strings); 5 switch tables map to the same cases; `wp+8` folded into later offsets (same addresses 0x98/0x128/0x19c) |
| textureGroupEntry | wip/textureGroupEntry-2 | USABLE | Register numbering only (r27/r29 after the loop, consistent) |
| animPoseEntry | wip/animPoseEntry (94.66%) | USABLE | Same values and fields; the two GXColor inits (+0xfc, +0x100) copy through the compiler-made `GXColor::operator=` call instead of inline byte stores (same bytes); one assert branch inverted; register numbering |
| gxsubDrawQuadGradient | wip/gxsubDrawQuadGradient-2 | USABLE | Same sequence of values written to the GX FIFO (0xCC008000); only load scheduling and register numbering differ |

Notes for the port: cam3dMain uses `extern f32 lbl_805afc00` (0.5f in the original) and animPoseEntry needs the
implicit GXColor copy; both are plain C semantics on the 3DS.

## Text functions (2026-12-22)

Same method. For _JUTFont_DrawPos a scratch symbolic execution of both instruction streams (stack slots and registers
resolved to the values they hold, pool symbols paired by value) compared every call argument and every store.

| Function | Branch | Verdict | Reason |
|---|---|---|---|
| FontDrawStart | wip/FontDrawStart-3 (95.89%) | USABLE | 21 of 23 differing lines are register numbering or names (fontScale = lbl_805173a0, fontColor/fontAlpha/fontEdge = the sbss labels); the other 2 are the `a*alpha/255` sequence (mulhw/add/srawi/srwi/add) scheduled differently with the same operations; same tables lbl_8042a368/lbl_8042a3b8, same stores, same call |
| _JUTFont_DrawPos | wip/_JUTFont_DrawPos-3 (75.97%) | USABLE | Agent's claim only roughly right: mnemonic counts equal except one `mr`, but the code is also re-scheduled, stack frame 0x120 vs 0x130, one fewer saved GPR (r16 vs r15). Verified: inlined width-search loop identical under a consistent renaming (r7/r8, r9/r10); after it all 51 ordered side effects equal (GXBegin(0x80,0,4), 2 irand(0x40), 4 HSV2RGB args, 44 FIFO stores to 0xCC008000), the 23 loads are the same set (font block fields, glyph widths, gp frame counter, constants 1.0f/2.0f, both int-to-float doubles, hsv bytes AA FF FF); loads only reordered, no aliasing stores. The missing `mr` is a copy the original keeps of one quotient; same values result |

Port note: _JUTFont_DrawPos needs master's `GXColor HSV2RGB(GXColor)` prototype; the branch header conflicts only on that line.
