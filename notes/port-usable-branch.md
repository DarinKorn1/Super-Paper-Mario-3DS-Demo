# Integration branch `wip/port-usable` (spm-decomp, origin)

Cumulative branch of hand-reviewed "usable for the port" near-misses (rules: CLAUDE.md, "Integration branch for the port").
Never merged into master. Session D takes everything from it.

- Created: 2026-12-24 (session B); rebuilt 2026-12-24 on the current master
- Base master commit: c5f85e7 (merged in 2026-12-25)
- Branch head: 694cbd0 (check `git log -1 origin/wip/port-usable` after later updates)
- Last full build: checksums main.dol OK, relF.rel OK; 0 exact functions dropped against the clean-master snapshot (3,248 exact);
  `check_values.py --unit` 0 findings on hitdrv, hud, mapdrv, seq_mapchange, parse, animdrv

## Functions

| Function | Unit | Measured % | Source branch | Status |
|---|---|---|---|---|
| hitCalcVtxPosition | hitdrv | 96.67 | wip/hitCalcVtxPosition-3 (e7cd0b5) | USABLE, hand-reviewed; the port must replace its GQR5/psq_lx asm (boot-path 15.8) |
| hudDisp | hud | 99.61 | wip/hudDisp-3 (d385e2f) | USABLE, hand-reviewed |
| mapLoad | mapdrv | 99.79 | wip/mapLoad-4 (ff79e24) | USABLE, hand-reviewed |
| seq_mapChangeMain | seq_mapchange | 99.11 | wip/seq_mapChangeMain (76347aa) | USABLE, hand-reviewed |
| getTag | parse | 99.55 | wip/getTag-2 (74a5848) | USABLE, hand-reviewed |
| parseGet1Next | parse | 99.71 | wip/parseGet1Next-3 (0e926bf) | USABLE, hand-reviewed |
| animGroupBaseAsync | animdrv | 99.68 | wip/animGroupBaseAsync-2 (795f2f9) | USABLE, hand-reviewed |

All earlier members are now exact on master, so they come from master and are no longer spliced here: msgAnalize, msgDisp,
msgWindow_disp, selectWindow_Disp, renderProc, func_8019b0dc, func_8006a3ac, func_80067c94, func_8006a1b0, func_800680a4,
func_80069a48. `mapMain` (655cab1), `animPoseEntry` (2827d21) and `animPoseDrawShape` (b56f2db) were finished exact on
master on 2026-12-25 and arrive the same way (port notes: boot-path 15.8). Not included: msgDispKeyWait (below the bar, session C's).

Header changes that differ from master: `mapLoad` returns `bool`; `parseGet1Next` and `parseTagGet1` return `s32` (with `bool`,
`parseTagGet1` drops from 100% to 88.46%); prototypes for `lightEntry` and `func_8004e10c`; `iconNumberDispGx` takes a
`GXColor`; `SeqMapChangeWork` has `msgIdx` and `loadCnt` at 0x68 and 0x6C.

## TEMPORARY helpers in the branch (remove before a unit is flipped to Matching)

- hud.c: `hud_c_string_order` (also on master), `hud_c_rodata_order1`, `hud_c_rodata_order2` (branch only)
- mapdrv.c: `mapdrv_c_string_order`, `mapdrv_c_rodata_order` (also on master)
- seq_mapchange.c: `seq_mapchange_c_string_order` (also on master)
- framedrv.c: `framedrv_c_string_order` (also on master)

## Updating the branch (whenever master moves)

CLAUDE.md rule 9 forbids force-pushes, so merge master in instead of rebasing. The 2026-12-24 rebuild was pushed the same way:
commit 474d759 is an `-s ours` merge that keeps the old head 6707829 as a parent (its tree is exactly the rebuilt one).

```
git fetch
git switch wip/port-usable
git merge origin/master
(conflict in a function that is now exact on master: take master's version and remove its row above)
(rebuild: python -I notes/tools/fdiff.py <unit> <function> --score)
(check: both checksums OK; snapshot vs clean-master: 0 exact dropped; check_values.py --unit on touched units)
git push origin wip/port-usable
```

To see only what the branch adds: `git diff origin/master origin/wip/port-usable` (two arguments, no dots).

## Adding a function

Splice function by function (with its typedefs, macros, includes and header lines), never merge a wip branch whole;
same checks as above; add a row to the table.
