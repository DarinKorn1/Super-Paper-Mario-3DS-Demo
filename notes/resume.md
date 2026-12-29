# Resume (the only status file to read at the start of a session)

Continue: "Read CLAUDE.md and continue the overnight run". Rules and coordinator loop: `CLAUDE.md`.

## Claims (check before starting a function; add `<function> — <session> — <time>`; remove the line when finished)
Session B works the measured list from the largest down, session C from the smallest upward.
- DONE 2026-12-25/26 (D: take them from spm-decomp master, no wip branch needed): mapMain 655cab1, animPoseEntry 2827d21, animPoseDrawShape b56f2db, _animPoseDrawMtx 5f0c4a2, animPoseMain c24bacd, animPaperPoseDispSub ef041e8; all of animdrv.c (76/76) and cam_road.c exact on master; notes for D in resume-B.md. Now: npcdrv cluster (boot-path 15.4, largest down: func_801b84d4, func_801ba124, func_801cdb84, mtx_setup, ...); wip/port-usable maintenance (notes/port-usable-branch.md) — B — 2026-12-24
- NEEDED BY THE PORT (session D, 2026-12-22; not claimed, B or C please pick up): `animPoseRefresh` and `renderProc` (boot-path 15.6, priority 2). The 3DS build keeps `animGroupBaseAsync`/`animPoseEntry` real but switched off (`SPM3DS_REAL_ANIM`) because `animPoseEntry` links to `animPoseRefresh` (and onward to `renderProc`); until they exist on master or a usable wip branch the title's animations stay stubbed. Name the branches in the "For session D" block of boot-path.md.
- URGENT FOR THE PORT (session D, 2026-12-28, after merging wip/port-usable into port/3ds = 8b86c6d; session B please review into `wip/port-usable`, then tell D): (1) message path, spliced by D from wip branches and NOT reviewed: `msgDispKeyWait` (`wip/msgDispKeyWait-pool-2` 92.44%; it draws the star pose a/hoshi_2), `FontDrawColor_` (`wip/FontDrawColor_` 79%), `FontDrawCode` (`-2` 85%), `FontDrawCodeMtx` (`-2` 80%), `FontDrawStart_alpha` (same logic as FontDrawStart + alpha; branch 78%), `func_80039d40` (`wip/func_80039d40`, window frame), `mapEntryAnimation` (`wip/mapEntryAnimation` 97.7%, adapted to the new `materialOuts` header); B-reviewed usable but not yet in port-usable: `msgMain` (`-pool2`), `msgWindow_Entry` (`-pool`), `msgWindow_Clear_Main` (`-pool`). (2) still NOT_DECOMPILED and needed: `msgdrvMain`/`msgInit`/`msgLoad`/`msgSearch` are D's hand-written 3DS versions (a test message name looked up on the map returned a fixed pointer = not found), `spmarioInit` (hand-written), `himo` `func_801a5418` (stub hit by poses with a strand), `homebuttonMain`. (3) stub hits on the title/file select/map run (unchanged): VISetTimeToDimming, guideReInit, itemEventDataExit, GXSetNumIndStages, func_8004ec64 (bg draw callback, bgdrv.c: the map background stays black). `GXCopyTex`/`GXSetTexCopy*` are accepted and ignored (render-to-texture unsupported).
- URGENT FOR THE PORT (session D, 2026-12-25, in the order the pose path needs them): real animation is ON in the 3DS build (real animPoseEntry + animGroupBaseAsync; pose files converted to little-endian; map still loads, 0 unmapped). A real pose (a/hoshi_2) loads and gets its texture group, but nothing can be DRAWN or ANIMATED until these are decompiled (none is reached yet, so none shows as STUB HIT; listed by call order): 1. `textureGroupEntry` (3DS stand-in in place), 2. `animPoseMain` (+ its helper func_800451c4; keyframe/delta reader, layout in notes/resume-D.md 'Pose file layout'), 3. `animPoseDrawShape`, 4. `dispProc` / `_animPoseDrawMtx` (display callback), 5. `animPaperPoseDispSub`. Please check your versions against that layout.
- TEMPORARY PLACEHOLDERS in `seq_load_sub.c` from loadMain (028ad96), must be replaced before the file is flipped to `Matching`: uninitialised definitions `lbl_804288a0[7]`, `loadCopySlots`, `loadDataGap_e0`, `loadLoadEvt`, `loadOpenEvt` (they need the real .data contents: the slot tables and two evt scripts). They were added only so the register allocation matches. If the value check ever flags loadMain because of them, loadMain moves to a wip/ branch (user decision 2026-12-22) instead of fighting it.
- A (2026-12-28, progress: notes/resume-A.md; claimed: marioTakeDamage, then func_8013b668, func_80134dd8, func_80137974, mot_29 (wips at 99%+); mot_walk done (wip/mot_walk-2); next mario/mario_motion/mario_hit path functions largest first; animation chain is all done by B)
- NEEDED BY THE PORT (hand-review or finish; not claimed): `JUTFont_CodeToGlyph` (fontmgr, 368 B). The 3DS build runs the 93.70% near-miss `wip/JUTFont_CodeToGlyph-2` (96.01% on the older `wip/JUTFont_CodeToGlyph`). classify_diff.py 2026-12-22: **LOGIC** (one extra `lbz` of a stack byte, two hunks that change instructions, the rest register numbering). It is on the title-to-text path (`JUTFontSetup` and every message window call it): please make it exact or review the logic against the original before text is relied on. -- port session

- NEEDED BY THE PORT (session D, 2026-12-22; for session A, the `Start` text on the title): NW4R `TextBox::Init`, `AllocStringBuffer`, `SetString` (and overloads), `DrawSelf`, `SetFont`, `GetTextDrawRect`; then `ut::TextWriterBase` / `CharWriter` (`Print`, `PrintGlyph`, `LoadTexture`, `SetupGX`) and `ResFont` (`SetResource`, `GetGlyph`, `GetCharWidths`, glyph sheet read). Session D does the 3DS side (glyph sheet textures, glyph quads through the GX layer) and swaps each in as it appears. Also behind the file select: `FontDrawStart`, `FontDrawMessageMtx`, `FontGetMessageWidthLine` (C has FontDraw* claimed), `msgLoad`/`msgSearch` (C), `iconGX`, `pausewinNumberToString`. — D — 2026-12-22

