# Session C progress notes (own file; shared claims stay in resume.md)

## 2026-12-22 status
- Landed on master: _unload (seq_mapchange.c), makeDisplayList, func_8002e4c8, func_8016a198, func_801581a4, func_8014a2bc, func_80135708.
- Near-misses (wip branches on origin, rows in boot-path 15.8):
  - seq_mapChangeMain `wip/seq_mapChangeMain` 99.11% LOGIC (not hand-reviewed): locals' registers, case 14/15 tail, one lfs.
  - seq_gameInit `wip/seq_gameInit-2` 99.39% REG_ONLY. Take this version, not the helper branches' copy.
  - seqGamePreloadScriptsSpawnedNpcs `-2` 99.46%, seqGameReadConnectedMapNames `-2` 98.14%, seqGamePreloadConnectedMaps `-2` 99.05% (REG_ONLY).
  - mapSetFog, mapSearchAnmObj, mapSearchDmdMaterial, mapReset, mapSetTextureMatrix, mapSetMaterialFogMapObj (`-2` branches).
- Techniques: pool-order helper (CLAUDE.md), explicit `__assert2` text, `(s32) ptr == -1` for file results, function-pointer cast to avoid bool masking or struct-by-value copy.
- func_8018385c (nameent, 1,876 B): `wip/func_8018385c-3` 98.17%, LOGIC by classifier. Fixed: pool offsets (helper nameent_c_string_order, remove with func_80182cc8), loop step. Remaining: the two 4-byte colours (top/bot) sit in swapped stack slots (declaration order and hoisting both tried), one extra add/li pair, commuted fmuls (accepted by classifier). Not usable yet.
- Next: func_80182cc8 (2,964 B, no wip), then priority-1 functions not in 15.8 or claimed, smallest first.
- FontDrawCode / FontDrawCodeMtx (fontmgr.c): `wip/FontDrawCode-2` holds both, 91.04% / 91.08% (was 84.7 / 79.55). Field-by-field colour copies (`fontColor.r = ...`, `GXColor c2 = saved`) are what the original does; the remaining difference is the stack slots of the colour temporaries (c at 0xc, copy 0x10, c2 0x14, saved 0x18 in the original) and saved-register numbering. Declaration order of c/c2/saved tried 3 ways. Not usable.
- Session D's 12 file-select event-script helpers (`func_800d45dc` in evt_sub.c; `func_80241408`..`func_80241804` in evt_nand.c): already on master and exact. `check_matches.py --unit evt_nand.c`: 12 checked, 0 below 100%; `check_values.py --unit evt_nand.c`: 12 exact, 0 findings; `func_800d45dc` is not in the list of non-exact functions of evt_sub.c. Nothing to do. (evt_nand.c itself is still not linked, see its header.)
- CLASSIFIER BUG for session A: `classify_diff.py` reports "msgDispKeyWait missing in ours" although `.fn msgDispKeyWait, global` is in the scratch `msgdrv.ours.s` (the next function there is `msgDispKeyWait_render`). Probably `functions()` mis-parses a unit with two `.fn` names sharing a prefix or the `.endfn` pairing. So the 15.8 row for `msgDispKeyWait` is a hand review only.
- `check_values.py --unit msgdrv.c`: 17 exact functions, 0 findings. `msgDispKeyWait` is not exact, so it is not covered by that tool.
- fairyEntry: `wip/fairyEntry-2`, 56.60% (old wip re-applied on the new FairyEntry header; the original walks `entry += 0xd0` through a pointer where ours indexes; the old "register numbering only" label was wrong). Not usable.
- dispProc: `wip/dispProc-2`, 98.12% REG_ONLY, in 15.8.
- Session D's map-path list: `func_800d45dc`, `itemEventDataExit` already exact on master. LANDED `mapUnLoad` (100%, `check_values` clean, `safe_push` merge of c/mu, CONTAINED). In 15.8 as REG_ONLY: `guideReInit-2` 99.60%, `hudReInit-2` 99.49%, `func_8004e608-2` 99.02%, `func_80152fec-2` 99.09%. Not usable: `func_8004e4b0-2` 96.16% (LOGIC: colour constants read from our own object, load order), `_fairyReInit-2` 98.23% (LOGIC: ours reloads `work` address instead of keeping `wp` in r27).
- dispProc: `materialProc` now takes 2 parameters (header and definition) with `#pragma dont_inline on` (otherwise inlined into dispProc), instead of the cast; animdrv.c still builds, `materialProc` 100%.
- _animPoseDrawMtx: wip/_animPoseDrawMtx-2 99.98% IDENTICAL by classifier, in 15.8 (kept master's animPoseDrawMtx and inlines, inserted the wip block, removed duplicate inlines and typedefs).
- func_80182cc8 (nameent, 2,964 B): written from the assembly, wip/func_80182cc8-2 at 93.39% (first build 91.76%; JP glyph copy as u16, table base in a local). Not usable. Remaining: saved-register count (original uses r24..r31), wp reloaded versus cached, fade colour byte load order.
- Check 2026-12-23: the two notes commits (25a508e and its predecessor for func_80182cc8) are in the OUTER repo (SPM_N3DS_XL, master, in sync with origin/master), not in spm-decomp. Nothing to move.
- The 500 s build of `nameent`: no process of mine was left (only other sessions' framedrv `finish.py`, azahar, `check_values --wip-table` and one ninja/objdiff were running). Cause: several builds at once; mine waited on a busy ninja, not a hang of its own.
- `classify_diff.py` on func_80182cc8 (93.39%): LOGIC. Opcode counts differ (li 89/87, add 7/6, addi 59/57, lwz 87/88, b 64/62, bge 34/32), call sequence differs, so the switch/loop structure is not the original's yet.
- _fairyReInit: two more attempts (inline `work.` instead of `wp`: 90.46%; `wp = &work` assigned later: 94.14%). Both worse than wip/_fairyReInit-2 (98.23%, LOGIC). Not usable.
- itemEntry: `wip/itemEntry-3` 99.94% REG_ONLY, in 15.8 (old wip's whole-file cherry-pick conflicted, took only the function; headers changed as noted in the row).
