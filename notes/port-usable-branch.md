# Integration branch `wip/port-usable` (spm-decomp, origin)

Cumulative branch of hand-reviewed "usable for the port" near-misses (rules: CLAUDE.md, "Integration branch for the port").
Never merged into master. Session D takes everything from it.

- Created: 2026-12-24 (session B)
- Base master commit: 3c25d50
- Branch head: 6707829 (pushed 2026-12-24; check `git log -1 origin/wip/port-usable` after later rebases)
- Last full build: checksums main.dol OK, relF.rel OK; 0 exact functions dropped against the clean-master snapshot

## Functions

| Function | Unit | Measured % | Source branch | Status |
|---|---|---|---|---|
| msgAnalize | msgdrv | 97.52 | wip/msgAnalize (via wip/port-msg-anim) | USABLE, hand-reviewed |
| msgDisp | msgdrv | 95.36 | wip/msgDisp (via wip/port-msg-anim) | USABLE, hand-reviewed |
| msgWindow_disp | msgdrv | 98.25 | wip/msgWindow_disp-2 (via wip/port-msg-anim) | USABLE, hand-reviewed |
| selectWindow_Disp | msgdrv | 98.53 | wip/selectWindow_Disp-2 (via wip/port-msg-anim) | USABLE, hand-reviewed |
| renderProc | animdrv | 90.27 | wip/renderProc-2 (via wip/port-msg-anim) | USABLE, hand-reviewed |
| hudDisp | hud | 99.38 | wip/hudDisp (ea7c484) | USABLE, hand-reviewed |
| func_8019b0dc | hud | 98.83 | wip/func_8019b0dc (c8a1919) | USABLE, hand-reviewed |
| func_8006a3ac | framedrv | 99.98 | wip/func_8006a3ac (d237b80) | USABLE, hand-reviewed |
| func_80067c94 | framedrv | 96.22 | wip/func_80067c94-2 (d905802) | USABLE, hand-reviewed |
| func_8006a1b0 | framedrv | 99.96 | wip/func_8006a1b0-2 (08c2e5b) | USABLE, hand-reviewed |
| func_800680a4 | framedrv | 99.12 | wip/func_800680a4-2 (01b9519) | USABLE, hand-reviewed |
| func_80069a48 | framedrv | 79.67 | wip/func_80069a48-2 (ce22d23) | USABLE, hand-reviewed (checked op by op) |

wip/port-msg-anim (2976248) came in with its two commits unchanged. Not included: msgDispKeyWait
(wip/msgDispKeyWait-pool-2, 92.44%), left out there already. renderProc prototype is `renderProc(s32 shapeIdx, s32)`
(second argument unused, keeps dispProc/animPoseDrawShape callers' r4 setup).

## TEMPORARY helpers in the branch (remove before a unit is flipped to Matching)

- hud.c: `hud_c_string_order`, `hud_c_rodata_order1`, `hud_c_rodata_order2`
- framedrv.c: `framedrv_c_string_order` (already on master)
- framedrv.c: local `FrameOv` overlay for func_80067c94 (reconcile with FrameEntry when framedrv is cleaned up)

## Rebase procedure (whenever master moves)

```
git switch wip/port-usable
git fetch
git rebase origin/master
(rebuild: python -I notes/tools/fdiff.py <unit> <function> --score)
(check: both checksums OK; snapshot vs clean-master: 0 exact dropped; check_values.py --unit on touched units)
git push --force-with-lease origin wip/port-usable
```

## Adding a function

Splice function by function (with its typedefs, macros, includes and header lines), never merge a wip branch whole;
same checks as above; add a row to the table.