- NEEDED BY THE PORT (session D, 2026-12-22; for session C, not claimed by anyone): first-map path stubs, in the order the game reaches them: `func_800d45dc` (first command of the file-select opening event, 200 B), `Locate` (the DMD chunk locator `mapLoad` calls right after the map archive is open; nothing after it works without it), `func_8004e4b0`, `func_8004e608`, `mapUnLoad`, `hudReInit`, `guideReInit`, `_fairyReInit`, `func_80152fec`, `itemEventDataExit`, then `mapEntryAnimation`, `lightEntry`, `mapSetPaperAmbColor`, `mapResetPaperAmbColor`, `shadowGetDepthShadowColor`, `hitCalcVtxPosition`, `lightGetNearObj` (97.x near-miss exists), `marioAddTamara`, `marioPaperOn`, `npcEnemyTemplates`/`npcTribes` (data), `npcUpdateSetupFile`, `setupReadItemInfo`, `setupSpawnItems`, `seq_gameOverInit/Main/Exit`, `func_8002ea54`, `func_8004e10c`, `func_800808f0`, `func_800ae3dc`, `func_800b606c`, `func_800cbf18`, `func_8012244c`, `func_8013b218`, `func_8019c234`, `func_802498f4`, `_mapEnt`, `fairyExtraEntry`. (`python -I platform/3ds/tools/stub_check.py` lists which stubs already have a wip/ branch.) The 11 file-select event helpers `func_80241408`-`func_80241804` are real now (evt_nand.c is in the port build). — D — 2026-12-22
- UPDATE 2026-12-23 (session D): wip versions of Locate, func_8004e4b0/e608, _fairyReInit, func_80152fec, hudReInit, mapUnLoad, _mapEnt, fairyEntry, mapEntryAnimation, mapDisp, mapSetPolygon and 12 more are merged into the port. Still needed by the port, in this order: `itemEntry` (itemdrv, not decompiled; coins of every map), `guideReInit` (no wip branch), `lightEntry` (wip/lightEntry has the old signature, conflicts with master's header: please re-base it), `hitCalcVtxPosition` (wip exists; needs the hit mesh format: the port converts only the list counts), `cam_road.c` (camera road reader: camera_road.bin is still big-endian and unread), `func_8004e10c`, `func_8019c234`, `func_802498f4` (wip branches conflict with master), `animGroupBaseAsync`, `itemEventDataExit`, `wip/mapMain` (conflicts with mapEntryAnimation in mapdrv.h; re-base), `func_800d45dc`. — D — 2026-12-23
- NEEDED BY THE PORT (session D, 2026-12-25, for session B): please review `wip/mapMain` and add it to `wip/port-usable`, so it comes in cleanly with the next merge (my own attempt to merge it conflicted with master's animation types in mapdrv.h, so I left mapMain as an empty stand-in). The port-usable merge now has a safety check: `python -I platform/3ds/tools/merge_check.py` (in spm-decomp-port) fails if a `__3DS__` block of the port went missing. - D - 2026-12-25
- NEEDED BY THE PORT (session D, 2026-12-25, for session B): hitCalcVtxPosition is in and works through the map load (thanks). Next blocker for anything animated: `animPoseEntry` (wip/animPoseEntry 94.66%, 2,380 B; the real animGroupBaseAsync now reaches it and asserts), then `animPoseMain` (5,180 B), `animPaperPoseDispSub`, `animPoseDrawShape`. (Correction 2026-12-25: animPoseEntry is already spliced under SPM3DS_REAL_ANIM and marked usable by B, so no review is needed; the pose heap is now sized per console.) What blocks animation is the little-endian conversion of the pose files in /a/, whose element layouts (shapes, polygons, groups, samplers, deltas) are only defined by animPoseDrawShape, animPoseMain and animPaperPoseDispSub: please prioritise those three for review or decompilation. - D - 2026-12-25
- URGENT, NEEDED BY THE PORT (session D, 2026-12-25, hardware): `hitCalcVtxPosition` (hitdrv.c, 1,260 B, listed N39 in boot-path 15.x; wip/hitCalcVtxPosition and -master exist but are not in wip/port-usable and have no 15.8 row). On the original 3DS XL the game stops right after `STUB HIT: hitCalcVtxPosition` on the first map (aa1_01): `_hitEnt` calls it for every hit mesh. Please review it for the port (first priority after cam_road) or tell me it is unusable and I write a platform version from the decomp types. - D - 2026-12-25
- NEEDED BY THE PORT (session D, 2026-12-24, for session B, to review and add to wip/port-usable): `animGroupBaseAsync` (first stub hit on the way to the map; wip/animGroupBaseAsync, -2), `animPaperPoseDispSub` (animdrv, not decompiled; no animated pose can be drawn), `marioMain`, `marioInit`, `marioReInit`, marioEntry and the other Mario creation functions (wip/marioMain, marioInit-3, marioReInit-3), `mapMain` re-based on master's mapdrv.h animation types (wip/mapMain conflicts; map animations also need the animation_table/curve_table converter, which I will write once the types are settled), `hitCalcVtxPosition`, `guideReInit`, `itemEventDataExit`. - D - 2026-12-24
- NEEDED BY THE PORT (session D, 2026-12-24): `func_8004ec64`, the map background draw callback in bgdrv.c (not decompiled; bgMain, func_8004e4b0, func_8004e608 are merged, so the background is black only because this one is missing). Not claimed by anyone. — D

## RESUMED 2026-12-21 (title path only; queue: `notes/boot-path-queue.md`)
User resumed matching until the weekly reset (Tue ~14:00). Scope: the 36 Dolphin-measured title functions (boot-path.md sections 10-11; queue file section 2: camdrv, fontmgr, fadedrv, animdrv first, by size). Raised caps (tiny 4, small 6, medium 10, large 14, huge 20; `build.py`, earlier builds count; old records reopen). Strongest model for large/huge. Skip sound, wpadMain, spmarioInit, relF, NW4R, homebuttonMain (to be stubbed), the 29 world drivers.
Done: offscreenNameToId exact (master b9a80ae); shadowCharShadowDisp_Projection 99.89 and func_80075554 99.91 usable on wip/. Running: animPoseRelease. One working tree, so one function at a time; flow: matcher -> `land.py <unit>`.

## (older) PAUSED (2026-12-20)
User paused all new matching while studying GalaxyCTR to pick the functions the 3DS boot path needs. Start no new functions until told.
- **Last attempt finished:** relf_02 batch 19 (`func_80c497bc`, 100%, 3 builds), landed. Master `12fea93` pushed through `safe_push.py` (main.dol OK, relF.rel OK) after merging the 5 `cleanup/work` commits (`func_800524d0`, `func_80022590`, `func_80c48188`, `func_80c45dd4`, `func_8016bbf4`; `check_matches --commits`: checked 5, not exactly 100%: 0; cleanup/work is now an ancestor of master).
- **Processes:** none of mine running (checked python/ninja/objdiff list; nothing of Antigravity touched). Tier 0 never started, so nothing to resume there. `remeasure.py` finished (880 branches, `notes/remeasure.md`).
- **relF queues:** relf_02 stopped before batch 20/599 (`func_80c498cc:196`; batches 1-19 done in address order; wip near-misses: `func_80c487dc` 86.57, `func_80c48990` 99.94, `func_80c491f8` 99.56, `func_80c49308` 84.62, `func_80c49458` 98.03, `func_80c495fc` 89.83). relf_01: 35/53 exact, 18 near-misses on wip, unlinked. relf_03 queued (217), relf_04 near-miss `func_80ca9864` 99.71%, relf_00 5/5 exact but unlinked.
- **large-plan / Tier 0 / harness coverage check:** `notes/large-plan.md` not created; Tier 0 and coverage check not started (definitions never given). Ranking would come from `notes/remeasure.md`.
- **To resume:** `python -I notes/tools/phase3_queue.py next relf_02.c`, launch one `decomp-matcher` (sonnet; effort low for tiny/small) per the coordinator loop in `CLAUDE.md`, then `land.py relf_02.c`. Cleanup retries: a quarter of each window. Re-run `remeasure.py` after master changes if wanted.

## Cleanup RESUMED 2026-12-21 (until the weekly reset, Tue ~2 PM; large/huge allowed; title-path list in `boot-path.md` first, then the 95-98% band)
Session C (me). MERGED to master and pushed 2026-12-21 via safe_push (both checksums OK). Landed (`check_matches --commits master..cleanup/work`: 5 checked, 0 not exact), all exact + `check_values` 0 findings:
`shadowCharShadowDisp_Projection` (2 builds: declare `k2` before `k1`), `parsePush` (4: `s32 d = ++work.depth;`, `level = 0` before `state = 0`), `msgGetCommand` (3: `u8 c = (u8) *command;` with `switch ((char) c)`), `func_801161b0` (2: null case goes through the shared tail via a nested ternary), `func_800e0a84` (1: wip unchanged is exact now).
Tried, unchanged (all on their wip branches): `animPoseRelease` (6 builds, group/texGroup r29/r30 swap, 5 declaration shapes), `lightGetNearObj` (4, i/s register swap), `func_800808f0` (4, commuted `add` of entry base), `func_8014209c` (2, one `fneg` scheduled before the store), `evt_cam3d_evt_zoom_in` (2, a5/a6 r23/r28). Pool-blocked: `marioInit` (rodata 0x120 vs 0x20), `func_80131ee8` (string pool 0x53 vs 0x35). relF wips (`func_80c47310`) no longer cherry-pick cleanly (relf_01.c conflict): redo by hand. Next: title-path rows not yet tried (`fadeEntry`, `spmarioInit` retries, camera huge functions), then the remaining 95-98% rows (`func_8013f7e8`, `func_8016a198`, `func_8002e4c8`, `evt_mobj_kaze`).
Remaining difference kind per stopped function (for checking the classifier): `animPoseRelease` register swap (B has since landed it exact); `lightGetNearObj` register swap (loop counter vs pointer); `func_800808f0` instruction order (commuted `add` operands) plus a label; `func_8014209c` instruction order (`fneg` vs store scheduling) plus labels; `evt_cam3d_evt_zoom_in` register swap (r23/r28); `marioInit` pool/data offset (rodata 0x120 vs 0x20) plus register; `func_80131ee8` pool offset (string 0x53 vs 0x35) plus float register swaps; `func_80c47310` not looked at (relF paused, see `deferred.md`).
Stopped later 2026-12-21 (kind of the remaining difference): `msgPreLoad` pool offset (format string at pool +0x7, earlier msgdrv stubs own the first bytes; 0 builds); `msgSearch` pool offset (string at +0x2c8) plus a register swap (msgw r31 vs r30); `lightInit` data layout (the original keeps two separate 4-byte 0xFF colour constants in .sdata2, ours merges them into one) plus instruction order of one `addi`/`sth` pair; `func_8013f7e8` (5 builds) instruction order: the original keeps the array pointer `arr` in a register (r26) for the final stores and the second loop, ours indexes through a different induction pointer; tried `f32 * ap = arr` in three declaration places, which fixes the shape but swaps r25/r26.
**msgPool content check (2026-12-21, session C): decision: keep (user, option 1; rule 10 added to CLAUDE.md).** The 984-byte pool holds: file/format strings (`global`, `%s/%s/%s.txt`, `./%s/%s.txt`), source name and assert expressions (`msgdrv.c`, `(count & 1) != 1`, `(id < MSGDVDS_MAX)`, `(winp!=NULL)` ...), 5 Japanese developer error messages (odd message data count, invalid DVD message id, message char buffer overflow, sound label too long, no message window), message-markup tag names (`key`, `scale`, `wave`, `col`, `dkey` ...), npc/anim/sound identifiers (`hoshi_2`, `__guide__`, `S_1`, `SFX_SYS_...`). No dialogue. ONE player-visible string: offset 0x2aa, the French Wii Remote name (16 bytes, Latin-1, after `wii_remote`). The pool array, including it, is already on origin master (pushed 2026-12-21 with msgPreLoad). Needs the user decision on how to keep it out.
msgdrv, second round (2026-12-21, session C): `msgInit` exact (3 builds: pool base as a local `const char * pool = msgPool;`, `len` kept in a local and `file->size` stored after the two flags). Local master has it (ff from cleanup/work) but it is NOT pushed (safe_push refuses while session B has uncommitted animdrv edits); together with `marioReset`. Stopped: `msgdrvMain` (8 builds) register numbering only (n/2 temp r0/r3 and the pool-base register r30/r31), `wip/msgdrvMain-pool`, REG_ONLY by the fdiff report; `msgDispKeyWait` (6 builds) LOGIC per classifier (one `lfs` constant load fewer, one `fmr` more) plus float register choice and a load scheduled later in the prologue, `wip/msgDispKeyWait-pool`; `msgMain` (1 build, not worked): the wip has a real logic difference (history index `n-1` vs `n`, 162 differing lines of 524), needs a proper pass, large function. Header changes in the wips: `msgDispKeyWait(WindowEntry *)`, `s32 msgMain(SmartAllocation *)`.
msgMain (2026-12-22, session C): 523-line function, 162 -> 87 differing lines, 7 builds, not exact. Remaining: `extsb` x3 on `talkVolume` (the original sign-extends before the u8 param; tried field s8, casts through s32, a function-pointer cast, a local s32: the compiler always drops it), and the jump table as its own `.data` object. Everything else matches in shape. Branch `wip/msgMain-pool2` on origin. Header change `s32 msgMain(SmartAllocation *)` only goes to master with the function. Landing rule (user, 2026-12-22): after every `safe_push.py` run, `git fetch` and check my commits are ancestors of `origin/master`.
itemTypeNameToId (2026-12-22, session C): EXACT, landed (origin/master contains it, verified with fetch). Two causes: wrong prefix string (`ITEM_ID_KEY_` -> `ITEM_ID_COOK_`) and the pool offset (0x2a5 vs 0xb6). Pool fix = `item_c_string_order` helper at the top of `itemdrv.c` listing the original pool strings 0..0x2a5 in order (asset ids, SFX/BGM names, assert text and 4 SJIS developer messages; no dialogue; rule 10 ok). Generator: scratchpad `gen_order.py` (pool bin -> helper). Same technique should work for other units whose pool is blocked by stubs (cheaper than the whole-pool array).
msgWindow_Entry / msgWindow_Clear_Main (2026-12-22, session C): stopped, not matched; kind = control-flow shape. The original `switch (entry->type)` compiles to a 16-entry jump table (cases 1, 5/15, 10 plus default; table `jumptable_80405EF0` in .data), ours (`wip/msgWindow_Entry-pool`, `wip/msgWindow_Clear_Main-pool`) compiles to a compare chain. Adding explicit empty cases for the unused values 0..15 did not change it (the compiler drops them). The behaviour is the same, the instruction sequence is not; both branches stay usable for the port as logic-equivalent near-misses, but classify_diff says LOGIC. A real fix needs the original case structure (maybe more distinct targets) or a data-level jump table, not found in 1 build each.
lightInit (2026-12-22, session C): near-miss, not exact, `wip/lightInit-cleanup2` on origin (rebased on current master). 20 differing lines: 16 label/numbering (including the four separate `.sdata2` byte symbols of the 0xFF colour, ours is one 4-byte object, so `lightWhiteA+0x1` vs `lbl_805b0151`), and 3 instruction-order lines (`addi r4`/`sth` pair around the strcpy call; moving the flags store after the strcpy made it worse). Kind: scheduling + data symbol naming, no logic difference; classify_diff says LOGIC only because of the symbol+offset operands. Usable for the port.
marioInit (2026-12-22, session C): 99.26%, REG_ONLY. The rodata offset difference (0x120 vs 0x18) was missing data before the Vec3 constants: the original unit has 0xFC bytes of name strings (p_wii_mario ... r_ha) then Vec3 constants. Fix = `static const u8 marioRodataPre[0x108]` at the top of mario.c, referenced from `mario_c_string_order` so it is kept. Remaining: Vec3 block register numbering. `wip/marioInit-3` on origin; not on master (not exact). Same trick may unblock `func_80131ee8` (mario_hit.c) if its rodata has a prefix.
func_80131ee8 (2026-12-22, session C): stopped, not matched (data-blocked). The only non-register differences are the string pool offsets: original `A_1_b` at 0x53 of the mario_hit.c pool, ours at 0x35. The original pool starts `mario_hit.c`, `index < marioGetNumHitParts()`, one SJIS developer message (30 bytes: an "unused hit part" assert text), then `A_1_b`..., and the `idx<marioGetCharaMotionNumber` strings come LATER in the original pool, while our decompiled functions above func_80131ee8 (func_801318f8 etc.) emit them first. So the original emits those assert strings in a different order than the source order we reproduce (probably deferred inline functions), or those functions carry different strings. Tried a helper that emits the three early strings first: that shifts A_1_b to 0x7c (both sets in the pool). Needs the idx<... strings to move behind `A_1_b`; not solved. Kind: pool offset + float register swaps (classify: POOL/REG, no logic).
func_80131ee8 UPDATE (2026-12-22, session C): pool blocker SOLVED, not by a helper but by fixing the source: the six `__assert2` calls in the decompiled functions used the wrong text (`idx<marioGetCharaMotionNumber`); the original uses `"index < marioGetNumHitParts()"` and the 40-byte SJIS developer message (assert text, rule 10 ok), so the pool order was right all along. Now 99.91%, classify REG_ONLY: remaining 64 lines = float register numbering of the third component (`e`, f27 vs f4 in the three `ang` branches; tried `e = 0.0f`, swapped declaration order) plus label naming. 4 builds. `wip/func_80131ee8-3` on origin. Lesson: when a pool offset is off, first compare the strings the ORIGINAL code loads at each call site with those in our source.
First-map priority 1, later (session C, 2026-12-22): `makeDisplayList` EXACT, landed (verified with fetch). Causes: the two `SPM_ASSERT_` macros stringified our own expressions, but the original strings are `mp->dl_size[j]` and `(((u32)buf_ptr - (u32)group_p->kind[ kind_idx ].dl_buf) <= ...)`; replaced by explicit `__assert2(__FILE__, line, "<original text>", msg)`; `cullModes[4] = {1,2,3,0}` table; the `GXSetCullMode` call goes through `((void (*)(u32)) GXSetCullMode)(...)` so no `clrlwi` is added; header prototype for `mapSetMaterial` replaces its UNKNOWN_FUNCTION line. Lesson (again): a shifted pool offset usually means our assert text differs from the original. `mapSetTextureMatrix` and `mapSetMaterialFogMapObj` are hand-reviewed usable near-misses in boot-path 15.8 (`-2` branches). Working rule from the user: no `git reset --hard`; use a new branch.
Priority 1 continued (session C, 2026-12-22): `mapReset` rebuilt (`wip/mapReset-2`, 2 builds, COSMETIC_MIX: group/entry r29/r30 swap, header field `unknown_0x6a4` is u8[4] on master so cast, needs `#include <spm/memory.h>`), in boot-path 15.8. `FontDrawStart_alpha` (2 builds, not kept): classify LOGIC (our compiler computes `base.a * alpha / 255` and the colour copy through different instructions: 67 differing lines, opcode counts differ), so the old wip does not help; `JUTFont_DrawStart` takes GXColor by value on master. Stays unmatched, not usable. The boot-path 15.8 table is shared with session B.
First-map list, priority 1 (session C, 2026-12-22): the old mapdrv wips no longer cherry-pick (header and stub conflicts, interleaved hunks), so I re-applied each function by hand on current master, `-2` branches on origin: `mapSetFog` (`wip/mapSetFog-2`, 5 builds; group via `wp->groups[wp->activeGroup].entries[0].fogDefs[fogId]`; classify REG_ONLY: original takes wp in r11, fogId*0x14 in r9; ours r7/r3), `mapSearchAnmObj` (`wip/mapSearchAnmObj-2`, 3 builds, REG_ONLY: r29/r30/r31 permutation of entry/count/animCount; declaration orders tried did not change it), `mapSearchDmdMaterial` (`wip/mapSearchDmdMaterial-2`, 2 builds; needs local `MapFileMaterialName`/`MapFileMaterialNameTable` typedefs; REG_ONLY numbering; entry/e/j registers differ). All three build now and are usable for the port (no logic difference). User added stage 3 (prologue) to my scope after stages 1-2.
Later 95-98% band (session C, 2026-12-22): `func_80137180` 99.61% (was 98.46): declare `zero` and `step` before `d` fixed the f28/f29 swap; 2 scheduling lines left (last word of a struct copy: original `stwx r0,r29,r5` then `add r7`, ours `add r7` then `stw 0(r7)`; comma vs separate `cnt++` did not matter), `wip/func_80137180-2`. `func_80173a30` (1 build) stays: stack Vec3 zero stores interleaved differently (scheduling) plus two extra `b` instructions. `func_80142ccc` (2): scheduling of one `lfs f29` plus the zero constant must be the extern `lbl_805b279c`; using it directly or via a local made the shape worse (43 lines), stays 95.51%.
95-98% band, session C, 2026-12-22 (all landed and verified with fetch unless noted): `func_801581a4` EXACT (1 build: `s32 e`, `(bool) e` cast at the call; bool masked with extrwi), `func_8014a2bc` EXACT (1: loop increment order `base += 0x20, name += 0x20`), `func_80135708` EXACT (2: wrong assert strings fixed to the original text `mp->numHitObjRideArray < ...`/`NumHitObjRide:%d`, same `index < marioGetNumHitParts()` fix as func_80131ee8, plus a `mario_hit_c_string_order` helper on master in mario_hit.c; helper holds pool strings 0..0x7a). Stopped: `func_802464dc` (3 builds) instruction order only, one commuted `add r3,r3,r30` that the compiler canonicalises; `func_80166c54` (1) scheduling of three `lfs f29,0x18(r1)` loads past `marioGetPtr`, swapping g29/g30 declaration made it worse (register swap).
func_8016a198 (2026-12-22, session C): EXACT, landed (verified with fetch; 1 build): declare `CatchTarget8016a198 * t;` first, assign later (fixed r29/r30). `func_8013f7e8` (1 more build, 6 total): `ap = arr` for the last two stores made it worse (arr address computed early in r4); unchanged on `wip/func_8013f7e8`, instruction order + r26 base reuse.
func_8002e4c8 (2026-12-22, session C): EXACT, landed (origin/master contains it, verified with fetch; 1 build). Fix: `Vec3 * base = (Vec3 *) wp->otherEntries;` in a local, then `mn = &base[idx2]; mx = &base[idx2 + 1];` (fixed the r5/r6 swap). `evt_mobj_kaze` (2 builds): 4 differing lines, kind = instruction order (one `stw r4,0x28(r1)` of the zero `delta` scheduled later) plus a label; moving the `delta` declaration made it worse (stack offset changed); kept on `wip/evt_mobj_kaze`. `spmarioInit` (1 build, swapped `modes`/`wide` declaration order): no change, REG_ONLY plus 5 `mr`/`addi` lines, no pool offset difference any more.
msgdrv pool + lightdrv data (2026-12-21, session C): whole msgdrv pool defined as `msgPool` (master, pushed); exact: `msgPreLoad`, `msgSetTalkPose`, `msgSetStayPose`, `msgWindow_Continue`. Stopped: `msgSearch` (5 builds) and `msgSearchNoFallback` (2) register swap (REG_ONLY), `msgLoad` (6) register swap `p` r29/r30 (REG_ONLY), `msgWindow_Entry` data (jump table object) + LOGIC, `msgWindow_Clear_Main` switch shape (LOGIC), `lightInit` (2) two separate const colours fix the data layout, one addi/sth scheduling difference left (classifier: LOGIC on immediates). Branches `wip/*-pool` and `wip/lightInit-cleanup` pushed. Next: msgInit, msgdrvMain, msgDispKeyWait, msgMain on the pool; then `func_8005bd04`, `marioReset`.
Session C later: `marioReset` exact (2 builds, last four Vec3 stores via `&marioWork` instead of `wp`), fast-forwarded into local master but NOT pushed (safe_push refused: session B has uncommitted `animdrv` edits in spm-decomp); the next `safe_push.py`/`land.py` push by whoever lands next carries it. `func_8005bd04` stopped (3 builds): LOGIC-level, the original keeps two unused stack copies of the colours (8 extra byte stores), our compiler drops them; a class-typed local and a temporary copy did not keep them.

## Phase 3b (started 2026-12-12; plan: `phase3b-plan.md`, counts: `remaining-work.md`)
Phase 3 ended with `search.c` (#116, last plan row). Two strands, approved by the user 2026-12-12; roughly 75% of each usage window for A, 25% for B.
Only one emulator at a time across both folders (lock: `notes/tools/emu_lock.py`, file `SPM_harness/emulator.lock`; `dolphin_test.py` and `azahar_test.py` take it, waiting up to an hour).

**A. relF (main folder `spm-decomp`, master).** relF is the game's single big module (1,033 functions); Flipside room code is its whole body.
- 2026-12-12: split into 5 units `relf_00`-`relf_04` (level A, strongest data cuts; asm only), checksums OK, pushed as `c83b739`. Details and the
  weaker levels B and C: `relf-splits-proposal.md`. The middle is two big linked blocks (704 and 219 functions) that data and calls cannot divide.
- No `he1` (Chapter 1) code block exists in relF: `he1_*` strings are door destinations in Flipside's tables.
- 2026-12-12 tooling: `phase3_queue.py`, `build.py`, `finish.py`, `land.py`, `to_wip.py`, `check_matches.py` now accept relF units (source in `rel/`, report names `relF/<unit>`).
  Tested on `dan.c` (queue made: 2 stubs; 16 functions exact by label, not 23). **`check_values.py` does not cover relF yet** (check_matches prints a NOTE): until it does, relF "100%" means labels only.
- 2026-12-12 later: `check_values.py` now covers relF (`hybrid_check.py --rel`: values from `build/EU0/relF/obj`, main.dol targets by name); `dan.c` 16 exact functions, 0 findings (negative test showed it does compare).
  Stubs `rel/relf_00.c`, `relf_01.c`, `relf_04.c` queued and pushed (5, 53, 3 functions). First batch of relf_00 given to a subagent (tests the relF pipeline end to end).
- animdrv: upstream/animdrv-test is only a test hack (own heap in `animPoseRefresh`, not original code) plus struct guesses; our header is already richer. Took only the `wp` symbol and `.sdata` split (master, pushed). animdrv.c stays a NonStarted file (76 functions); matching it needs `phase3_queue.py make animdrv.c --stub`, listed in `phase3b-plan.md`.
- Emulator lock tested 2026-12-12: a second process waits and gets it when the first exits; a lock left by a dead pid is taken over at once (test file via `EMU_LOCK_FILE`).
- Replay 11: all five DUP files together with `--share-data` still FREEZE (dispdrv 6 and icondrv 2 DUP lines remain). So `--share-data` is NOT shown to fix them; do not make it the default. Single-file runs were disturbed by two loops sharing one worktree; rerun one loop only.
- relf_00.c: all 5 functions exact (measured, values clean), pushed; relf_04 and relf_01 next. **Blocker for linking relF C (not for matching):** flipping `relf_00.c` to Matching fails the REL link
  (`_eti_init_info` / `__init_cpp_exceptions.cpp` needed when C++ exceptions are on: relF has no extab sections and the Runtime unit sits outside the Rel link). Reverted, master OK. `dan.c` has the same problem.
  Needs a decision on how the REL gets its exception runtime (or compiling rel with `-Cpp_exceptions off`, which changes bytes only if functions use exceptions). Matching continues meanwhile.
- Replay 11 single-file runs (`--share-data`): `imgdrv` PASSES (only a mario.y jitter; before it froze), so share-data fixes imgdrv. offscreen/dispdrv/icondrv/fadedrv could not be tested:
  the test worktree's non-matching builds now fail on relF (relF.bin roundtrip / REL link), caused by the new relF split. The hybrid harness needs relF fixed first (same blocker).
- relF exceptions: `-Cpp_exceptions off` (rel only) is in master; main.dol objects unchanged, checksums OK. It removes the `_eti_init_info` link error but is NOT yet proven by a linked unit:
  relf_00's constants sit inside a bigger string pool in another order (auto split is not a file boundary); dan.c stops on unknown symbol `effSmallStarEntry`; relf_04 has one 99.71% near-miss.
- relF matching: relf_04 2/3 exact. relf_01 PAUSED after batch 3 of 37: many near-misses are only string-pool offsets caused by the split cutting a larger pool. Fix the boundary before spending more.
  (Versions using `extern char lbl_...[]` diff clean but `check_values` refuses them as EXTERN.)
- Test harness fix (`test_build.py`): padding edited objects in place and stayed in the build folder, so even sanity builds differed. It now pads only Equivalent units and recompiles padded ones.
  **All replay results before 2026-12-12 evening from non-matching builds are suspect** (earlier DUP failures may have been this). Control without C: passes (only mario.y jitter). Old build folders kept as `spm-decomp-test/build/EU0.stale*` (can be deleted on request).
- Replay 11 FINAL (fixed harness, 2026-12-12): with `--share-data` offscreen, dispdrv, imgdrv PASS; fadedrv (freeze at frame 31) and icondrv (freeze) FAIL. Controls without it: offscreen and imgdrv freeze, dispdrv passes.
  So share-data fixes offscreen and imgdrv; dispdrv was only the harness. `hybrid.py` default not changed (not all five fixed); CLAUDE.md already requires `--share-data`. Next: rerun acdrv and search.c replays on the fixed harness.
- animdrv.c matching FINISHED 2026-12-14: all 66 batches logged; 58 of 76 functions exact (measured; check_values 0 findings),
  the rest near-misses on wip/ or huge (deferred). Stays NonMatching. Next: cleanup list (acdrv fault first).
- acdrv FIXED 2026-12-14 (master, pushed): the original `wp` is a .sdata pointer initialised to a .bss work area (`wp = &work`); our C had a NULL static, so `acInit` wrote to address 0 (bytes still matched, so no check saw it).
  Now `static AcWork work; static AcWork * wp = &work;`: still 10 exact, 0 value findings. Replay 17 (acdrv alone, share-data): PASS (mario.x/y jitter only, 0 new log lines, rerun once). acdrv is 'replayed'.
  **Same pattern in `hud.c`: fixed and pushed 2026-12-14** (17 exact, 0 findings, unchanged). `pausewin.c` and `windowdrv.c` checked: no such bug (pausewin allocates `wp` itself, windowdrv assigns it). Other files not scanned by name may still have it.
- search.c RESOLVED 2026-12-14: the 'link error' (multiply-defined `lbl_805ae1c0`, also the NULL-pointer pattern: original starts as `lbl_80535208`, C as 0) was caused by running `hybrid.py --share-data` BEFORE `hybrid_check.py` (it reads `hybrid/<file>.dups.txt`, written by the check).
  Always run `hybrid_check.py <file>.c` first. With that order search.c hybridises (60 functions from C, 0 kept as asm) and replay 18 PASSES (mario jitter only, no new log lines; not shown that the replay reaches search code, so 'replayed' only).
  The earlier replay scripts (r16/r17) ran the check after the build; acdrv still passed because its names did not collide. `hybrid.py` now writes the whole build output to `$HYBRID_LOG` on an unhandled failure.
- Stubborn files 2026-12-15 (master, pushed, both checksums OK): **`sptexture.c` LINKED** (wp = &work pointer, data splits, 8-byte sdata symbol split); **`eff_spm_use.c` LINKED** (found a real data error: second colour was white, original orange; rodata 48 B + sdata2 24 B ranges).
  **`mot_slit.c`**: string pool now defined in the C (was an extern label), 23 exact, still NonMatching. Left: its .sdata2 holds `6.0f` then a black colour `{0,0,0,0xff}` whose alpha byte `lbl_805b2edb` is read alone; a C const colour or u8 pair changes the function to 96.5% (reloc name differs) or lands elsewhere. Ranges to use once solved: .rodata 0x80335F20-0x80335FB8, .data 0x80428528-0x804285B0 (jump tables), .sdata2 0x805B2EC0-0x805B2F18.
  `mot_crouch.c` tried 2026-12-15: its 14 float constants (0x805B2224-0x805B2268) are SHARED with other units' files (the original linker kept one copy each), so splitting only the 36 unique bytes (0x805B2240-0x805B2264) fails: the text then loads its own copies at other offsets (diffs in the lfs offsets).
  A fix needs the shared constants at their original addresses (one big sdata2 range for the whole group of files that share them, or those files linked first). Left on the cleanup list.
  Tool: `notes/tools/dol_diff.py built.dol orig.dol` lists the differing byte ranges. Check with `doldiff.py`-style compare of main.dol vs orig (scratchpad) to find the differing bytes quickly.
- **2026-12-15 user plan (in order):** (1) reclaim: Antigravity's queue already holds every non-huge function of plan rows 68-83, so nothing returns (verified with `phase3_queue.py make`, which now skips functions still unchecked in `spm-decomp-ag/notes/ag-queue.md`); rows 84+ are mine and mostly done.
  (2) relF pools: the near-misses are NOT a split-boundary fault. relF asm uses absolute labels; a string's offset in our unit's pool depends on every earlier-address function that uses strings being defined in the same C (MWCC pools in first-use order). `relf_01` queue reordered by ADDRESS (backup of the old order is in the scratchpad) so pools build up; a near-miss early in the chain breaks everything after it, so retry the wip near-misses (func_80c486bc etc.) once their predecessors are exact.
  The subagent launch for `func_80c45bdc` was DENIED by the auto-mode classifier, so relF matching has not restarted: needs the user to allow subagents (or I match by hand).
  (4) `ag_build.py` removed (untracked, not committed).
- **ANTIGRAVITY READY (2026-12-15 01:55:10 -0700)**: merge done. 156 new claims all exactly 100% (check_matches --commits + values); master built and pushed (main.dol OK, relF.rel OK);
  exact functions 2,742 -> 2,902 (160 new, none lost). 18 header conflicts resolved (typed signatures kept from master, AG's new declarations added, casts/definitions adjusted so both sides compile;
  e.g. func_800611d8 and func_80064a5c, func_8004e710/e77c/e790, GX tev stage args, gp->unknown_0xc4 is a u32 not a pointer). ag/work = master + queue refill (150 unfinished, plan rows 68+), pushed.
  AG's unfinished func_80028774 WIP (508c373) is in ag-results.md as NOT counted. The 9 evt_npc rows in ag-results are old (already reverted to stubs by merge #3).
  Tools added: ag_build.py (builds spm-decomp-ag only; the user allowed one run), SAFE_PUSH_LOG and HYBRID_LOG debug env vars.
- Linked files merged: the four cleanup files are on master (`6c4c4ac`), main.dol OK, relF.rel OK.
- Next: choose the first relF units to match (small first: `relf_00` 5 functions, `relf_04` 3, `relf_01` 53), queue them with `phase3_queue.py` (check that it accepts `rel/` units),
  add `check_values.py` support for relF, then match; move a boundary if a pool or table does not line up.

**B. cleanup (worktree `spm-decomp-cleanup`, branch `cleanup/work`, never pushed).** Tools: `notes/tools/cleanup_link.py` (flip files to Matching, build, checksums),
`cleanup_data.py` (finds a file's data ranges). Worktree has its own build; `orig/EU0/sys`, `files/rel` and `build/{compilers,tools,binutils}` were copied (not the .iso).
- Linking test (2026-12-12): flipping the six exact files plus `seq_load.c` and `seq_gameover.c` fails both checksums, alone and together; base build of the worktree is OK.
  **Shared cause found:** their `splits.txt` blocks list only `.text`/extab, so the constants and strings they use stay in the unassigned gap and the compiled file adds a second copy.
  Fix: add the unit's own `.rodata`/`.sdata`/`.sdata2`/`.data` ranges (sizes equal to the compiled object's). Variables the C does not define stay in the gap as original asm.
  **Done 2026-12-12 on branch `cleanup/work` (commit 259662c, not on master):** `eff_map_water`, `eff_cheri_shell`, `seq_load`, `seq_gameover` now link as Matching, both checksums OK.
  Still failing: `eff_spm_use` (rodata 48 vs 42 B compiled), `mot_crouch`, `mot_slit`, `sptexture` (the C defines different data than the original). Master has not been changed for these yet.
  This probably explains most of the "Not linkable" files, not only these eight.
  **Merged to master 2026-12-12.** `cleanup_pass.py` (systematic pass; matches the hand-found ranges for 2 files, 2 more have an ambiguous `.data`) tried the four stubborn files: none link.
  What differs (`cleanup_diffdata.py`): eff_spm_use .rodata 42 vs 48 B and .sdata2 20 vs 24 B (byte-sized variables the C lacks); mot_crouch .sdata2 56 B compiled vs 36 B unique (shared constants);
  mot_slit .rodata 8 vs 152 B (a 144 B table not defined in C), .sdata2 84 vs 88; sptexture .sdata 0 vs 8 B and .sbss 16 vs 8 B (C has a different variable).
- **Cleanup retries 2026-12-15 (strongest model, in `spm-decomp-cleanup` only, built with `fdiff.py --root`, builds counted by hand):** on `cleanup/work`, not on master;
  **for the main session: merge `cleanup/work` into master through `safe_push.py` when no subagent is building.**
  - Exact and value-clean (`check_values.py --root spm-decomp-cleanup`): `func_8016ccec` (`19c0467`, 3 builds), `func_8015d424` (`2f5f38c`, 3 builds;
    drops a later `void *` prototype of it from master and casts at its caller), `func_801bcc8c` npcdrv.c (`640a3df`, 2 builds).
    Round 2: `func_801b2460` npcdrv.c (`b9abae6`, 2 builds), `func_80079814` itemdrv.c (`3774fb1`, 3 builds),
    `mobj_sui_15` evt_mobj.c (`b066fa4`, 4 builds; resolve: keep both includes and master's declarations),
    `wiiDvdCheckThread` spmario.c (`d090d14`, 2 builds), `func_80063aa4` envdrv.c (`869fc6c`, 3 builds; also fixes a wrong value
    the wip had: the else branch alpha is 0xa0, not 0xff, found by check_values), `func_8015ce30` mario_status.c (`c1b9af2`, 2 builds;
    from a 98% row), `func_8016456c` mario_status.c (`b943bb8`, 1 build: the wip code unchanged is now 100% on today's base).
    `func_80157cdc` mario_status.c (`d20fa71`, 2 builds: `if (!(cond)) func_801586dc(status); return 0;` shares the return).
    `func_801cce10` npcdrv.c (`1918773`, 4 builds: no x/y/z temps, `w = v`, averages as `/ 2`; header keeps both real
    prototypes), `func_800524d0` cam_road.c (`cfdac2a`, 2 builds: `scale * (...)` as its own statement, atan2 x read into a
    local), `func_80022590` ac_crane_timing.c (`f7f1a30`, 3 builds: `inZone` read before the fabsf test;
    `if (target < 5.0f) off = 5.0f; else if ...`).
    `func_80c48188` relf_01.c (`18b845f`, 4 builds: `case 2: break;`), `func_80c45dd4` relf_01.c (`b4d28f3`, 3 builds: limits from
    `lbl_80cacf60[0]`/`[1]`), `func_8016bbf4` mario_status.c (`eaa6e50`, 5+1 builds).
    All seventeen were on `wip/` branches; those branches can go after the merge.
  - Lesson: some old "98%" wip rows are already exact on today's base (newer headers/neighbours). A 1-build re-measure of every
    remaining wip row would find these cheaply.
  - `func_8005b60c` dispdrv.c: 1 build; data-layout blocked (our .rodata has 8 extra bytes first and the three Vec3 initialisers in a
    different order, so the offsets the code uses differ). Unchanged on its wip branch.
  - Improved, not exact (own branches, from `cleanup/work`): `func_801b19e4` 99.17 -> 99.72% on `wip/func_801b19e4-cleanup` (`419165e`, 8 builds,
    cap; left: first loop's i1/e1 in r21/r20 vs r25/r24); `func_8007a2e0` 98.32 -> 98.59% on `wip/func_8007a2e0-cleanup` (`26a7546`, 6 builds;
    left: dz multiply operand order and the final store registers).
  - String-pool blocked like evt_npc.c (offset depends on stubbed functions earlier in itemdrv.c): `itemCollect` (1 build), `itemTypeNameToId`
    (2 builds, 1 wasted on an unresolved include conflict), `func_80079468` (2 builds), and probably `func_8007de50` (uses strings; not tried).
  - Merge notes for these wip code paths: itemdrv.c wip branches conflict on includes (keep master's); `func_80079468` needs the call
    `spsndSFX_vol((u32) id, (u8) vol)` with master's header.
  - `winMgrSeq`: 3 builds, 11 shapes of the early `goto end`, no change (orig `beq`+`b`, ours `bne`); unchanged on its wip branch.
  - `msgWindow_Entry`: 2 builds (1 compile + 1 score). Instruction-identical after normalizing labels but still 99.97%: the jump table
    reference (`jumptable_80405EF0` vs our own `@1089`) is the difference, a data-placement issue, not code. Unchanged on its wip branch.
  - Note: a score build here took 45 min when the main session's `report generate` ran at the same time (both finished normally).
  - `evt_door_set_dokan_descs`: 6 builds (cap; 3 lost to compile errors: master now has `func_800e0d78` and `__assert2` declared, so the
    wip's own copies at line 42 must go, and the 4 calls need `(u32)` / `(const char *)` casts). Only real difference: the original has
    0x30 bytes of unused stack (frame 0x70 vs 0x40); the wip's `char pad[0x30]` is dropped by the compiler. `volatile u8 pad[0x30]` +
    `(void) pad[0];` gives the right frame but adds one load. Unchanged on its wip branch.
  - `func_800f9b14` evt_mobj.c: 7 builds (3 lost to merge fallout: the wip's `FireBarWork` struct, `#include <wii/gx.h>` and the prototypes
    of `func_8005f82c`/`func_8005fab0` must be carried over; header keeps both real prototypes of `func_800f97f0`/`func_800f9b14`).
    Only real difference: the inner `GXColor color` and the compiler's by-value argument copy swap stack slots (0xc/0x10); 10 declaration
    shapes did not move it. Unchanged on its wip branch.
  - `spsndInit`: 4 builds (1 lost to a signed/unsigned warning in a test helper), 12 shapes of the `spsndInitAx` call; the r0/r4 swap
    between 0x8000 and 3 never moved. Unchanged on its wip branch.
  - `fadeEntry`: 2 builds; structural (ours 572 vs 539 instructions: the original keeps `entries` = wp+8 as a base and adds 0x90,
    ours folds the offsets; 3 ways of computing `entries` had no effect). Unchanged on its wip branch.
  - `func_80077240` imgdrv.c: 3 builds (1 lost: the flags are `bool`); the two `tlut != -1` arguments are read in the other order and
    3 helper shapes did not change it. Unchanged on its wip branch.
  - `func_80075554` imgdrv.c: 1 build; same tlut argument-order swap as `func_80077240` plus another register swap. Unchanged.
  - `cylinder` shadowdrv.c: 2 builds; the float-to-int temp sits at 0x8 instead of 0x10 (the original seems to keep 8 bytes of a
    removed local, like evt_door's pad); inline helpers made it worse. Resolve: header keeps both real prototypes. Unchanged.
  - `func_80092674` eff_spm_recovery.c: 2 builds; the unrolled 5-digit loop switches to a base pointer (work+0x18) in the original;
    4 loop shapes gave no change. Unchanged on its wip branch.
  - `func_80240884` ac_shake.c: 2 builds; not string-blocked (first stub in its file). Float register order in the averaging loop
    `acc = (acc + accel) * 0.5f` plus two later swaps; 4 forms (incl. `/ 2`) gave no change. Unchanged on its wip branch.
  - Not tried (use strings, with stubs before them, so probably pool-blocked): func_801984f4, pluswinChapterLevelDisp, func_801936b8,
    mobjCalcMtx, iconEntry, iconEntry2D, bgMain. Next: the 98% rows, in list order.
  - `func_80159a14` mario_status.c: 2 builds; f28-f31 assigned in another order; 6 declaration orders of the 5 floats changed
    nothing. Unchanged on its wip branch.
  - `func_8016bbf4` mario_status.c: committed (see list above; 6 builds in all: 1 on 2026-12-15, 5 on 2026-12-17).
  - 98% round 2026-12-17 (each wip built once unchanged first):
    - `npcTimerMain` npcdrv.c: 4 builds; register rotation of off/t/g in the loop (i fixed by declaring off and i last);
      declaration permutations and g/gp forms no further. Unchanged.
    - Pool/rodata blocked (1 build each, code otherwise close): `func_80195e64` (string at pool 0x22), `minuswinMain`
      (pool 0x370; besides that only `!(x < 1.0f)` / `!(x > 0.0f)` forms needed), `func_80180e2c` (2 builds; pool 0xc, plus one
      fmadds order; the wip's old `void func_80180e2c(void);` prototype must go), `func_8002eb60` (pool 0x6c),
      `func_800241d4` (rodata table at 0x18).
    - `evt_mobj_kaze` evt_mobj.c: 4 builds; one int store of the zero `delta` scheduled one slot later; 13 forms no change.
    - `func_80064014` envdrv.c: 3 builds (1 lost to a duplicate GXPosition3f32/GXTexCoord2f32 the wip re-adds: delete it);
      float-constant/loop register allocation in the 32x32 loop. Unchanged.
    - `func_80024e00` ac_timing_hold.c: 6 builds (cap; 3 failed compiles) -> 99.94% on new `wip/func_80024e00-cleanup`
      (b45d87b). Left: the spsndSFX_pit argument loads into r0 instead of r4.
    - `func_800209e0` ac_scissor.c: 5 builds -> 99.87% on new `wip/func_800209e0-cleanup` (1553062): tan block fixed by
      declaring `s` first. Left: pos2.x/pos2.z colouring in the last three stores.
    - `func_80c47f50` relf_01.c: 6 builds (cap; 2 failed compiles); one stfs scheduled after `addi r4` instead of before.
      Unchanged (98.35%). Merge note: take the wip's Relf01Entry (pos Vec3, unk_14, unk_18) and write master's
      `(Vec3 *)&e->unk_4` as `&e->pos`; func_80c48188 stays 100% with that.
    - `animSetMaterial_Texture` animdrv.c: 2 builds; whole-function register colouring plus two swaps. Unchanged.
    - `acMain` acdrv.c: 8 builds (cap; 3 failed compiles) -> 99.82% on new `wip/acMain-cleanup` (a7bf5aa). Merge: keep
      master's static `wp`, rename acMain's own WpadWork local to `wpad`. Left: float colouring in the (f32) h block and the
      alpha clamp in r0 instead of r3.
    - `func_80021570` ac_scissor.c: 2 builds; register colouring throughout; declaration orders gave 78 -> 72 lines. Unchanged.
    - `spmarioInit` spmario.c: 4 builds; modes/wide swap r30/r31 and the original uses `addi r3, rX, 0` (not `mr`) for
      `&modes[0]`; declaration orders, macro spellings and field-address forms no change. Unchanged.
    - Pool-blocked too (1 build or none): `func_801822c8` (string at pool 0x2b, earlier stub uses the pool), `pluswinMain`
      (pool 0xaa vs 0x63).
    - The 98% list is done. Waiting on cleanup/work for the main session's merge (after 49c7ee0): cfdac2a func_800524d0,
      f7f1a30 func_80022590, 18b845f func_80c48188, b4d28f3 func_80c45dd4, eaa6e50 func_8016bbf4.
  - PAUSED 2026-12-20 on request. Stop point: the 95-98% band is NOT started (no function in it tried yet). Resume at the
    first 95.00-97.99% row of notes/deferred.md, in list order; build each wip once unchanged first. cleanup/work is clean at
    eaa6e50; nothing uncommitted in spm-decomp-cleanup.
    - Tricks that worked this round: `/ 2` for `* 0.5f` (fixes fmadds/fmuls operand order), splitting a statement into its own
      line to stop fusing, `case N: break;` for a dead `b`, a doubled `x != 0 || x != 0` for a `bne`+`beq` pair, a relF float
      table entry instead of a literal (check the original's `@ha` symbol), reading a field before an `if`.
  - Order for the rest (all 99%+, no strings): evt_door_set_dokan_descs, func_800f9b14, mobj_sui_15, wiiDvdCheckThread, spsndInit,
    func_8005b60c, func_80063aa4, fadeEntry, func_80077240, func_80075554, func_80092674, cylinder. Ones with strings are likely pool-blocked.
  - `func_8015778c`: 6 builds, 14 source shapes, no gain (one f1/f2 colouring swap in the timer maths). Stays 99.85% on `wip/func_8015778c`.
  - The five evt_npc.c label-only functions cannot reach 100% by code: the string's offset in the file's pool (0x37 vs 0x17c) comes from the
    other functions still stubbed. They need the whole pool (as done for mot_slit) or the rest of the file first. 1 build spent (`evt_npc_check_3d`).
  - Trick that worked twice: put several renamed copies (`<fn>_vX`) in one build with `fdiff.py --variants <fn>_v` to rank shapes for 1 build.
- **To do later, when no other session is running:** give `build.py` and `finish.py` an optional folder setting (default `spm-decomp`; `finish.py`
  then commits to the current branch instead of requiring master), so cleanup can use the normal scripts and their build counts.
- Replay 11 (the DUP files offscreen, dispdrv, fadedrv, imgdrv, icondrv, running in the background) result: see `dolphin-test-plan.md` section 26 once written.
- Next in order: finish that fix and flip what links, then bisect door/object near-misses, `spmario_snd.c`, the DUP pass, `shadowEntry`.
- Replay 10 (#113-#116) FAILED (`dolphin-test-plan.md` section 25): `acdrv` alone fails with no near-misses in it; `search.c` cannot be hybridised (linker error). Both go on the cleanup list. `ac_target_row` and `ac_scissor` pass.

## Harness state
Phase 3 running since 2026-12-08 (harness plan: `dolphin-test-plan.md` sections 14-15).
Files finished since the last replay: 4 of 5 (#113 to #116). Replay 9 passed (section 24). Replay 8 done (exact functions pass; 7 near-misses suspect, section 23). Replay 5 passes only without imgdrv and icondrv (duplicated variables again,
section 20). Replay 4 passes only with lightdrv and envdrv; offscreen, dispdrv and
fadedrv hybrids fail because of duplicated variables (`dolphin-test-plan.md` section 19). Replay 1 passes only with every evt_door and evt_mobj near-miss left as
original assembly; replay 2 passes; replay 3 passes without `spmario_snd.c`, whose hybrid does not boot
(`dolphin-test-plan.md` sections 16-18).
m2c installed 2026-12-07 (`C:\Users\ender\m2c`, commit c632946; venv `m2c-venv` with graphviz 0.20.3) and added to
BRIEF.md. Measured after 20 functions (2026-12-08), builds / exact, before -> with m2c: small 1.9/83% -> 1.5/100%
(4 fns), medium 3.7/46% -> 2.3/86% (7), large 6.7/14% -> 5.1/62% (8). Small samples from two files; keep m2c.
Value check (2026-12-08): all fixed, 0 findings in 2,068 exact functions on master (pushed). `check_matches.py`
now includes it. Not compared: relF, and references the check reports as NOSYM (e.g. casedrv `wp`).

## Current file
- `search.c` (#116) **finished 2026-12-12** (33 batches): 60 of 76 exactly 100%; 13 near-misses on `wip/` branches
  (lowest `func_80243cac` 79.22, `func_80242d7c` 75.00, `func_80242f3c` 73.20) and 3 huge deferred (`func_802473a8` 8,880 B and 2 more).
  check_values: 0 findings. Not linkable. Plan has no row after #116: check `phase3-plan.md` / remaining-work.md for what comes next.
  Files finished since the last replay (10): 0 of 5.
- `ac_scissor.c` (#115) **finished 2026-12-12** (14 batches): 16 checked, 4 exactly 100%; 12 on `wip/` (best 99.65% `func_80021a30`,
  worst 86.34% `func_800221f8`); 2 huge deferred. check_values: 0 findings. Not linkable. Next: #116 `search.c` (76 functions, huge `func_802473a8`).
- `acdrv.c` (#114) **finished 2026-12-12** (10 batches): 18 checked, 10 exactly 100%; 8 on `wip/` (best 99.86% `acMsgDisp`,
  worst 86.41% `acEntry`); 1 huge deferred (`func_8003f934`). check_values: 0 findings. Not linkable. Next: #115 `ac_scissor.c`.
- `ac_target_row.c` (#113) **finished 2026-12-12** (8 batches): 2 of 8 exactly 100% (`func_8002411c`, `func_8002443c`); 6 on `wip/`
  (best 99.96% `func_80023d04`, worst 55.57% `func_8002412c`). check_values: 0 findings. Not linkable. Next: #114 `acdrv.c` (huge `func_8003f934`).
- `ac_shake.c` (#112) **finished 2026-12-12** (6 batches): 3 of 6 exactly 100% (`func_802413fc`, `func_80240ef4`, `func_802406a0`);
  `func_802412d0` 92.19, `func_80240f3c` 79.46, `func_80240884` 99.28 on `wip/`. check_values: 0 findings. Not linkable.
  Replay 9 passed (`dolphin-test-plan.md` section 24). Next: #113 `ac_target_row.c`.
- `ac_signal_timing.c` (#111) **finished 2026-12-12** (4 batches): 2 of 4 exactly 100% (`func_8002309c`, `func_80022e6c`);
  `func_80022b34` 85.61 and `func_800230ac` 82.72 on `wip/`. check_values: 0 findings. Not linkable. Next: #112 `ac_shake.c`.
- `ac_timing_button.c` (#110) **finished 2026-12-12** (3 batches): 1 of 3 exactly 100% (`func_80024b00`); `func_80024b10` 92.18
  and `func_800244e8` 97.76 on `wip/`. check_values: 0 findings. Not linkable. Next: #111 `ac_signal_timing.c`.
- `ac_shake_timing.c` (#109) **finished 2026-12-12** (4 batches): 1 of 4 exactly 100% (`func_8001df28`); `func_8001da88` 68.26,
  `func_8001df38` 82.15, `func_8001db20` 69.16 on `wip/`. check_values: 0 findings. Not linkable. Next: #110 `ac_timing_button.c`.
- `evt_search.c` (#108) **finished 2026-12-12** (4 batches): 4 of 6 exactly 100%; `func_8024a6a8` 78.08 and `func_8024a7c4` 86.12
  on `wip/`. check_values: 0 findings. Not linkable. Next: #109 `ac_shake_timing.c`.
- `ac_crane_timing.c` (#107) **finished 2026-12-12** (4 batches): 1 of 4 exactly 100% (`func_80022984`);
  `func_80022510` 70.62, `func_80022994` 88.38, `func_80022590` 98.77 on `wip/`. check_values: 0 findings. Not linkable.
  Replay 8 done (see `dolphin-test-plan.md` section 23). Next: #108 `evt_search.c`.
- `ac_timing_hold.c` (#106) **finished 2026-12-12** (4 batches): 1 of 4 exactly 100% (`func_8002506c`);
  `func_80024da4` 81.30, `func_8002507c` 94.31, `func_80024e00` 98.03 on `wip/`. check_values: 0 findings. Not linkable.
  Next: #107 `ac_crane_timing.c`; the file after it makes 5, so replay 8 follows.
- `ac_pendulum_crane_timing.c` (#105) **finished 2026-12-12** (4 batches): 2 of 4 exactly 100% (`func_8001e5e0`, `func_8001e36c`);
  `func_8001e308` 82.60 and `func_8001e5f0` 96.98 on `wip/`. check_values: 0 findings. Not linkable. Next: #106 `ac_timing_hold.c`.
- `eff_sub.c` (#104) **finished 2026-12-12** (14 batches): 31 checked, 16 exactly 100%; 15 on `wip/` (best 99.73%,
  worst 62.41% `func_8005f1a8`); 2 huge deferred (`func_8005c47c` and one more). check_values: 0 findings. Not linkable.
  Next: #105 `ac_pendulum_crane_timing.c`.
- `framedrv.c` (#103) **finished 2026-12-12** (24 batches): 27 checked, 5 exactly 100% (`frameReInit`, `func_80068e34`,
  `frameInit`, `func_800682d8`, `frameMain`); 22 on `wip/` (best 99.12%, worst 46.42% `func_80069420`); 1 huge deferred.
  check_values: 0 findings. Not linkable. Next: #104 `eff_sub.c` (huge `func_8005c47c`).
- `shadowdrv.c` (#102) **finished 2026-12-09**: 44 checked, 33 exactly 100%; 11 on `wip/` (`shadowCharShadowInit`
  is inlined into `shadowInit`, see `deferred.md`). Not linkable. Replay 7 done (`shadowEntry` is a wrong near-miss, see `dolphin-test-plan.md`). Next: #103 `framedrv.c`.
- `effdrv.c` (#101) **finished 2026-12-08**: 34 checked, 31 exactly 100%; on `wip/`: `effEntryType` 98.43,
  `func_80061a34` 97.50, `func_80061eb8` 94.68; huge one deferred. Not linkable. Next: #102 in `phase3-plan.md`.
- `eff_spm_recovery.c` (#100) **finished 2026-12-08**: 16 checked, 12 exactly 100%; on `wip/`: `func_8009192c` 99.99,
  `func_80091be0` 99.98, `func_80092674` 99.08, `func_80091dc4` 94.95. Not linkable. Next: #101 `effdrv.c`.
- `eff_pure_heart.c` (#99) **finished 2026-12-08**: 16 checked, 15 exactly 100%; `func_80094e44` 99.80 on `wip/`;
  huge one deferred. Not linkable. Next: #100 `eff_spm_recovery.c`.
- `bgdrv.c` (#98) **finished 2026-12-08**: 15 checked, 10 exactly 100%; on `wip/`: `bgMain` 99.19,
  `func_8004e608` 99.02, `func_8004e10c` 97.34, `func_8004e4b0` 96.16, `func_8004f5f0` 94.52; huge one deferred.
  Not linkable. Next: #99 `eff_pure_heart.c`.
- `extdrv.c` (#97) **finished 2026-12-08**: 13 of 14 exactly 100%; `extLoadTexture` 93.22 on `wip/`. Not
  linkable. Replay 6 passed. Next: #98 `bgdrv.c`.
- `eff_spm_get.c` (#96) **finished 2026-12-08**: 7 checked, 4 exactly 100%; on `wip/`: `func_80094020` 97.16,
  `func_80094274` 92.45, `func_80093c34` 84.60. Not linkable. Next: #97 `extdrv.c`; replay due after it.
- `eff_score.c` (#95) **finished 2026-12-08**: 3 checked, 2 exactly 100%; `func_800d17c8` 99.14 on `wip/`. Not
  linkable. Next: #96 in `phase3-plan.md`.
- `eff_map_water.c` (#94) **finished 2026-12-08**: 4 of 4 exactly 100% (merged eight byte symbols at 0x805AE880 into
  two 4-byte ones); linking failed (kept `NonMatching`). Next: #95 `eff_score.c`.
- `eff_map_bubble.c` (#93) **finished 2026-12-08**: 4 checked, 2 exactly 100%; on `wip/`: `func_80096948` 99.63,
  `func_80096714` 98.33 (likely just an unused first parameter). Not linkable. Next: #94 `eff_map_water.c`.
- `eff_cheri_shell.c` (#92) **finished 2026-12-08**: 5 of 5 exactly 100%; linking failed (kept `NonMatching`).
  Replay 5 done. Next: #93 `eff_map_bubble.c`.
- `eff_spm_use.c` (#91) **finished 2026-12-08**: 3 of 3 exactly 100%; linking failed (kept `NonMatching`).
  Next: #92 `eff_cheri_shell.c`; replay due after it.
- `eff_zunbaba.c` (#90) **finished 2026-12-08**: 3 checked, 2 exactly 100%; `func_800930d4` 94.40 on `wip/`. Not
  linkable. Next: #91 `eff_spm_use.c`.
- `icondrv.c` (#89) **finished 2026-12-08**: 25 checked, 19 exactly 100%; on `wip/`: `func_80074fe8` 99.95,
  `iconEntry2D` 99.82, `iconEntry` 99.58, `iconNumberDispGx` 92.48, `iconGetTexObj` 88.23; `iconGX` huge. Not
  linkable. Next: #90 `eff_zunbaba.c`.
- `imgdrv.c` (#88) **finished 2026-12-08**: 18 checked, 15 exactly 100%; on `wip/`: `func_80077240` 99.95,
  `func_80075554` 99.88; `func_80075b40` huge. Not linkable. Next: #89 `icondrv.c`.
- `fadedrv.c` (#87) **finished 2026-12-08**: 18 checked, 16 exactly 100%; `fadeEntry` 99.58 on `wip/`; `fadeMain`
  huge. Not linkable. Replay 4 done. Next: #88 `imgdrv.c`.
- `envdrv.c` (#86) **finished 2026-12-08**: 16 checked, 11 exactly 100%; on `wip/`: `func_80063aa4` 99.98,
  `func_800646d8` 99.87, `func_80064a68` 99.44, `envMain` 98.61, `func_80064014` 98.24. Not linkable.
  Next: #87 `fadedrv.c`; replay due after it.
- `dispdrv.c` (#85) **finished 2026-12-08**: 17 checked, 14 exactly 100%; on `wip/`: `func_8005b60c` 99.22,
  `func_8005bd04` 89.87, `func_8005bf08` 89.29. Not linkable. Next: #86 `envdrv.c`.
- `offscreen.c` (#84) **finished 2026-12-08**: 15 checked, 13 exactly 100%; on `wip/`: `offscreenNameToId` 99.95,
  `offscreenEntry` 98.89. Not linkable. Next: #85 `dispdrv.c`.
- `lightdrv.c` (#83) **finished 2026-12-08**: 11 checked, 8 exactly 100%; on `wip/`: `lightGetNearObj` 99.08,
  `lightInit` 97.94, `lightEntry` 90.45. Not linkable. Next: #84 `offscreen.c`.
- `spmario_snd.c` (#82) **finished 2026-12-08** (45 batches): 86 checked, 71 exactly 100%; 12 on `wip/` (closest
  `spsndInit` 99.85, `func_802388f4` 99.73; `func_8023ce20`/`func_8023cfe8` both 98.61, retry together), 3 huge. Not
  linkable. Next: #83 `lightdrv.c`.
- `seq_load_sub.c` (#81) **finished 2026-12-08**: 6 checked, 3 exactly 100%; `func_8017e320` 99.78 on `wip/`;
  `loadMain` and `func_8017e880` huge. Next: #82 `spmario_snd.c`. (`build.py` hit a transient OSError writing
  `attempts.json` twice today; a rerun worked both times.)
- `gxsub.c` (#80) **finished 2026-12-08**: 17 checked, 16 exactly 100%; `gxsubDrawQuadGradient` 89.03 on `wip/`. Not
  linkable (one short). Next: #81 `seq_load_sub.c`. A subagent once left uncommitted edits (it ran an old temp script);
  saved on `wip/leftover-20261208`, nothing to reuse there.
- `evt_snd.c` (#79) **finished 2026-12-08**: 54 checked, 53 exactly 100%; `evt_snd_get_bgm_wait_time` 98.44 on `wip/`.
  Not linkable (one short). Next: #80 `gxsub.c`.
- `homebuttondrv.c` (#78) **finished 2026-12-08**: 10 checked, 8 exactly 100% (incl. `homebuttonDisp` 1,724 B);
  `homebuttonDumpEfb` 99.00 on `wip/`; `homebuttonMain` huge. Next: #79 `evt_snd.c`.
- `seq_gameover.c` (#77) **finished 2026-12-08**: 3 of 3 exactly 100%, linking failed the checksums (reverted, not
  investigated; same as `seq_load.c`). Next: #78 `homebuttondrv.c`.
- `seq_load.c` (#76) **finished 2026-12-08**: 4 of 4 exactly 100%, but linking it failed both checksums (flip reverted;
  cause not investigated). Next: #77 `seq_gameover.c`.
- `evt_nand.c` (#75) **finished and linked 2026-12-08**: 12 of 12 exactly 100%, both checksums OK. Next: #76
  `seq_load.c`.
- `spmario.c` (#74) **finished 2026-12-08**: 12 checked, 10 exactly 100%; `wiiDvdCheckThread` 99.96 and `spmarioInit`
  98.69 on `wip/`. Not linkable. Next: #75 `evt_nand.c`.
- `seq_logo.c` (#73) **finished 2026-12-08**: 3 of 4 exactly 100%; `seq_logoDisp` huge, deferred. Next: #74 `spmario.c`.
- `seq_mapchange.c` (#72) **finished 2026-12-08**: `seq_mapChangeExit` exact; `_unload` 99.98 on `wip/` (string-pool
  offset, retry after `seq_mapChangeMain`, which is huge). Next: #73 `seq_logo.c`.
- `seq_game.c` (#70) **finished 2026-12-08**: 7 checked, 3 exactly 100%, 4 on `wip/` (97.7-99.5). Not linkable.
  `wpadmgr.c` (#71): only a huge function, deferred. Next: #72 `seq_mapchange.c`.
- `evt_mobj.c` (#69) **finished 2026-12-08**: 68 checked, 55 exactly 100%, 11 on `wip/` (lowest
  `mobj_blk_decideItem` 84.34); 2 huge (`mobj_blk`, `evt_mobj_blk`). Not linkable. Next: #70 `seq_game.c`.
- `cam_road.c` (#68) **finished 2026-12-08**: 19 checked, 11 exactly 100%; `func_80052158` 99.05, `func_800524d0`
  98.80, `func_80053d1c` 98.26 on `wip/`; 5 huge. Not linkable. Next: #69 `evt_mobj.c`.
- `evt_door.c` (#67) **finished 2026-12-08**: 55 checked, 35 exactly 100% (5 of the last 6 large ones, first with
  m2c drafts); `func_800e3b60` 96.72 and others on `wip/`; `func_800e47a8` huge. Not linkable. Next: #68 `cam_road.c`.
- `npcdrv.c` (#26) **finished 2026-11-28** (all 145 batches). `check_matches.py --unit`: 254 checked, 134 exactly 100%, 120 not
  (24 huge deferred + 96 on `wip/<function>` branches). Master builds, both checksums OK, pushed. Not linkable.
  Two logged "yes" were later moved off master: `func_801adda4` (99.99%, string-pool shift from later code) and
  `func_801cccdc` (0% after `func_801cc8d0` was decompiled; likely inlined now). land.py now re-checks the whole unit.
  Closest retries: `func_801bcc8c` 99.93, `npcTryCatchCard` 99.90, `npcTimerDisp` 99.87, `func_801b19e4` 99.17 (registers only).
  All 7 `npcUpdateSetupFile*` missed (28-98%): retry together. Broken (do not build) wip: `npcDispSub`, `func_801c4afc`,
  `npcDelete-2`, `npcUpdateSetupFile2To3` (fixed source never built), `func_801c99b0`, `func_801c018c`, `func_801c01c0`, `func_801ca198`.
- `itemdrv.c` (#43) **finished 2026-11-28** (33 batches): 40 checked, 17 exactly 100%, 23 not (2 huge + 21 on `wip/`).
  Closest: `func_80079814` 99.92, `func_8007d1f4` 99.93, `itemCollect` 99.63, `func_8007d684` 99.31. Not linkable.
- `hud.c` (#46) **finished 2026-11-28** (9 batches): 23 checked, 17 exactly 100%, 6 not (2 huge + 4 on `wip/`:
  `hudMain-2` 99.83, `hudReInit` 99.49 (r30/r31 swap only), `hudUpdateStats` 94.87, `func_8019af88` 89.36). Not linkable.
- `winmgr.c` **finished 2026-11-28** (9 batches): 20 checked, 13 exactly 100%, 7 not (3 huge + 4 on `wip/`:
  `winMgrSeq` 99.42 (entry branch beq+b vs bne only), `func_8003e5e0` 93.46, `winMgrDisp` 87.72, `func_8003e954` 78.82).
- `charpixlitemwin.c` **finished 2026-11-28** (10 batches): 33 checked, 20 exactly 100%, 13 not (4 huge + 9 on `wip/`).
  Closest: `func_801984f4` 99.55 (pool/labels only), `initItemTab` 98.80, `func_80195e64` 98.70, `func_80198294` 98.33.
- `msgdrv.c` **finished 2026-11-28** (23 batches): 32 checked, 11 exactly 100%, 21 not (3 huge + 18 on `wip/`).
  Many near-misses differ only in string-pool offsets because the file's strings are shared with functions still stubbed
  (`msgWindow_Entry` 99.97, `msgSearchNoFallback` 98.92, `msgGetCommand` 98.75, `msgWindow_Clear_Main` 97.49, `msgLoad`
  97.19, `msgSearch` 97.13, `msgSetStayPose`/`msgSetTalkPose` 95.10, `msgWindow_Continue` 95.92): retry them together
  once more of msgdrv exists. Lowest: `selectWindow_Disp` 56.26.
- `pausewin.c` **finished 2026-12-03** (51 batches): `check_matches.py --unit`: 104 checked, 53 exactly 100%, 51 not
  (31 of ours exact this run incl. `pausewinMain`, `pausewinUpdate`; the rest on `wip/` or stubs). Not linkable.
  Large ones mostly missed: `pluswinMain` 98.11, `minuswinMain` 98.96, `pluswinCardsWinOpen` 97.38, `pausewinDisp` 86.85.
  Ten at 99.90-99.99% (likely string-pool shifts; retry together): `pausewinMsgBoxMain`, `pluswinCloseFromSubmenu`,
  `evt_pluswin_get_return_pipe_msg`, `pausewinSetMessage`, `pluswinClose`, `pausewinNumberToString`, `func_8018cf18`,
  `func_801901b0`, `func_80191ac0`, `pluswinCloseChapters`. The four `func_8018c7dc/c85c/c8dc/c95c` all 86.25% (same
  difference). Broken (do not build) wip: `func_80191128`, `pausewinMsgBoxDisp`. Batch 38 subagent stalled; its edits
  are on `wip/leftover-20261203-func_80192a98` (the retry is on `wip/func_80192a98`, 88.98%).
- `sptexture.c` (#51) **finished 2026-12-06** (3 batches): 5 of 5 exactly 100%. Linking it failed both checksums
  (flip reverted, e48df6b): its split has only extab/extabindex/.text, its data stays in dtk auto units, so C's own
  `wp` (C: uninitialised .sbss; original `lbl_805ae110` is initialised .sdata) and `dummyTexImage` (original
  `lbl_805ae960`) are added twice. Needs a data split (`.sdata`/`.sbss` ranges for sptexture.c in splits.txt) before it
  can link; not done (rule: no work just to make a file linkable). `hybrid_check.py --root spm-decomp` found this.
  Also fixed `sptexture.h` (missing `#include <wii/gx.h>`).
- `treasuremap.c` (#52) **finished 2026-12-06** (4 batches): 1 of 4 exactly 100% (`func_8019c33c`). On `wip/`:
  `func_8019c01c` 95.85, `func_8019c234` 94.23, `func_8019beb4` (landed at 100%, re-check 99.41% after the later
  functions; moved off master with to_wip). Not linkable.
- `levelupwindow.c` (#53) **finished 2026-12-06** (6 batches): 3 of 7 exactly 100% (`func_80180cd0`, `func_801818e8`,
  `func_80181248` 1,392 B). On `wip/`: `func_80180cf0` 99.87 (good-enough stop), `func_80180e2c` 98.62,
  `func_801817b8` 97.37, `func_80180f6c` 96.11. Not linkable.
- `charmwindow.c` (#54) **finished 2026-12-06** (8 batches): 5 of 10 exactly 100% (incl. `func_80182704` 880 B). On
  `wip/`: `func_80181c00` 99.73 (good-enough stop), `func_801822c8` 98.76, `func_8018261c` 97.00, `func_80181d28`
  95.22, `func_80181934` 92.12. Not linkable. (A check right after a give-up can read the wip build's stale
  report.json; rebuild master before trusting `check_matches`.)
- `nameent.c` (#55) **finished 2026-12-06** (3 batches): 3 of 5 exactly 100%. `func_8018385c` 97.48 on `wip/`;
  `func_80182cc8` (2,964 B) huge, deferred. Not linkable.
- `evt_msg.c` (#56) **finished 2026-12-06** (11 batches): 13 of 18 exactly 100%. On `wip/`: `_evt_msg_print` 97.41
  (2,004 B), `evt_msg_print_insert` 95.68, `evt_msg_print_add_insert` 85.62 (retry these two together). Huge,
  deferred: `evtMsgFmtStr`, `evtMsgFmtInt`. Not linkable.
- `fontmgr.c` (#57) **finished 2026-12-06** (23 batches): 16 of 34 exactly 100% (incl. `JUTFontSetup` 1,048 B,
  `JUTFont_DrawStart` 680 B, `fontmgrInit`). 17 on `wip/`, closest: `FontDrawColorIDX` 99.21 (good-enough stop),
  `JUTFont_CodeToGlyph` 96.01, `FontGetMessageWidthLine` 93.29, `FontDrawStringMtx` 92.30. The colour/draw-start family
  missed together (`FontDrawColor` 38.15, `FontDrawColor_` 79.29, `FontDrawStart_alpha` 57.83, `FontDrawStart`
  72.55, `HSV2RGB` 65.36): retry as a group. Lowest `_JUTFont_DrawPos` 51.50 (gave up after 6 of 8). Huge, deferred:
  `FontDrawMessage`. Broken (does not build) wip: `func_801a2ec4`. Not linkable.
- `casedrv.c` (#58) **finished 2026-12-06** (7 batches): 13 checked, 11 exactly 100% (incl. `func_80059268` 884 B,
  `caseEntry` 800 B). `caseDelete` 98.92 on `wip/` (good-enough stop); `caseMain` huge, deferred. Not linkable.
- `mobjdrv.c` (#59) **finished 2026-12-06** (33 batches): 49 checked, 25 exactly 100% (incl. `func_80029c34` 540 B,
  `mobjCalcMtx2`, `mobjHitOn/Off`). 22 on `wip/`; closest: `mobjCalcMtx` 99.97, `func_8002e4c8` 99.90, `mobjDelete`
  99.60, `func_8002d720`/`func_8002d7d8` both 99.57 (same size, likely same difference: retry together),
  `func_800297c0` 98.70, `func_8002eb60` 98.59. Large ones mostly 84-97%. Lowest `func_8002a03c` 63.28.
  Huge, deferred: `mobjMain`, `mobjHitEntry`. Not linkable.
- `setup_data.c` (#60) **finished 2026-12-06** (stub created, 2 batches): `setupReadItemInfo` exactly 100%;
  `setupSpawnItems` 99.55 on `wip/` (good-enough stop). Not linkable (one function short).
- `map_data.c` (#61) **finished 2026-12-06** (stub created, 2 batches): 0 of 2 exact; both good-enough stops on `wip/`:
  `mapDataPtr` 99.00 (r29/r30 swap in search loop), `mapDataEvtPtr` 99.17 (retry the pair together). Not linkable.
- `parse.c` (#62) **finished 2026-12-06** (stub created, 5 batches): 4 of 7 exactly 100%. Good-enough stops on `wip/`:
  `parseGet1Next` 99.71 (`wip/parseGet1Next-2`), `parsePush` 99.68, `getTag` 99.55. Close to linkable: retry these three
  first in the cleanup pass.
- `cam_shift.c` (#63) **finished 2026-12-06** (stub created, 3 batches): 2 of 4 exactly 100%. On `wip/`:
  `func_80054784` 92.86 (28 B, one instruction off), `func_80054080` 84.23 (1,796 B, gave up after 6 of 8). Not linkable.
- `himo.c` (#64) **finished 2026-12-06** (stub created, 2 batches): 0 of 2 exact. On `wip/`: `func_801a5834` 94.06
  (1,432 B, 8 builds), `func_801a5418` 85.49 (1,052 B). Not linkable.
- `evt_cam.c` (#65) **finished 2026-12-06** (stub created, 14 batches): 18 of 21 exactly 100% (incl.
  `evt_cam_look_at_door` 548 B, `func_800e02bc` 372 B). On `wip/`: `evt_cam3d_evt_zoom_in` 99.84 (good-enough stop),
  `func_800e0a84` 97.42, `func_800e07bc` 82.55. Not linkable (three short).
- `evt_hit.c` (#66) **finished 2026-12-06** (stub created, 14 batches): 14 of 16 exactly 100% (incl. `func_800ebd74`
  1,364 B, `func_800eb8bc` 1,208 B, `func_800eaed0` 652 B). On `wip/`: `func_800eadec` 98.74 (good-enough stop),
  `func_800eb15c` 91.75 (764 B). Not linkable (two short).
- Phase 3 **resumed 2026-12-06** (user's request) at #51 `sptexture.c`, with the Dolphin test still open: the user is
  to boot `original`, `sanity` and build 4 (new smaller relF.bin), see `dolphin-test-plan.md` section 8. Two "exact"
  master functions hold a wrong float constant (objdiff misses pool values): `pausewinUpdate` 0.0f vs 1.0f,
  `pluswinCursorDisp` zero vector {0,0,0} vs {0,0,1}; listed under cleanup retries in `deferred.md`.
- Dolphin test: plan in `notes/dolphin-test-plan.md`. Lesson for every hybrid: run `hybrid_check.py`, build with
  `hybrid.py --share-data`, and copy main.dol AND relF.bin (`test_build.py` writes both). Worktree `spm-decomp-test` (local branch `test/dolphin`, never push,
  never merge into master). Scripts: `notes/tools/test_build.py`, `wip_import.py`, `hybrid.py`. Sanity build OK
  (checksums OK): `spm-decomp-test/build/dolphin/sanity/main.dol`. Hybrid pausewin build linked 2026-12-03:
  `spm-decomp-test/build/dolphin/nonmatching/main.dol` (63 functions from C incl. the ten 99.9x near-misses, 41 stubs
  as original asm, 0 fallbacks). binutils 2.42-1 in `spm-decomp-test/build/binutils` (user-approved; zip sha256
  1b99ed35ac97eb3664fdf532b7b54678abb62720b7150a938034d59a588cb865, no upstream hash published). Test branch also sets
  `--defsym VERSION_EU0=1` (GNU as 2.42 rejects it without a value). The worktree was made with devkitPro git
  (`/home/...` links); repaired with Windows git `worktree repair`. pausewin batches 44-51 were all landed before the
  test setup (queue: "all batches logged"). `hybrid/*.s` is original game assembly: locally ignored, never commit.
- `mario_status.c` (#24) finished 2026-11-26: 156 of 212 exactly 100%; not linkable.

## Script enforcement (since 2026-11-27, user-approved)
- `build.py` (caps, counts in `notes/phase3-queue/attempts.json`, one function at a time), `finish.py` (measures the official %,
  100% to master, else pushed `wip/<function>`), `land.py` (coordinator: re-check with check_matches, `safe_push.py`, log the
  measured % and real count), `to_wip.py`. Subagents never push, log or stop processes.
- 71 non-exact functions taken off master to `wip/<name>` (or `wip/<name>-master`); master now holds only exact matches
  of ours. 8 non-exact functions not from our work (upstream: `_hitEnt`, 7 in relF `dan`) left on master.
- Test on npcdrv batch 1 (10 tiny): caps counted (2-3 builds each), all 10 measured 100%, safe push OK, rows logged. Found:
  the subagent edited all 10 at once and finish.py committed them under one name; land.py refused (guard worked), records
  repaired by hand. Fixed: build.py and finish.py now refuse while another function's stub is removed but unfinished.
  Also finish.py refuses after a failed compile while builds are left (batches 2 and 5 gave up after one).
- Later fixes: finish.py refuses an early finish while builds are left (`--give-up` is logged); to_wip.py now finds a
  function's end by brace counting (it once removed the next function after a one-line one; reverted, fixed).
- Since 2026-11-28 (user-approved): `.claude/settings.local.json` (gitignored) denies bare/`-`/`-I -`/`-c`/`<` Python
  (also python3, py, .exe and full paths), taskkill/kill/pkill/killall/Stop-Process, and direct ninja, for everyone.
  Tested: all 16 blocked forms refused; build.py, check_matches.py, land.py, safe_push.py still work. Rules must start
  with a literal word (a leading `*` did not match). `stop_proc.py` is the only way to stop a process (coordinator only;
  never a shell; run `--mark` at run start); it refused a Claude shell in a test.
- finish.py measures the official % first and refuses a non-100% finish while builds are left (`--give-up` logged).
  It still saves the last edit even if that does not build.
- Known limit: the official % can read 100% with a wrong float constant (pool values compared by label only); batch 7
  caught `npcFinishFlipInstant` 1.0f vs 270.0f itself. Linking (checksums) is the final proof.

## Next files, in plan order
`npcdrv.c` (#26, reuse `origin/wip/npcDelete`), `itemdrv.c` (#43, reuse `origin/wip/itemEntry`), `hud.c` (#46,
reuse `origin/wip/hudMain`), `winmgr.c`, `charpixlitemwin.c`, `msgdrv.c`, `pausewin.c`, #51-#66 all done; next is #67 `evt_door.c` (NonStarted; `phase3_queue.py make --stub` creates the stub and flips configure.py).
Skip rows marked ANTIGRAVITY. **Reserved for Antigravity** (do not work): `evt_sub, evt_paper, evt_ext, evt_ac,
evt_offscreen, evt_seq, evt_bg, evt_fade, evt_case, evt_img, evt_env, evt_eff, evt_frame, evt_item, item_event_data,
evt_shop` (plan #27-42, 260 functions).

## Linked files (3)
`evt_guide.c`, `evt_pouch.c`, `evt_nand.c`.

## ANTIGRAVITY READY 2026-11-25 16:38
- Merge #4 done (master 87f0a51, both checksums OK, pushed); `ag/work` = master, pushed; queue refilled with 260 functions
  (266 unticked with the older leftovers). The one-off WIP commit was not needed (user confirmed it had finished).
- 36 new "Decompile" claims: 31 exactly 100%. 5 (99.90-99.99%, string-offset differences) are stubs on master; code on
  `wip/ag-labelonly-20261125`; listed in `deferred.md`. `evt_npc_flip`, `func_80108cc0` stay stubbed (merge #3).
- `evt_npc_get_hp` / `get_max_hp` now show 99.96% (string order shifted by the new code; kept). Same cause expected above.

## Deferred (full list: `notes/deferred.md`)
Huge: `func_80138b38` (mario_hit, WIP 98.97%), `evt_npc_walk_to`, `func_8010ac50`; later huge ones are added by the queue script.
Older near-misses: rows below 100% in `archive/phase3-results.md` and `phase2-results.md`.

## Leftovers (harmless, keep)
- spm-decomp branch `wip/leftover-20261125`: unfinished edits to mario_hit.c / mario_motion.c found uncommitted today.
- `wip/mot_jabara-partial`. Old idle `python -` processes from 11/18-20 cannot be attributed: do not stop them.
- A stuck `cat.exe` (PID 38036, started 2026-11-25 16:46 by a subagent shell) is still open; stopping it was denied to the
  subagent, so it is left for the user. It does not block builds.
- `CLAUDE.md` and `.claude/agents/decomp-matcher.md` (restructured 2026-11-25) are uncommitted until the user has seen them.

## Blockers
**2026-12-17:** (1) `cleanup/work` merged into master via safe_push (12 exact functions, check_matches 12/12 exact, both checksums OK; cleanup/work then updated from master). (2) `func_80c46d94`/`func_80c48734` did not compile because master's relf_01.c declared `effSetName`, `effNameToPtr`, `spsndSFXOn` locally with other types than the real headers; fixed by including `spm/effdrv.h` and `spm/spmario_snd.h` (all 35 exact still exact). (3) **`notes/tools/remeasure.py`** (no AI): re-measures every `wip/` branch on today's master in a scratch worktree `C:\Users\ender\SPM_remeasure\wt` (own build, nobody else uses it); resumable (`notes/remeasure.json`), table in `notes/remeasure.md`; `--land` lands exact+value-clean ones with `finish.py --retry` (note 'exact on re-measure'). Running in the background (log `C:\Users\ender\SPM_remeasure\run1.log`). (4) relF: stubs `relf_02.c` (704 functions) and `relf_03.c` (217) created and pushed; queues of relf_01/02/03 reordered by symbol ADDRESS. relf_00 5/5 exact, relf_04 2/3. (5) `notes/large-plan.md`, a Tier 0 variant search and the harness coverage check did NOT exist in the repo (no notes, no scripts); started after the re-measure table is ready.

**relf_01 (2026-12-16): all 49 batches done, 35 of 53 exact (measured, check_values 0 findings), pushed.** Matched in address order with subagents. The 19 earlier near-misses were re-measured with the new `finish.py --retry` (no attempt used; exact -> master, else edit removed): only func_80c48390 and func_80c48654 became exact, so the misses are real code differences, not pool order. 18 left, all on wip/ branches: func_80c45c78 96.38, c45dd4 98.12, c46148 89.88, c461ec 87.67, c46298 99.61, c46554 99.87, c46d94 (does not build when retried), c47098 99.94, c47310 99.85, c474dc 97.10, c47530 90.55, c475b4 88.00, c47808 92.12, c47f50 98.35, c48188 98.97, c486bc 93.33, c486f8 93.33, c48734 (does not build when retried). Link relf_01 only when all 53 are exact. Next: cleanup retries (at most a quarter of each window) on these, then relf_04 (1 near-miss), then relf_00/02/03 data and queues.

**relF data blocker RESOLVED (2026-12-15):** relf_01's `.data`/`.rodata` were already split ranges; the value check just refused an extern label that names the same label as the original. `hybrid_check.py` now accepts a same-label extern into a unit's own split data (the original bytes are linked, so same label = same data). `func_80c45bdc` (cherry-picked from wip 8c0024a) is exact on master; relf_01 now 11 of 53 exact, check_values 0 findings, both checksums OK, pushed. Applies to every relF unit. `Agent(decomp-matcher)` allow rule added to `.claude/settings.local.json`. relf_01 continues in address order (next batch 4/49: func_80c45d3c). After each batch, rebuild the earlier wip near-misses and log any that became exact.

None. (2026-12-08: `shadowCharShadowInit` got inlined into the matched `shadowInit`; three ways of stopping it failed, so it moved to `wip/shadowCharShadowInit` and `shadowInit` is exact again.)

Earlier, resolved: (2026-12-08: five `fadedrv.c` stubs used old names, which `land.py` took for 0% functions; renamed.) (2026-12-08: `python` hit the Microsoft Store placeholder; the user turned the app execution aliases off.)

(Earlier, resolved 2026-12-08: same-named functions fixed with `check_matches.py --in <file>`.) (The 2026-12-02 GitHub push blocker is fixed: Git Credential Manager is configured; pausewin batch 1 landed.)
