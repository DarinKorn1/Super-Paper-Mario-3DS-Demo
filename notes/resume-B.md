# Session B progress notes (private; only the Claims line lives in resume.md)

Updated 2026-12-22. Session B = title/first-map path matching, largest down.

## Done 2026-12-22 (details in boot-path.md sections 14 and 15.8)
- Exact on master: HSV2RGB, FontDrawColor, mapSearchDmdJointSub2, loadMain (with 5 TEMPORARY placeholders in seq_load_sub.c, see resume.md), plus earlier ones in section 14.
- Revived near-misses, hand-reviewed usable: mapSetMaterialTev-2, mapLoad-3, mapSetMaterial-2, _mapDispMapObj-2, func_8017e880, func_8017e320, marioReInit-3 (needs a quick re-review after the 0.8f/2.0f fix).
- Scripts in scratchpad (not in repo): tv.py (block-by-block compare), snap.py, splice_fn.py, labelval.py.

## Queue (user order, 2026-12-22)
1. seq_mapChangeMain hand-review (session C wrote the 15.8 row at 99.11%): the cases 14/15 `stage++` tail, the extra `lfs`, header changes vs master's callers.
2. marioReInit-3 quick re-review.
3. animPoseRefresh, renderProc (session D needs them for animated models).
4. Message system: msgAnalize, msgDisp, msgWindow_Main, then msgWindow_disp, selectWindow_Main/_Disp.
Not mine: nameent, player control (session C).

## Facts to remember
- attempts.json caps: huge = 20, large = 14; a finished record must be reopened by script (see scratchpad reopen_*.py: move result to previous, set cap, regime 2). Never `python -` (denied).
- ' M' on a file whose `git diff --quiet` passes is a false line-ending flag.
- land.py refuses if origin moved; just rerun it.

## 2026-12-23 update
Done and in boot-path.md 15.8: seq_mapChangeMain and marioReInit-3 hand-reviewed usable; animPoseRefresh, msgWindow_Main, selectWindow_Main exact on master; renderProc-2 (90.27%), msgAnalize (97.52%), msgDisp (95.36%), msgWindow_disp-2 (98.25%), selectWindow_Disp-2 (98.53%) all hand-reviewed usable. Fixes needed before merging the wips: msgAnalize drop its local spsndGetSFXEntry prototype; renderProc shared 2-parameter prototype; mapdrv header hunks merge by hand.
Open (not started): message-system leftovers? none. Next from boot-path 15.6: priority 3 is session C's (player control). Remaining B candidates: hudDisp/func_8019b0dc (hud), framedrv, cam_road, npcdrv cluster; TEMPORARY placeholders in seq_load_sub.c; dead seq_mapchange_c_string_order helper.

## Cleanup items for when the files are flipped to Matching (user, 2026-12-23)
1. `seq_load_sub.c`: five TEMPORARY uninitialised definitions from loadMain (028ad96): `lbl_804288a0[7]`, `loadCopySlots`, `loadDataGap_e0`, `loadLoadEvt`, `loadOpenEvt`: give them the real .data contents (slot tables, two evt scripts) or rework.
2. `seq_mapchange.c` (branch `wip/seq_mapChangeMain`): dead TEMPORARY `seq_mapchange_c_string_order` helper (strings now used by the real function); remove and check the string order still holds.
3. `mapdrv.c`: temporary `mapdrv_c_string_order` helper (from mapSearchDmdJointSub2): delete before mapdrv is flipped.
## 2026-12-23: combined branch
`wip/port-msg-anim` pushed (2976248), row added to boot-path 15.8. msgDispKeyWait-pool-2 (92.44%) left out (C's). Next: hudDisp 3,612, func_8019b0dc 3,496, then framedrv, largest first.

## 2026-12-24 update
hud and framedrv done: hudDisp 99.38, func_8019b0dc 98.87, func_8006a3ac 99.98, func_80067c94-2 96.22, func_8006a1b0-2 99.96, func_800680a4-2 99.12, func_80069a48-2 79.67 (all hand-reviewed usable, rows in boot-path 15.8); func_80069b8c exact on master.
More cleanup for when units are flipped to Matching: hud.c TEMPORARY helpers hud_c_string_order, hud_c_rodata_order1/2 (on wip/hudDisp only); framedrv.c TEMPORARY framedrv_c_string_order (ON MASTER, from func_80069b8c); func_80067c94 local FrameOv view vs FrameEntry (0x70/0x74 destLength/destHeight).
Not yet merged anywhere (wips only): hudDisp, func_8019b0dc, func_8006a3ac, func_80067c94-2, func_8006a1b0-2, func_800680a4-2, func_80069a48-2. A combined port branch like wip/port-msg-anim could be made on request (splice by hand: typedefs/macros are not copied by splice_fn.py).
