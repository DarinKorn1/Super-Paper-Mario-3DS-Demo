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
