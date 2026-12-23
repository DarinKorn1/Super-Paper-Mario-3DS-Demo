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

## Session D branches (2026-12-22)

Same method, plus `classify_diff.py` (orig `build/EU0/asm/<unit>.s`, ours = fdiff's `%TEMP%/decomp-matcher/<unit>.ours.s`).

| Function | Branch | Verdict | classify_diff | Reason |
|---|---|---|---|---|
| getTag | wip/getTag-2 (74a5848, 99.55%) | USABLE | LOGIC (false alarm) | Same loop, compares (0x20/0x9/0xa/0xd, 127, '>'), loads/stores; `tagBuf[128]` = original bss lbl_805254c0 (0x80). Only diff: `stb` stores the `extsb` result instead of the raw `lbz` byte; a byte store keeps the low 8 bits, same byte. The classifier flags that as "data flow differs". Original is `local`: may be made `static` |
| parseGet1Next | wip/parseGet1Next-3 (0e926bf, 99.71%) | USABLE, but only with the parseTagGet1 fix below | REG_ONLY | Register numbering only (j/out swapped r23/r24, `stbx` operands commuted); all 19 value refs equal (`work`+0x54, "j<64", "j<256", "%d", "%f", "0", both SJIS assert messages, sscanf/__assert2, 3 recursive calls) |
| animGroupBaseAsync | wip/animGroupBaseAsync-2 (795f2f9, 99.68%) | USABLE | ORDER_ONLY | Same call sequence and args; the two 0x40 stack buffers swapped (0x8/0x48) consistently, strcmp(entry, search) order kept; two independent loop increments swapped; all 17 value refs equal ("%s/%s", "a", "animdrv.c", line 0x1488, fallback name +0x239); same -1/0 return chain |

parse.h check for parseGet1Next (branch: returns s32, parseTagGet1 does `!= 0`):
- Callers in the original: only parse.s. The 3 recursive calls use r3 in `mullw` (product of results), and
  parseTagGet1 returns r3 untouched. No other unit calls parseGet1Next. So the original returns a plain int: s32 is right
  (bool would add a normalisation).
- But parseTagGet1 then also returns that raw int. The branch's `bool r = parseGet1Next(...) != 0` adds
  `neg/or/srwi`: **parseTagGet1 drops from 100% to 88.46%.** Full build (fdiff --score): checksums OK (nothing relinked);
  check_matches baseline vs branch: parse.c 7 checked, 2 -> 3 not exact (parseTagGet1 new; getTag/parseGet1Next stubs
  at 0% before); evt_sub.c 68: 11 -> 11; treasuremap.c 4: 2 -> 2; dan.c 25: 9 -> 9 (same names).
- Fix tested by one compile: `s32 parseTagGet1` (header and parse.c, `s32 r`, no `!= 0`, `r = 0`) gives parseTagGet1
  name-only diff again (same as master) and leaves parseGet1Next unchanged. All 42 parseTagGet1 call sites (evt_sub,
  treasuremap, relF dan/relf_02/auto_00) overwrite r3 right after the call, so the return type change affects no caller.
  Not committed; the full build with this fix was not re-run.

## File select and mapdrv (2026-12-22)

Same method, plus a new scratch checker `tv.py` (translation validation): walks both control-flow graphs in parallel
block by block, executes each block symbolically (registers, stack slots, constant memory resolved to bytes, 64-bit
returns), and requires every call argument, non-stack store, branch condition, switch table and return to be equal under
a register/stack-slot renaming re-derived at every edge (a value may sit in a register on one side and a stack slot on
the other). Known noise: unused argument registers at calls (it does not know arities). Mutation tests (one changed
immediate, one changed compare constant, one fmuls->fsubs) were all caught. Branches 1, 2, 7 apply from their own diff
(2 spliced onto current master); 3, 5, 6 conflict with master's mapdrv.h, header hunks merged by hand.

| Function | Branch | Verdict | classify_diff | Reason |
|---|---|---|---|---|
| func_8017e880 | wip/func_8017e880 (28f3c43, 99.65%) | USABLE | LOGIC (false alarm) | tv: 61 block pairs, 0 real flags; all 283 value refs equal (3 float loads reordered); FP rotation consistent (the rotated regs hold the same constants); the 4 operand-swapped lines are fmuls/fnmsubs multiplicands (commutative) and two `fcmpu`+`bne` (equality, symmetric); swapped int-to-float temp slots used consistently |
| func_8017e320 | wip/func_8017e320 (0498a08, 99.78%) | USABLE | REG_ONLY | Labels plus fmuls operand order; 36 value refs equal; tv 0 flags. Needs its prototype before the definition on current master |
| mapSetMaterialTev | wip/mapSetMaterialTev-2 (de31459, 98.33%) | USABLE | LOGIC (false alarm) | tv: 59 block pairs, 0 flags (13-case switch table paired); texMtxTable at another rodata offset but same 10 entries; one `lbz` of a constant byte vs `li` of the same value; stage/coord counter increments scheduled after the calls; the 4 shadowdrv colour getters: r3 used as packed RGBA identically at all call sites |
| mapLoad | wip/mapLoad-3 (9a452e8, 99.67%) | USABLE | LOGIC (false alarm) | tv: 554 block pairs, 0 flags; value diffs are only `wp` = lbl_805adff0 and lbl_805adff4+N = lbl_805adff5.. |
| mapSetMaterial | wip/mapSetMaterial-2 (f1e95c0, 99.99%) | USABLE | LOGIC (false alarm) | 80 value refs equal; tv 1 flag = dead r5/r6 at a loop head (TPLGet takes 2 args) |
| _mapDispMapObj | wip/_mapDispMapObj-2 (7740e3c, 99.88%) | USABLE | POOL_ONLY | tv 0 flags: mapTestXLU args, cull table {1,2,3,0} (first 16 bytes equal), assert string equal up to its NUL, assert line equal; r27/r31 swap consistent |
| marioReInit | wip/marioReInit-2 (4a731c9, 95.43%) | KEEP IN QUEUE (one-line fix known) | LOGIC | Real value bug: the effect loop's flag-0x2000000 scale pair is the one from the similar loop in marioInit (mario.c ~line 876 on the branch), but the original loads the pair that mario.c:1157-1158 returns. With that pair (tested by one compile, not committed) values are all equal and tv has only noise (dead FP regs at loop heads, void call). Memory-vs-register: orig regs r14/r28 = ours stack slots consistently, same values written to the same fields; effect-loop order equal |

Header checks (one full build per group, `snap.py` comparison of every function in report.json against clean master,
3109 exact): mapdrv group (branches 3-6 together): checksums OK, 0 exact functions dropped, only the 4 functions changed;
`check_matches --unit mapdrv.c` 109 checked, 44 not exact (same set as before, the 4 former stubs now 98-99.99%).
marioReInit-2: checksums OK, 0 dropped. Findings: (1) mapSetMaterialTev-2 reads `wp->unknown_0x6a4`, which
_mapDispMapObj-2 renames to `MapObj * curObj`: the two do not compile together; with `(TevCbHolder *) wp->curObj` /
`(void *) wp->curObj` the code is unchanged. (2) `bool mapLoad` is right: original callers (seq_gameover x3,
seq_mapchange) test r3. (3) Port note: Tev calls the shadowdrv colour getters through a `GXColor (*)()` cast of a
`u32` prototype; give them a real GXColor prototype for the 3DS. (4) gx.h GXGetCullMode/GXSetCoPlanar have no other
users. (5) func_8017e880 carries TEMPORARY data placeholders in seq_load_sub.c (data layout only).
