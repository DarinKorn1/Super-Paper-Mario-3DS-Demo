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

## seq_mapChangeMain and marioReInit-3 (2026-12-22)

Same method (tv.py, vals.py, jt.py, one full build per branch, `snap.py` against a fresh clean-master build: 10216
functions, 3109 exact). tv.py now also reads original jump tables that sit in a separate data file (`.4byte fn+0xOFF`).

| Function | Branch | Verdict | classify_diff | Reason |
|---|---|---|---|---|
| seq_mapChangeMain | wip/seq_mapChangeMain (76347aa, 99.11%) | USABLE | LOGIC (false alarm) | tv with `wp=lbl_805ae0a8`: 113 block pairs, 0 real flags (17-entry switch paired; noise = dead jump-target r4 at case entries, dead r3-r5 at the no-argument getSpmarioDVDRoot call, dead f1 before func_80052734). vals: 188 events each, only diffs `wp` naming, table label, and the unrelocated first word of the `dirs[8]` initializer (original table lbl_803361c0 = "jp","us","uk","ge","fr","sp","it","du", ours same order). Strings mg1-4, title, %s/%s.bin, %s_%02d, setup path, assert, aa4_01, mac, ls4_12, pause.tpl, p_dot_*, p_jyabara, p_slit, OFF_rot equal |
| marioReInit | wip/marioReInit-3 (0aed2cf, 95.43%) | USABLE | LOGIC (false alarm) | Scale fix is exactly the tested pair (0.8f / 2.0f). tv with `marioWork=lbl_80510458`: 48 block pairs, 3 flags, all noise (dead r3/r4 at the no-argument marioUpdateCharProperties call; dead FP constants at two loop heads). vals: 255 events each, all 32 diffs are marioWork naming plus one lbl_805119c8 reference one position earlier; float constants 0.0/0.1/0.8/1.0/2.0 equal |

The two hunks in seq_mapChangeMain:
- Cases 14/15 `stage++`: the original has two identical blocks (`addi r0, r5, 1; stw r0, 4(r3)`, r5 = p->stage and
  r3 = p from the switch head); ours folds them into one block that both table entries 14 and 15 point to (jt.py's
  "MISMATCH at [15]"). Same field (+4), same value, same registers: no behaviour difference.
- The extra `lfs` is not lbl_805b306c (both versions load that constant exactly twice: marioOnMapChange, and f7 for
  func_80052734). It is case 16's `cam->unknown_0x10c = mp->position.y`: the original keeps y in f1 from the
  `unknown_0x100.y` store, ours reloads `mp->position.y` (+0x60). Between the two loads only camera fields
  (+0x104/+0x108) are written; the camera entry and MarioWork never overlap, so the value is the same.

Header/caller checks:
- seq_mapChangeMain branch: `bool mapLoad` (no C caller on master; original callers test r3, see above),
  `bool func_8004e10c(const char *, s32)` (not decompiled; all 3 original callers, seq_mapchange and relF auto_00 x2,
  do `cmpwi r3, 0` right after the call), SeqMapChangeWork 0x68/0x6C named msgIdx/loadCnt (only seq_mapchange.c uses
  the struct). Master has not changed any of the 4 files since the branch point afb5f50: applies without conflict.
  Full build: checksums OK, 0 exact functions dropped, only seq_mapChangeMain changed; `check_matches --unit
  seq_mapchange.c` 4 checked, 1 not exact (seq_mapChangeMain); `check_values --unit` 0 findings.
  wip/mapLoad-3 makes the same `bool mapLoad` line change (identical, merges cleanly).
- Leftover: the branch keeps the TEMPORARY `seq_mapchange_c_string_order` helper although seq_mapChangeMain now
  references those strings itself. Harmless (dead code, unit not linked), but remove before linking; whether the pool
  order still holds without it was not tested.
- marioReInit-3 changes only src/mario.c (no header change; branch point = master 6ceae0d). Full build: checksums OK,
  0 exact dropped, only marioReInit changed; `check_matches --unit mario.c` 143 checked, 38 not exact (unchanged set);
  `check_values --unit mario.c` 0 findings.

