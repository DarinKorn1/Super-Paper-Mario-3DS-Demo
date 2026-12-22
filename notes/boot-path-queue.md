# Title-path matching queue (started 2026-12-21, until the weekly reset Tue ~14:00)

Rules of this run (user, 2026-12-21): title path only; skip `spsnd*`, `wpadMain`, `spmarioInit`, relF, NW4R. Raised caps (total builds, earlier builds count):
tiny 4, small 6, medium 10, large 14, huge 20 (`build.py`; old records reopen at their first new build). Strongest model allowed for large/huge. Master only exact + value-clean via `land.py`/`safe_push.py`; near-misses on `wip/`.
Labels: **usable** = >=98%, register/ordering differences only; **review** = 85-98%. Source list: `boot-path.md` section 4.2. One working tree, so one function at a time.

Order: (1) on-path near-misses by parked % (highest first), (2) camera cluster (camdrv, cam_road, cam_shift), (3) animdrv, (4) the rest by size.

## 1. Near-misses (parked %, unit) - status
| # | Function | Unit | Parked % | Status |
|---|---|---|---|---|
| 1 | offscreenNameToId | offscreen | 99.95 | **exact 100%** (master b9a80ae, 4 builds) |
| 2 | shadowCharShadowDisp_Projection | shadowdrv | 99.89 | **usable** 99.89% (only f27/f28 numbering), `wip/shadowCharShadowDisp_Projection-2` |
| 3 | func_80075554 | imgdrv | 99.88 | **usable** 99.91% (pool labels only, 14 builds), `wip/func_80075554-2` |
| 4 | animPoseRelease | animdrv | 99.74 | running |
| 5 | func_8006002c | eff_sub | 99.73 | |
| 6 | func_8005bf88 | eff_sub | 99.70 | |
| 7 | parsePush | parse | 99.68 | |
| 8 | fadeEntry | fadedrv | 99.58 | |
| 9 | getTag | parse | 99.55 | |
| 10 | func_80052158 | cam_road | 99.05 | |
| 11 | lightGetNearObj | lightdrv | 99.08 | |
| 12 | itemTypeNameToId | itemdrv | 98.81 | |
| 13 | animSetMaterial_Texture | animdrv | 98.80 | |
| 14 | msgGetCommand | msgdrv | 98.75 | |
| 15 | lightInit | lightdrv | 97.94 | |
| 16 | func_801817b8 | levelupwindow | 97.37 | |
| 17 | hudUpdateStats | hud | 94.87 | |
| 18 | depthShadowEnd | shadowdrv | 94.60 | |
| 19 | projShadowEnd | shadowdrv | 93.56 | |
| 20 | func_8007eff0, func_8007ee24 | mapdrv | - | |
| 21 | func_80131ee8, marioInit | mario_hit, mario | - | |

## 2. SWITCHED 2026-12-21: the 36 Dolphin-measured functions (boot-path.md sections 10-11), by size, one at a time
Scope: camdrv, fontmgr, fadedrv, animdrv first. Not touched: `homebuttonMain` (stubbed), the 29 world drivers, sound, `wpadMain`, `spmarioInit`, relF, NW4R. Section 1 above is superseded except `animPoseRelease` (already running).
| # | Function | Unit | Bytes | Status |
|---|---|---|---|---|
| 1 | cam3dMain | camdrv | 4,688 | |
| 2 | animPoseEntry | animdrv | 2,380 | |
| 3 | fadeMain | fadedrv | 2,272 | |
| 4 | fadeEntry | fadedrv | 2,040 | |
| 5 | FontDrawMessageMtx | fontmgr | 1,928 | |
| 6 | camMain | camdrv | 1,260 | |
| 7 | _JUTFont_DrawPos | fontmgr | 1,192 | |
| 8 | camInit | camdrv | 1,020 | |
| 9 | FontGetMessageWidthLine | fontmgr | 848 | |
| 10 | func_8005885c | camdrv | 696 | |
| 11 | HSV2RGB | fontmgr | 496 | |
| 12 | JUTFont_CodeToGlyph | fontmgr | 368 | |
| 13 | animGroupBaseAsync | animdrv | 328 | |
| 14 | textureGroupEntry | animdrv | 320 | |
| 15 | FontDrawStart | fontmgr | 224 | |
| 16 | FontDrawColor | fontmgr | 156 | |
| 17 | func_801a2ec4 | fontmgr | 48 | |
Then the rest of the 36 (parse x3, marioInit/marioReset, msgdrv x4, gxsubDrawQuadGradient, func_8005bd04, lightInit, itemTypeNameToId, func_8019beb4, shadowCharShadowInit, func_80131ee8, fsort).
