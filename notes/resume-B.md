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

## camera_road.bin layout (for session D, 2026-12-24)
Worked out read-only from the code (cam_road.c on master, wip/func_80053d1c, wip/func_80052158, cam_road.s field accesses, camdrv.c loader)
and checked against every camera_road.bin on the disc copy in `NewSuperPaperBros/Disc` (379 of 382 map archives have one; a different
region than EU0, but the format is the code's and all files say version "1.02"). "verified" = holds in all 379 files.
Existing prototype reader: `spm3ds-demo/tools/convert_cam.py` (its header comment matches this; this section supersedes its "not decoded" list).

**Loading (certain).** `camLoadRoadAsync(map)` (camdrv.c) reads `<mapdata root>/<map>/camera_road.bin` with fileAsyncf/fileAllocf,
copies it into `__memAlloc(1, (size+31)&~31)` (CamEntry 3D `cameraRoad`), frees the file, then calls `func_8004f724(buf)`.
`camLoadRoadNoRead(buf)` does the same for an already-loaded buffer; `camUnloadRoad` frees and calls `func_8004f724(NULL)`.
`func_8004f724` = cam_road init: clears the 0x210-byte work struct (`lbl_805adf68`, `func_8004f654`), stores the buffer pointer at work+0x0,
**relocates in place**: if header word 0xE8 < buffer address, adds the buffer address to all 9 offset words 0xE8..0x108 (offsets are
relative to the file start; nothing inside the tables is relocated, tables use indices). Then sets work+0x1D0 from the version string:
"1.02" -> 0x66, "1.01" -> 0x65, else 0x64. Several features (area disable flags, 2D/3D skip flags) only run when it is 0x66.
Whole file is **big-endian** (u32/s32/f32). Port: byte-swap every word except the strings; relocate (or keep indices) the same way.

**Header (0x10C bytes)**
| Off | Type | Meaning | Conf. |
|---|---|---|---|
| 0x00 | u32 | file size in bytes | verified |
| 0x04 | char[0x40] | magic "SPMario_CameraRoadExport" | verified |
| 0x44 | char[0x40] | version string ("1.02"), strcmp'd by func_8004f724 | certain |
| 0x84 | char[0x40] | export date text (not read by code) | likely |
| 0xC4 | s32[9] | count[i] for table i | verified |
| 0xE8 | u32[9] | offset[i] of table i (file-relative; pointer after load) | certain |
Tables follow each other with no padding, in order 0..8, from 0x10C to the file end (verified). An offset whose count is 0 can hold a
junk word: never follow it.

**Tables**
| i | Hdr off | Entry | What | Conf. |
|---|---|---|---|---|
| 0 | 0xE8 | 12 B | one Vec3-like triple (count always 1); func_8004f88c copies it into the default view's first Vec3; values look like fovY/near/far | count verified, meaning likely |
| 1 | 0xEC | 0xB8 | **camera areas** ("roads", CamRoadArea); count at 0xC8 is what func_80053214..80053384/80053d1c loop over | certain |
| 2 | 0xF0 | 0x68 | **floor groups** (polygon sets that decide which area the player is in) | certain |
| 3 | 0xF4 | 8 | **faces**: s32 indexStart, s32 indexCount (always 4 = quads) | verified |
| 4 | 0xF8 | 12 | **road knots** (Vec3), per area a run of N entries (N even: 12, 10 or 8) | verified sums |
| 5 | 0xFC | 12 | **floor vertices** (Vec3) | certain |
| 6 | 0x100 | 4 | **indices** (s32, local to the group's vertexStart) | verified |
| 7 | 0x104 | 0x68 | sub-roads: alternative knot runs (s32 knotStart at +0x60, knotCount at +0x64), picked by area +0xB0/+0xB4; count 0 in every file | code certain, unused |
| 8 | 0x108 | ? | never read by any cam_road function; count 0 in every file | unused |
Index chains are sequential (area i's knots/groups start where i-1's ended; same for group vertices/faces and face indices): verified.

**Area record (0xB8 bytes)**
| Off | Type | Meaning | Conf. |
|---|---|---|---|
| 0x00 | char[0x28] | full name, a path-like id whose last part is e.g. C2D_01 / C3D_01 (24-31 chars); func_80053214/800532a8 strcmp it | certain |
| 0x28 | s32 | 1 = skip this area while the 3D camera is active (2D area) | certain (code), verified one-of-two |
| 0x2C | s32 | 1 = skip while in 2D (3D area) | certain |
| 0x30 | s32 | disabled flag, 0 in file; set/cleared at run time by func_80053214/800532a8/8005333c/80053384 (evt_cam) | certain |
| 0x34 | 12 B | always zero | verified |
| 0x40, 0x44 | s32, s32 | first and last "inner" knot index (relative to the area's knot run; usually 2 and N/2-3) | likely |
| 0x48, 0x4C | f32, f32 | two distances used by func_80050684 (often equal or 0) | unknown meaning |
| 0x50, 0x54 | f32, f32 | knot parameter t at knots 0x40/0x44 (equal in 987/996 areas) | likely |
| 0x58 | f32 | camera distance from target (copied to state +0x40) | likely |
| 0x64 | f32 | camera pitch, degrees (state +0x44) | likely |
| 0x70 | f32 | a second angle in degrees (state +0x48, compared like the pitch in func_80052158) | guess |
| 0x7C | f32 | read by func_800513d0, meaning unknown | unknown |
| 0x84 | s32 | always 1; func_80050684 keeps it as a flag | unknown |
| 0x88, 0x94 | Vec3, Vec3 | two reference points of the road (in 43% of areas = knot 1 and knot N/2-2); 0x8C (first point's y) is used as the floor height when the area has no floor groups | likely |
| 0xA0, 0xA4 | s32, s32 | knotStart, knotCount into table 4 | verified |
| 0xA8, 0xAC | s32, s32 | groupStart, groupCount into table 2 | verified |
| 0xB0, 0xB4 | s32, s32 | sub-road index into table 7, has-sub-road flag (0 everywhere) | certain (code) |
Other words in 0x58..0x84 are zero in all files (0x5C, 0x60, 0x68, 0x6C, 0x74, 0x78; 0x80 nearly always): probably the unused y/z of Vec3-sized slots.

**Knot run (table 4, N entries per area)**: first N/2 entries = positions of the path the camera target follows (a polyline; the first
and last are far extension points); second N/2 entries = per-knot (dirX, t, dirZ): dirX/dirZ a unit XZ direction (from target toward the
camera, as in func_8004f88c: pos = target + (dx*d*cos(pitch), d*sin(pitch), dz*d*cos(pitch))), t a rising path parameter. func_80050684
reads the middle entry `knotStart + N/2` as the start of the second half. Conf.: structure verified (t monotonic, |dir| = 1 in all), meanings likely.

**Floor group (0x68 bytes)**: 0x00 name (char, < 0x40); 0x40 Vec3 bbox min; 0x4C Vec3 bbox max (verified in 335/344 sampled);
0x58 vertexStart, 0x5C vertexCount (table 5); 0x60 faceStart, 0x64 faceCount (table 3). Conf. certain/verified.

**Per frame (certain where code is decompiled).** cam3dMain calls `func_80053d1c(x,y,z)`: divides the world position by 10.0 (road units =
world/10), skips disabled areas and areas of the other camera dimension, then for each of the area's groups/faces tests the triangle fan
(idx0, idx m, idx m+1) with `func_8004fa9c` (point over triangle, returns height); the highest floor below the point wins; returns the area.
`func_80052734` (cam3dMain, seq_mapChangeMain) runs the road camera: `func_800513d0` evaluates the target point/direction on the area's knots
(calls func_80050684 per segment, func_800512e8, func_8004fa9c), `func_80052158` decides whether to blend between the old and new state,
`func_800524d0` blends (cosine ease). `func_800533cc` (evt_cam, evt_door, mario_status) / `func_80053cc8` give the road direction at a point.
Runtime state (CamRoadState, not in the file): +0x24 area ptr, +0x28 target Vec3, +0x34 direction, +0x40 distance, +0x44 pitch, +0x48 angle, +0x4C knot index.

**C sketch (file side, after byte-swap)**
```c
typedef struct { u32 size; char magic[0x40]; char version[0x40]; char date[0x40];
                 s32 count[9]; u32 offset[9]; } CamRoadFileHeader;          /* 0x10C */
typedef struct { char name[0x28]; s32 no3d, no2d, disabled; u8 pad34[0xC];
                 s32 knotFirst, knotLast; f32 dist48, dist4c; f32 tFirst, tLast;
                 f32 distance; u8 pad5c[8]; f32 pitchDeg; u8 pad68[8]; f32 angle70;
                 u8 pad74[8]; f32 unk7c; u8 pad80[4]; s32 unk84; Vec3 ref0, ref1;
                 s32 knotStart, knotCount, groupStart, groupCount, subRoad, hasSubRoad; } CamRoadArea; /* 0xB8 */
typedef struct { char name[0x40]; Vec3 bboxMin, bboxMax;
                 s32 vertexStart, vertexCount, faceStart, faceCount; } CamRoadGroup;   /* 0x68 */
typedef struct { s32 indexStart, indexCount; } CamRoadFace;                         /* 8 */
```
**Unknown:** area 0x48/0x4C, 0x70, 0x7C, 0x84 meanings; exact use of knot t and of the first/last extension knots (inside the huge
func_800513d0/func_80050684); table 0's real use; table 8's entry size. Exact meaning needs func_800513d0 decompiled.
**Function status (report.json 2026-12-24, EU0):** exact: func_8004f654, func_8004f724, func_8004f88c, func_800512e8, func_800524d0,
func_80053198, func_800531a0, func_80053214, func_800532a8, func_8005333c, func_80053384, func_80053cc8. Near-miss wips: func_80052158
99.05% (origin/wip/func_80052158), func_80053d1c 98.26% (origin/wip/func_80053d1c). Stubs (huge, deferred): func_8004fa9c 3,048,
func_80050684 3,172, func_800513d0 3,464, func_80052734 2,660, func_800533cc 2,300.

## camera_road.bin: extra facts from matching func_800513d0 (2026-12-24, from the matcher; "likely" confidence)
1. Area +0x20 is an s32 "fixed Y" flag and +0x24 an f32 Y (so the name field is char[0x20], not 0x28). With version mode 0x66 and +0x20 != 0 the camera target Y is +0x24 instead of the caller's target y.
2. Area choice uses the player position: each group face is a triangle fan (indices[0], indices[m], indices[m+1]) tested by func_8004fa9c against a running best height starting at -1e8; an area with no groups is a candidate if floorY (+0x8C) <= py and higher than the best so far. The winner is then checked with func_80050684(0, area, target, &hit); failure means no area.
3. func_80050684's result is 0x2C bytes: +0 t (clamped 0..1), +8 best height (start -1e6), +0xC position on the road (x/z used as camera target x/z), +0x18 direction; camera dir = (-d.z, d.y, d.x) normalised in XZ then negated; +0x24 s32 knot index, +0x28 flags (bits 0/1).
4. Sub-roads (table 7) are re-evaluated in mode 1 at (x, 1e8, z) when area +0xB4 != 0. Work state struct is 0x70 bytes (work +0x68 current, +0xD8 previous).
5. Zoom shift: offset = 0.01 * zoom * (640/480) * distance * tan(table0.x/2 in degrees->rad) along (-dir.z, dir.x); per-axis movement limited by |delta| + 60 * work+0x19C * elapsed_ms/1000 and 60 * work+0x1A0 * elapsed_ms/1000 (both 0 when Mario motionId == 0x49); work +0x1AC / +0x1B0 ramp by +0x1A4 / +0x1A8 per call, capped at 1.
Status: func_800513d0 98.50% on wip/func_800513d0 (2afe24a): near-miss with fp temp register numbering plus a few scheduling spots (zoom-offset blocks, XZ normalisation temps): needs a hand-review before it is usable.

## camera_road.bin: facts from matching func_80050684 (2026-12-24, matcher; likely)
Segment choice: for i in 0..N/2-2 a point p must satisfy dir_i.(p-pos_i) >= 0 and dir_(i+1).(p-pos_(i+1)) <= 0 in XZ; smallest XZ distance to the road wins (start 1e8). A knot's (dirX, dirZ) is the road's FORWARD tangent (not "toward camera": func_800513d0 turns it 90 degrees).
t and offset: if the two knot normals differ (by >= 0.01 in a component) the segment is an arc around their intersection C: a0/a1 = angles at C from p to knots i/i+1, f = a0/(a0+a1), t = lerp(t_i, t_(i+1), f), offset = |p-C| - lerp(r_i, r_(i+1), f). Otherwise p is projected on the straight segment and t and dir are lerped by the same factor.
Area +0x84 (1 in every file) turns on clamping; +0x48/+0x4C are the maximum sideways distances (+0x48 on the (dz,-dx) side, +0x4C on the (-dz,dx) side); clamping sets flag bit 1. With +0x84 = 0 neither ends nor distance are clamped.
Ends: t is limited to [t at knot +0x40, t at knot +0x44] (not 0..1); outside it the result is that knot's t, dir and index, pos = knot + offset*(dz,-dx), flag bit 0. If the two t values are within 0.0001 they are made equal, so almost every point snaps to that knot (equal t in 987 of 996 areas: most areas are effectively one fixed road point plus a clamped sideways offset).
Hit result: +0x08 is just the Y of knot i (nothing compared), pos.y and dir.y are always 0, return 1 if any segment matched. Sub-roads (mode 1): no end/distance clamp; on arc segments only, a point on the (-dz,dx) side is moved onto the road with flags = 3.
Status: func_80050684 98.31% on wip/func_80050684 (f4ef8b3), 20/20 builds, near-miss (temp GPR/FPR numbering, two extra stack reloads in the straight-segment branch, rodata pool offset; uses `#pragma opt_strength_reduction off` and zero/dzero locals): needs hand-review. NOT YET LANDED/LOGGED (land.py cam_road pending until the next matcher finishes).

## camera_road: facts from func_8004fa9c and func_80052734 (2026-12-24, matcher; from the code, field names are ours)
func_8004fa9c (exact, master): `s32 func_8004fa9c(Vec3 p, Vec3 a, Vec3 b, Vec3 c, f32 *height)`: ray straight down (0,-1,0) from p onto triangle abc; only floors at or below p count (t = -dot(n, p-a)/dot(n, dir) >= 0), either winding; zero-normal and vertical triangles return 0; no edge tolerance, a point exactly on an edge is inside; returns 0 if hit.y < *height, else sets *height = hit.y and returns 1 (ties: the last face/area tested wins; *height untouched on failure).
func_80052734 (exact, master): `void func_80052734(s32 camera, CamRoadView *out, f32 x, y, z, px, py, pz, zoom)`; x/y/z (target) and px/py/pz (player) are world units, stored raw at work +0x1EC..+0x200 (camera at +0x20C), then divided by 10 for func_800513d0; the view from func_8004f88c has its two points (+0x0C and +0x18) multiplied by 10. Work holds four 0x60-byte CamRoadStates (this REPLACES the "0x70 bytes" above): +0x08 current (shown), +0x68 next (this frame's evaluation), +0xD8 prev (blend target), +0x138 from (blend start); state +0x50 OSTime, +0x58 zoom.
Blend: work +0xC8 blending, +0xCC blend position too, +0xD0 t (0..1), +0xD4 rate (written by func_80052158), +0x198 reason flags, +0x1C8 OSTime of last step; per frame t += 60 * rate * elapsed_ms / 1000 capped at 1; at exactly 1, current = prev and blending stops. When func_80052158 returns nonzero a blend starts: from = prev, prev = next, t = 0 (restarts with from = current if already blending); otherwise prev = next, and with no blend current = prev = next (a snap). +0xCC is 1 if either end (prev/from) has state flags != 0, or an area with +0x7C != 0, or (version 0x66 only) an area with the fixed-Y flag +0x20 set; if 0, func_800524d0 takes the target position directly and blends only direction, distance and angles.
Status: cam_road exact on master now: func_8004fa9c, func_80052734 plus the 12 earlier; near-misses on wip/: func_800513d0 98.50, func_80050684 98.31, func_80052158 99.05, func_80053d1c 98.26 (need hand-review; their local typedefs CamRoadArea/CamRoadState clash with master's: merge by hand in wip/port-usable). Last stub: func_800533cc.

## camera_road: facts from func_800533cc (2026-12-24, matcher; from the code)
`s32 func_800533cc(s32 is3d, Vec3 *in, Vec3 *outPos, Vec3 *outTarget)` gives the road camera for a world point with NO blending and no camera state read or written: input /10, outputs *10, returns 0 if no area covers the point. `is3d` != 0 skips areas with +0x28 set, 0 skips areas with +0x2C set (version 0x66 only). outPos = target + direction * distance (+0x58) at pitch +0x64; outTarget = outPos + the reversed offset rotated by +0x70 degrees around the horizontal axis (-dz, 0, dx): +0x70 is an extra look up/down tilt, not a second orbit angle. Target Y is +0x24 when the fixed-Y flag +0x20 is set (version 0x66), else the input Y.
X clamp: only when is3d == 0, camera 0xB has flag 0x10000000, and the area has both +0x84 and +0x28 non-zero; changes X only (outPos and outTarget). Usable knots are those whose t (y of the second half of the knot run) is in 0..1: first = (first such knot)+1, last = (last such knot)-1. Limits = 10 * knot X of first and last, moved inward by a margin of 58 world units (84 on maps dan_30 and he4_10), swapped if reversed (on mi1_09 both limits become first X + margin, so X is fixed). If those two knots are within 1.0 road unit in X only the first == last case clamps, one side only: X >= knot X + margin when the previous knot is nearer in X than the next, else <= knot X - margin.
Status: func_800533cc exact on master (b4bb2c2), master's CamRoadArea now covers the full 0xB8 layout (existing offsets unchanged), plus CamRoadGroup/Face/Sub/File/Hit typedefs after func_80053384. cam_road now has 14 exact functions on master; remaining near-misses on wip/: func_800513d0, func_80050684, func_80052158, func_80053d1c.
## Cleanup list addition
cam_road.c: TEMPORARY `cam_road_c_string_order` helper (two debug strings "%scam = %d\n" / "%scurve = %d\n"): remove before cam_road is flipped to Matching.

## Cleanup list addition (2026-12-24)
npcdrv.c: three TEMPORARY functions `npcdrv_c_const_order0/1/2` at the top (reproduce the original constant-pool offsets for npcEntry): remove before npcdrv is flipped to Matching. npcdrv.h padding was split into named fields (NPCPart.cmdTable 0x50, NPCAnim hitMtxFrame/hitMtx/hitPos 0x104/0x108/0x138, NPCEntry 0x300-0x330 on wip), so splicing the npcdrv wip branches (func_801b84d4 99.55, func_801ba124 99.91, func_801cdb84 99.94, func_801b0ed4 99.99) needs duplicate definitions merged by hand (use master's).
npcdrv exact on master this run: mtx_setup, func_801b4514, npcEntry (19 builds).

## npcdrv result (2026-12-24/25, B): exact on master
mtx_setup, func_801b4514, npcEntry, func_801c25d8, func_801b2928, npcHitMain, func_801c65e8, func_801c5140, npcMain, func_801cf16c, npcDispMain, func_801b0ed4, func_801cdb84, func_801ba124, func_801b84d4 (all 15 largest/on-path functions; the five first filed as near-misses were reopened and finished with `--variants` builds on master: the wip branches wip/func_801b84d4, func_801ba124, func_801cdb84, func_801b0ed4, func_801cf16c, wip/npcDispMain are SUPERSEDED, do not splice them). Lesson: reopen the attempts record (cap 20, good_enough false, regime 2), rebuild the wip body on current master, run every build with `--variants`; typical fixes: a second inline helper with locals declared in another order, distance first then height, a separate local for a repeated call, `/ 4.0f`, declaring `u8 alpha` at function scope before the counters.
Cleanup before npcdrv is flipped to Matching: temporary helpers npcdrv_c_const_order0..3 at the top of npcdrv.c (constant-pool fillers; order2 filler is 0x22c now).
Still stubbed in npcdrv: 102 functions (largest: func_801cf16c done; next by size: func_801ad058 3,404, func_801bba3c 2,964, npcHitboxDisp 2,876 ...).

## cam_road result (2026-12-25, B): ALL 19 functions exact on master
func_800513d0 (26 builds), func_80050684 (26), func_80052158 (10), func_80053d1c (4), func_8004fa9c, func_80052734, func_800533cc (+12 earlier). The old wip branches wip/func_800513d0, func_80050684, func_80052158, func_80053d1c are SUPERSEDED; do not splice.
Cleanup before cam_road is flipped to Matching: temporary helpers `cam_road_c_string_order` and `cam_road_c_rodata_order` (filler before func_8004fa9c) in cam_road.c. The `zero`/`dzero` locals in func_80050684 are still needed (keep).

## Near-misses finished exact on master with the --variants method (2026-12-25, B)
mapdrv: mapSetMaterial, _mapDispMapObj, mapSetMaterialTev (wip branches SUPERSEDED). mapLoad stays a near-miss: 99.79% on `wip/mapLoad-4` (ff79e24; 77 register-only lines: ctx r26 vs r29 in the six chunk searches, size/obj regs around inlined mapEntrySub; original probably inlines all six searches) - use -4, not -3.
framedrv: func_8006a3ac, func_8006a1b0, func_800680a4 (superseded). seq_load_sub: func_8017e880, func_8017e320 (superseded; unit 6/6 exact).
hudDisp stays a near-miss: 99.38% on `wip/hudDisp` (ea7c484; -2 31d9873 identical); ~70 variants gave nothing: w=r30/.rodata base r29 swapped, one load in r4 vs r3, one white-colour constant label per number call. Untested: splitting the hp/xp/coin/time/token sections into inlines taking w, x, y.
Cleanup additions before units are flipped/linked: mapdrv.c `mapdrv_c_rodata_order` (+ `mapdrv_c_string_order`); cam_road.c `cam_road_c_rodata_order` + `cam_road_c_string_order`; seq_load_sub.c: five loadMain placeholders plus the layout/string/rodata helpers added by func_8017e880/func_8017e320 (read the file header comments).

## 2026-12-25 (B): status after the exact-ification pass
Exact on master now (were near-misses): msgAnalize, msgDisp, msgWindow_disp, selectWindow_Disp, renderProc, func_8019b0dc, func_8006a3ac, func_80067c94, func_8006a1b0, func_800680a4, func_80069a48, mapSetMaterial, _mapDispMapObj, mapSetMaterialTev, marioReInit, func_8017e880, func_8017e320, + cam_road (all 19) + 15 npcdrv + npcHitMain/npcMain/npcDispMain.
Still near-miss, in `wip/port-usable` (474d759, an `-s ours` merge, no force-push; the agent kept CLAUDE.md rule 9, so the branch is updated by merging master in, not rebasing: CLAUDE.md "rebase" wording should be changed to match): hudDisp 99.61, mapLoad 99.79, seq_mapChangeMain 99.11, getTag 99.55, parseGet1Next 99.71, animGroupBaseAsync 99.68.
More TEMPORARY helpers to delete before flips: mario.c `mario_c_rodata_order_1/_2`; hud.c `hud_c_string_order` (12 names) etc. (see above sections).
Next: remaining npcdrv stubs (102), largest first: func_801ad058 3,404, func_801bba3c 2,964, npcHitboxDisp 2,876, ...

## 2026-12-25: animPoseMain exact on master (c24bacd) - notes for session D
- Platform: two inline-asm helpers need C versions: `animInitFastCast` writes GQR2-5 (make it a no-op); `animFastCastS8` is `psq_l` through GQR4 (use `(f32)*p` on a signed byte). Asserts: only the two standard pose id checks (pose and its paper pose), strings from lbl_80326828. Time: `OSTicksToMilliseconds(gp->time)` (bus clock at 0x800000F8), difference cast to u64 before the float conversion. Calls itself for the paper pose; uses camGetPtr(5) and atan2 when pose flag 8 is set.
- AnimPose fields named: animTime 0x24, keyframe 0x30, nextKeyframe 0x34, keyframeFrac 0x38, type8Index 0x3C, nextType8Index 0x40, rotationY 0x7C, peraDirection 0x80.
- File layout (native-endian words/floats as read): loop data {s32 loop, f32 start, f32 end}; keyframe 0x2C {f32 time; start/count pairs: position 0x04, normal 0x0C, tex transform 0x14, visibility 0x1C, group transform 0x24}; tex transform delta 0xC {u8 index step, s8 frame, f32 at 4 and 8}; type-8 entries {f32 time, s32 value}. Other delta pools are bytes only (no swap).
- CORRECTION to resume-D.md: the index byte in every delta pool is a STEP added to the previous index, not an absolute index; group transform deltas also hold two signed tangent angles in degrees at +2 (in) and +3 (out), looked up in `lbl_8050a130[angle + 0x59]`, which animInit fills (so animInit must run first); an out-tangent of 0x59 or more, or -0x59 or less, skips that entry.
- Keyframe is addressed by byte offset (nextOffset * sizeof(AnimKeyframe)): keep the struct 0x2C.
- Also exact on master now (2026-12-25): mapMain (655cab1), animPoseEntry (2827d21), animPoseDrawShape (b56f2db); wip/port-usable 694cbd0. Still stubs the map animation needs: mapCalcAnimMatrix (wip 68fd8eb, 89.8%), func_80084098 (c7ddd81, 97.7%), mapEntryAnimation (574fd56, 97.7%); textureGroupEntry (wip e8919be, 99.62%).

## 2026-12-25: animdrv complete on master (76 of 76 exact, ff134fd) - notes for session D
Landed exact: animPaperPoseDispSub ef041e8, _animPoseDrawMtx 5f0c4a2, textureGroupEntry 8212bd5, animPoseSetLocalTime 89d6e72, animPoseSetEffect 890e9e4, animPoseSetEffectAnim 2637d40, dispProc 042b44d, animGroupBaseAsync bf54be7 (replaces the near-miss in wip/port-usable), animSetMaterial_Texture f0acad9, animSetMaterial_ChangeTexture 1e418de, func_8004cfa8 8847a67, animPoseDisp_MakeExtTexture ff134fd. The unit may now be tried as Matching (not tried; needs hybrid/Dolphin checks per CLAUDE.md).
- Header renames: AnimPoseData_AnimData 0x44 `f32 bboxMin[3]`, 0x50 `f32 bboxMax[3]` (were unknown_0x44); AnimPaperDrawPose gained screenLeft/Right/Top/Bottom (s16 0x12C-0x132), stopCount 0x134, stopIdx 0x138, stopMtx 0x13C. Prototypes changed: animPoseSetEffect(s32 animPoseId, const char* groupName, s32 param); animPoseSetEffectAnim(s32 animPoseId, const char* animName, bool forceReset); new AnimTexLayer/AnimTexFrame/AnimTexEntry, AnimExtPose (0x188).
- animPaperPoseDispSub: no asm/assert. Reads anim data f32 bboxMin[0..1] 0x44,0x48, bboxMax[0..1] 0x50,0x54 (swap as 32-bit words; notes said "kept as words"). Draws via _animPoseDrawMtx (stage 2 and 3, scale 5.55), measures with GXClearBoundingBox/GXReadBoundingBox (+sysWaitDrawSync), copies with GXSetTexCopySrc/Dst + GXCopyTex (format 5 RGB5A3, clear) into smartAlloc type 3 buffer; pose+0xA0 SmartAllocation*, +0xA8 GXTexObj, +0xA4 = 0. Without a hardware bounding box use the bboxMin/bboxMax path (original uses it when flags 2 and 4 and gp->unknown_0xc4 are set).
- _animPoseDrawMtx: one assert (vertex buffer overflow); DCFlushRange, GXInvalidateVtxCache, atan2, PSMTX*; reads AnimPoseData flags 0xC4, vertexPositionCount 0xF0, vertexNormalCount 0xF8, groupCount 0x144, anims 0x1AC; ends by calling dispProc.
- dispProc: no asm/assert. AnimPoseData.groups (+0x1A8), 0x58-byte nodes, all s32: nextIdx 0x40, childIdx 0x44, shapeIdx 0x48, visibilityIdx 0x4C, transformIdx 0x50, isJoint 0x54. Recurses on child and sibling (check stack depth). Calls pose->dispCb(param, groupIdx, mtx); non-zero return skips renderProc.
- animGroupBaseAsync: one __assert2 (line 0x1488, name missing from table, then fallback name); the decompressed ag2tg table is 0x20-byte text records in pairs (model name, texture name), no swap; needs strlwr.
- animSetMaterial_Texture / _ChangeTexture: samplers (+0x194) 8 bytes {s32 textureId, s32 wrapFlags (negative = image's own wrap)}; textures (+0x198) 0x40 bytes {u32 tplId at +4, s32 type at +8}; s32 layer-id list at subshape +0x10; TPLGet headers. Runtime frames at pose +0x74, 0x18 bytes each: u8 textureOffset +0, f32 transS, transT, scaleS, scaleT, rotation from +4. GX-heavy (TLUT/CI, texture matrices). ChangeTexture returns 1 on type match, swaps the paper texture via smartTexObj + GXLoadTexObj.
- animPoseDisp_MakeExtTexture (name, animName, GXTexObj*, SmartAllocation** buffer, s32* left/top/right/bottom, f32 time, f32 scale): saves/restores the whole AnimPose (AnimExtPose 0x188; assumes 32-bit pointers and 8-byte OSTime alignment), draws off screen 3 times; asserts line 0x1369 + early return when pose not found; needs GXClearBoundingBox/GXReadBoundingBox, EFB copy (RGB5A3 clear), GXPixModeSync; lbl_805ae7b0 counts texture bytes (extdrv.c resets, asserts 0x100000). Original bug kept: lower-edge clamp changes `top` instead of `bottom`.
- textureGroupEntry: one assert (no free slot); sprintf into a 256-byte buffer, compared with FileEntry.path (0x20), fileAlloc(path, 4). animPoseSetLocalTime: time (frames) x 16.666666 through u64 (a negative time may differ on ARM). animPoseSetEffect: reads modelName 0x04 (string), may fileFree; needs OSClockSpeed. func_80042ec8 (used by animPoseSetEffectAnim/animPoseSetAnim): treats its argument as a name only if negative as s32 (Wii address >= 0x80000000) -> the port must change that test (3DS pointers are below).

## 2026-12-28 status (B)
- npcdrv.c: 197 of 254 exact on master (d54a787), 57 stubs left (largest now func_801b0264 540 B, func_801be7c8 508, func_801ceeac 500, func_801d1240 484, func_801cd404 484, npcTimerMain 476, func_801b33a0 476, npcTimerDisp 464, func_801c8b98 432, npcTryCatchCard 392), plus 2 near-misses: npcDelete 99.86% (wip/npcDelete-5 cd53bb3; ignore -3/-4; wp/num swapped r28/r27, ~700 variants failed; best other form: npcWorkGetNum(wp), `i` in inner block, block-local NpcSfxOv *p before j, function-scope extra -> leaves only i/num swapped) and npcDispSub 99.89% (wip/npcDispSub-3 59e11be; only `mr r25,r4` before `mr r31,r3` at entry; ~290 variants failed; only a fake 2nd argument to camGetPtr flipped it).
- Landed since the last entry: func_801bce2c, func_801be9c4, func_801cc150, func_801cb274 (proto `void func_801cb274(NpcMapSave * saves)`), npcEntryFromTemplate, func_801b8064, npcEntryFromSetupEnemy, func_801b5214, func_801b20dc, func_801bb6fc, func_801bde20, npcReadSetupFile, func_801c45a4, func_801c8760, func_801ceb08, func_801cc644, npcAddPart, npcUpdateSetupFile0To1..5To6, func_801bd584, _npcSetAnim, func_801b2640, func_801c4afc, func_801b7a20, func_801d1580, func_801bd86c, func_801c3050, func_801c9ae4, func_801b73cc.
- TEMPORARY helpers in npcdrv.c (remove only when the unit is flipped to Matching and the real functions supply the constants): npcdrv_c_const_order0..4 (order5 was removed: func_801bde20 supplies those constants); fillers must stay sized so no neighbour drops (use scratchpad nbr.py after each build; check_matches reads a stale report.json). Link note: npcReadSetupFile's 7-pointer update table is in .rodata with our compiler but .data (lbl_8042aa34) in the original.
- cam_road 19/19 exact, animdrv 76/76 exact (notes for D in the 2026-12-25 entries above). wip/port-usable head 66ba9f7 (six near-misses: hitCalcVtxPosition 96.67, hudDisp 99.61, mapLoad 99.79, seq_mapChangeMain 99.11, getTag 99.55, parseGet1Next 99.71).