## Message system and renderProc (2026-12-23)

Same method (tv.py, vals.py, jt.py, classify_diff). tv.py copy `tv2.py` adds two options: several jump tables per
function (table picked by the address loaded in the block) and `--escwin N` (how far above an address-taken stack
buffer a call may write; default 0x100, renderProc run with 0x30 = its largest buffer, a Mtx at 0x80).
msgAnalize and renderProc-2 apply from their own diff; msgDisp and msgWindow_disp-2 conflict with master's msgdrv.c,
selectWindow_Disp-2 conflicts once the others are in: those three spliced (function, its local types, includes, header).
All four msgdrv functions were reviewed together in one file.

| Function | Branch | Verdict | classify_diff | Reason |
|---|---|---|---|---|
| msgAnalize | wip/msgAnalize (4cece8a, 97.52%) | USABLE | LOGIC (false alarm) | vals: 211 value events each, only diff `msgw` = lbl_805adf18 (all msgPool offsets resolve to the same strings); no jump table (tag strcmp chain). tv: 245 block pairs, flags only in the R-tag block (skip in 0x240 counted as escaped by the call-clobber rule) plus one dead `msgPool@ha` r5; R-tag block checked by hand: skip = 1 for 'R' else 2, same strlen(buf+skip)/2 count, both loops same loads/stores to cell +0/+4/+6/+8/+0xc/+0x10/+0x14, same counter +0x38 |
| msgDisp | wip/msgDisp (18ff15a, 95.36%) | USABLE | LOGIC (false alarm) | vals: 121 events, diffs = white 0xff bytes and 270.0f loaded at other points, table label; 16-entry jump table OK; tv 48 pairs, flags = dead table r3 and two forms: lineY address `(i<<2)+0x10000-0xfbc` vs `(i+0x3c11)<<2` (both i*4+0xF044), icon y-check `(unkA+scroll)+y` vs `(scroll+y)+unkA` (integer adds, same result) |
| msgWindow_disp | wip/msgWindow_disp-2 (2cf10e9, 98.25%) | USABLE | LOGIC (false alarm) | vals: 122 events, only the 2 table labels; both jump tables (16, 13 entries) OK; tv2 33 pairs, 3 flags all the dead jump-target r4; fog slot 0x18/0x10 used consistently; no fmadds operand differs |
| selectWindow_Disp | wip/selectWindow_Disp-2 (18fc9e6, 98.53%) | USABLE | LOGIC (false alarm) | vals 23 events, 0 diffs; only real opcode diff: original has 2 `frsp f2,f2` after an `fmadds` (already single precision, so a no-op) before the stfs/iconDispGxAlpha argument; ItemBox: same r3 0x33, colour copy pointer r4 (slot 0xc vs 0x8, consistent), f1-f4, and the 7th arg in f5 = same constant |
| renderProc | wip/renderProc-2 (3ec99d9, 90.27%) | USABLE | LOGIC (false alarm) | vals 80 events, 0 diffs; stack shifted by 4 consistently (0xb4->0xb0, 0xb8->0xb4, 0xbc..0xc4 -> 0xb8..0xc0); polyCount orig slot 0xb0 = ours r25 (both loaded from group+0x3c, compared at the two loop ends, never written elsewhere); tv2 --escwin 0x30: 77 pairs, flags = dead GXBegin r6-r10, dead r4/r14, and the unrolled loop; that loop checked by hand: 8 bytes per pass texMap[count-k-1 .. count-k-8] (orig `lbzx base,(count-(k+j))-1`, ours `lbz -1(base+count-(k+j))`), same table/0x16c chain, 8 sth to the FIFO in the same order, k += 8, same remainder loop |

Full build (all five together, one build; clean-master baseline built first: 10216 functions, 3112 exact):
checksums OK, 0 exact functions dropped, only the 5 functions changed. check_matches msgdrv.c 32 checked / 13 not
exact and animdrv.c 76 / 16, both unchanged from baseline; check_values msgdrv.c and animdrv.c 0 findings. msgdrv.h is
included by 8 units, animdrv.h by 33 (covered by the all-function snapshot).

Header and caller findings:
- `s32 msgDisp(SmartAllocation *, u8, f32, f32)`: original callers are only in msgdrv (msgWindow_disp x9,
  selectWindow_Disp x1); 8 of them do `mr r29, r3` (keyWait), msgDisp returns 0x2710/0/a value in r3. Right.
- `msgDispKeyWait(WindowEntry *)`: the original passes the window in r3 and msgDispKeyWait keeps r3 (`mr r31, r3`). Right;
  master's only C caller is msgWindow_disp.
- msgAnalize does not compile on current master as is: its local `s32 spsndGetSFXEntry(const char *)` conflicts with
  master's `void * spsndGetSFXEntry(const char *)` (spmario_snd.h). Reviewed with the local line removed and
  `(s32)` casts at the two uses (no code change). The branch needs that fix before merging.
- selectWindow_Disp calls windowDispGX_ItemBox through a 7-argument cast; the original callee never reads f5, so the
  7th argument is dead there. Port note: the 3DS build can call the 6-argument prototype.
- `void renderProc(s32 shapeIdx)` is right for renderProc itself (r4 overwritten before any read), but both original
  callers (dispProc, animPoseDrawShape) set r4 before the call, and wip/dispProc(-2) / wip/animPoseDrawShape declare
  renderProc with 2 parameters. Merging needs one prototype: a 2-parameter one with an unused second argument
  leaves renderProc's code unchanged and keeps the callers' r4 setup.

## hud and framedrv (2026-12-24)

Same method (tv2.py, vals.py, labelval.py, classify_diff). Clean-master baseline 0b94464 built first (10216 functions,
3114 exact). hud: hudDisp branch files taken as is (master has not changed hud.c/icondrv.h since its base), then
func_8019b0dc spliced in (plus its HudFlipBox/HudWorkBoxes typedefs and HBOX/HS32 macros, which splice_fn.py does not
copy). framedrv: all five spliced into master's framedrv.c (FrameOv typedef added by hand; master's framePosition3f32
and string-order helper are identical to func_8006a3ac's), framedrv.h fields merged by hand into one header.

| Function | Branch | Verdict | classify_diff | Reason |
|---|---|---|---|---|
| hudDisp | wip/hudDisp (ea7c484, 99.38%) | USABLE | LOGIC (false alarm) | vals 315 events each, only diffs `wp` = lbl_805ae100 naming; tv2 (--alias wp=lbl_805ae100) 56 block pairs, 0 flags (42 stack pairs incl. the number-colour copies) |
| func_8019b0dc | wip/func_8019b0dc (c8a1919, 98.87%; 98.83% combined) | USABLE | LOGIC (false alarm) | vals 215 events, only wp naming and 205.0f loaded one position earlier; 'sousa_02' (first guide block) and 'sousa_01' (second) resolve to the same bytes in the same calls (msgSearch -> FontGetMessageWidth -> FontDrawMessageMtx); tv2 108 pairs, 1 flag = dead volatile f4-f8 at a PSMTXTrans call (f1-f3 equal) |
| func_8006a3ac | wip/func_8006a3ac (d237b80, 99.98%) | USABLE | LOGIC (false alarm) | vals 80 events, 0 diffs; tv2 70 pairs, 0 flags |
| func_80067c94 | wip/func_80067c94-2 (d905802, 96.22%) | USABLE | LOGIC (false alarm) | vals 28 events, only framedrv_wp = lbl_805adfc8; tv2 39 pairs, 4 flags all noise: r5-r10 temps at the two evt_img_alloc_capture calls (a 2-arg user func, r3/r4 equal) and li r0/r3 0x1e at entry; both args arrays checked by hand: same values to 0x30..0x4c / 0x8..0x2c and 0x214 / 0x6c, same case-0 flag masks and 0x8c store |
| func_8006a1b0 | wip/func_8006a1b0-2 (08c2e5b, 99.96%) | USABLE | LOGIC (false alarm) | vals 30 events, 0 diffs; tv2 5 pairs, 0 flags (iconDispGxCol colour pointer: slot 0x10/0x14 swap is consistent) |
| func_800680a4 | wip/func_800680a4-2 (01b9519, 99.12%) | USABLE | LOGIC (false alarm) | vals 13 events, 0 diffs; tv2 1 flag in case 10: orig `stfs f1` of intplGetValue's f32 result, ours stores the `frsp` copy (same single value); by hand same expressions [0x74]-v, [0x6c]-([0x74]-v) -> 0x5c, [0x68]+([0x70]-[0x60]) -> 0x58 |
| func_80069a48 | wip/func_80069a48-2 (ce22d23, 79.67%) | USABLE | LOGIC | Checked op by op. Depth 1 same in both: t = (1.0f / -z) * (bc*z + c0) (fmadds), f31 = fmadds(([0x34]-[0x30]), t, [0x34]). Depth 2: the original computes (1.0f/1.0f) * (bc*z2 + c0) before the fmadds, ours uses (bc*z2 + c0) directly: 1.0f/1.0f = 1.0 exactly and 1.0*x = x exactly (NaN/inf/-0 too), so the fmadds and the final f0/f31 get the same values. Same branch (cam5+0x158 == 0 -> return 1.0f), same calls. The 6 unused loads stored to the dead `p[6]` stack array sit 4 bytes higher in ours (consistent) |

Full builds (one per group): checksums OK both times, 0 exact functions dropped, only the reviewed functions changed.
check_matches hud.c 23 checked / 6 not exact, framedrv.c 27 / 21 (the new near-misses plus remaining stubs);
check_values hud.c (17 exact) and framedrv.c (6 exact) 0 findings. icondrv.h is included by 12 units, framedrv.h by 6
(evt_fairy, evt_frame, framedrv, item_event_data, seq_mapchange, spmario): covered by the all-function snapshot.

Header and caller findings:
- `iconNumberDispGx(..., GXColor color, ...)` (hudDisp branch): CodeWarrior passes the struct as a pointer to a copy in r7;
  the original iconNumberDispGx does `mr r28, r7` then `lbz 0..3(r28)`, and the original caller in ac_shake_timing
  builds the copy at sp+0xc and passes `addi r7, r1, 0xc`. Consistent; no other C caller on master.
- framedrv.h: the three branches' fields do not overlap (0x68 x68, 0x6C y6c, 0x88 animState, 0x8C animTimer, 0x98 alpha98,
  0xDC scale, 0xFC lines, 0x100 lineCount, FrameLine 0x14) and fit master's evtLineWidth at 0x9C; merge them by hand.
  func_8006a1b0/func_8006a3ac `(s32 camId, FrameEntry *)` match their original use as dispEntry callbacks; master's
  frameMain casts func_8006a3ac to DispCallback, still compiles.
- func_80067c94 uses a local FrameOv overlay (name inline at 0x4, 0x70/0x74 as destLength/destHeight where master says
  x70/y74): harmless now, but the overlay and FrameEntry should be reconciled when framedrv is cleaned up.
- Fixes before merging: none in code. func_8006a3ac's branch is from the old base de43c8e and conflicts with master's
  framedrv.c/framedrv.h (func_80069b8c): splice it. Both hud branches add the same iconGetWidthHight declaration and
  overlapping include lines: merge by hand. The TEMPORARY helpers (hud_c_string_order, hud_c_rodata_order1/2, the
  existing framedrv_c_string_order) must go before either unit is flipped to Matching.
- Port note, func_80069a48: no code change needed; if a matcher retries it, the original's extra `1.0f/1.0f *` is an
  exact identity (perhaps a divide by a w of 1.0f) and does not change values.
