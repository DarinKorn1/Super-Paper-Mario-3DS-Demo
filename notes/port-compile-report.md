# Compile report: every game source for ARM

Flags: `-x c++ -std=gnu++14 -march=armv6k -mtune=mpcore -mfloat-abi=hard -mtp=soft -O2 -fno-short-enums -fshort-wchar -fstack-reuse=none -fno-strict-aliasing -fno-math-errno -mword-relocations -ffunction-sections -fdata-sections -fno-exceptions -fno-rtti -w -D__3DS__ -DDECOMP -DSPM_EU0 -DVERSION_EU0 -DBUILD_VERSION=0 -DNDEBUG=1 -Iplatform/3ds/include/compat -Iinclude -Ispm-headers/include -Ispm-headers/decomp -Iplatform/3ds/include -Iplatform/3ds/host -Ibuild/EU0/include -include platform/3ds/include/compat_3ds.h`

**143 of 143 files compile, 0 fail.** (src: 137, rel: 6.)
Classification is by the FIRST error of each file.

## First error of each failing file, by kind

| Kind | Files |
|---|---|

## Most common error messages (first 5 of each failing file, names replaced by X)

| Count | Message |
|---|---|

## Per file

| File | Result | Errors | First error |
|---|---|---|---|
| rel/dan.c | OK | 0 |  |
| rel/relf_00.c | OK | 0 |  |
| rel/relf_01.c | OK | 0 |  |
| rel/relf_02.c | OK | 0 |  |
| rel/relf_03.c | OK | 0 |  |
| rel/relf_04.c | OK | 0 |  |
| src/ac_crane_timing.c | OK | 0 |  |
| src/ac_pendulum_crane_timing.c | OK | 0 |  |
| src/ac_scissor.c | OK | 0 |  |
| src/ac_shake.c | OK | 0 |  |
| src/ac_shake_timing.c | OK | 0 |  |
| src/ac_signal_timing.c | OK | 0 |  |
| src/ac_target_row.c | OK | 0 |  |
| src/ac_timing_button.c | OK | 0 |  |
| src/ac_timing_hold.c | OK | 0 |  |
| src/acdrv.c | OK | 0 |  |
| src/animdrv.c | OK | 0 |  |
| src/bgdrv.c | OK | 0 |  |
| src/cam_road.c | OK | 0 |  |
| src/cam_shift.c | OK | 0 |  |
| src/camdrv.c | OK | 0 |  |
| src/casedrv.c | OK | 0 |  |
| src/charmwindow.c | OK | 0 |  |
| src/charpixlitemwin.c | OK | 0 |  |
| src/debug.c | OK | 0 |  |
| src/dispdrv.c | OK | 0 |  |
| src/dvdmgr.c | OK | 0 |  |
| src/eff_cheri_shell.c | OK | 0 |  |
| src/eff_map_bubble.c | OK | 0 |  |
| src/eff_map_water.c | OK | 0 |  |
| src/eff_pure_heart.c | OK | 0 |  |
| src/eff_score.c | OK | 0 |  |
| src/eff_spm_get.c | OK | 0 |  |
| src/eff_spm_recovery.c | OK | 0 |  |
| src/eff_spm_use.c | OK | 0 |  |
| src/eff_sub.c | OK | 0 |  |
| src/eff_zunbaba.c | OK | 0 |  |
| src/effdrv.c | OK | 0 |  |
| src/envdrv.c | OK | 0 |  |
| src/evt_ac.c | OK | 0 |  |
| src/evt_bg.c | OK | 0 |  |
| src/evt_cam.c | OK | 0 |  |
| src/evt_case.c | OK | 0 |  |
| src/evt_door.c | OK | 0 |  |
| src/evt_eff.c | OK | 0 |  |
| src/evt_env.c | OK | 0 |  |
| src/evt_ext.c | OK | 0 |  |
| src/evt_fade.c | OK | 0 |  |
| src/evt_fairy.c | OK | 0 |  |
| src/evt_frame.c | OK | 0 |  |
| src/evt_guide.c | OK | 0 |  |
| src/evt_hit.c | OK | 0 |  |
| src/evt_img.c | OK | 0 |  |
| src/evt_item.c | OK | 0 |  |
| src/evt_map.c | OK | 0 |  |
| src/evt_mario.c | OK | 0 |  |
| src/evt_mobj.c | OK | 0 |  |
| src/evt_msg.c | OK | 0 |  |
| src/evt_nand.c | OK | 0 |  |
| src/evt_npc.c | OK | 0 |  |
| src/evt_offscreen.c | OK | 0 |  |
| src/evt_paper.c | OK | 0 |  |
| src/evt_pouch.c | OK | 0 |  |
| src/evt_search.c | OK | 0 |  |
| src/evt_seq.c | OK | 0 |  |
| src/evt_snd.c | OK | 0 |  |
| src/evt_sub.c | OK | 0 |  |
| src/evtmgr.c | OK | 0 |  |
| src/evtmgr_cmd.c | OK | 0 |  |
| src/extdrv.c | OK | 0 |  |
| src/fadedrv.c | OK | 0 |  |
| src/fairy.c | OK | 0 |  |
| src/filemgr.c | OK | 0 |  |
| src/fontmgr.c | OK | 0 |  |
| src/framedrv.c | OK | 0 |  |
| src/guide.c | OK | 0 |  |
| src/gxsub.c | OK | 0 |  |
| src/himo.c | OK | 0 |  |
| src/hitdrv.c | OK | 0 |  |
| src/homebuttondrv.c | OK | 0 |  |
| src/hud.c | OK | 0 |  |
| src/icondrv.c | OK | 0 |  |
| src/imgdrv.c | OK | 0 |  |
| src/item_event_data.c | OK | 0 |  |
| src/itemdrv.c | OK | 0 |  |
| src/levelupwindow.c | OK | 0 |  |
| src/lightdrv.c | OK | 0 |  |
| src/main.c | OK | 0 |  |
| src/map_data.c | OK | 0 |  |
| src/mapdrv.c | OK | 0 |  |
| src/mario.c | OK | 0 |  |
| src/mario_acrobat.c | OK | 0 |  |
| src/mario_fairy.c | OK | 0 |  |
| src/mario_hit.c | OK | 0 |  |
| src/mario_motion.c | OK | 0 |  |
| src/mario_pouch.c | OK | 0 |  |
| src/mario_sbr.c | OK | 0 |  |
| src/mario_status.c | OK | 0 |  |
| src/memory.c | OK | 0 |  |
| src/mobjdrv.c | OK | 0 |  |
| src/mot_crouch.c | OK | 0 |  |
| src/mot_fairy_other.c | OK | 0 |  |
| src/mot_hit.c | OK | 0 |  |
| src/mot_jabara.c | OK | 0 |  |
| src/mot_jump.c | OK | 0 |  |
| src/mot_ladder.c | OK | 0 |  |
| src/mot_mega_star.c | OK | 0 |  |
| src/mot_peach_float.c | OK | 0 |  |
| src/mot_slit.c | OK | 0 |  |
| src/mot_spring.c | OK | 0 |  |
| src/mot_stay.c | OK | 0 |  |
| src/mot_swim.c | OK | 0 |  |
| src/mot_walk.c | OK | 0 |  |
| src/msgdrv.c | OK | 0 |  |
| src/nameent.c | OK | 0 |  |
| src/nandmgr.c | OK | 0 |  |
| src/npcdrv.c | OK | 0 |  |
| src/offscreen.c | OK | 0 |  |
| src/parse.c | OK | 0 |  |
| src/pausewin.c | OK | 0 |  |
| src/relmgr.c | OK | 0 |  |
| src/romfont.c | OK | 0 |  |
| src/search.c | OK | 0 |  |
| src/seq_game.c | OK | 0 |  |
| src/seq_gameover.c | OK | 0 |  |
| src/seq_load.c | OK | 0 |  |
| src/seq_load_sub.c | OK | 0 |  |
| src/seq_logo.c | OK | 0 |  |
| src/seq_mapchange.c | OK | 0 |  |
| src/seq_title.c | OK | 0 |  |
| src/seqdef.c | OK | 0 |  |
| src/seqdrv.c | OK | 0 |  |
| src/setup_data.c | OK | 0 |  |
| src/shadowdrv.c | OK | 0 |  |
| src/spmario.c | OK | 0 |  |
| src/spmario_snd.c | OK | 0 |  |
| src/sptexture.c | OK | 0 |  |
| src/swdrv.c | OK | 0 |  |
| src/system.c | OK | 0 |  |
| src/treasuremap.c | OK | 0 |  |
| src/windowdrv.c | OK | 0 |  |
| src/winmgr.c | OK | 0 |  |
| src/wpadmgr.c | OK | 0 |  |

## History: -fpermissive

The first version needed `-fpermissive` for 6 files (GCC stricter than Metrowerks). It was removed 2026-12-21: `evt_ac`, `filemgr`, `memory` are fixed by `platform/3ds/include/compat/spm/system.h` (assert macros), `charmwindow` and `mario_status` by `(void *)` casts and `rel/dan.c` by `DAN_STATIC`, all under `#ifdef __3DS__` (PENDING_DECOMP_CHANGES.md #6, #7); `rvl/vi.cpp` got two enum casts. All 143 files compile without the flag; `--permissive` remains only as an experiment switch.

## Header comparison: Petari (platform/3ds/include/revolution) against spm-decomp (spm-headers/include/wii)

2026-12-21. Method: the same `sizeof` compiled for ARM from each side (devkitARM, our flags) for every structure named in spm-headers' `wii/*.h` plus a few others. No path exists in both trees (spm uses `wii/`, Petari `revolution/`), so nothing was overwritten; the game code sees spm-headers, the copied `rvl/*.cpp` see Petari's.

**One structure used by SPM differed: `NANDCommandBlock`** (spm-headers 184 bytes = 0xB8 for EU0, Petari 188). Resolved 2026-12-21: our copy of `include/revolution/nand.h` drops Petari's trailing `simpleFlag` and static-asserts 0xB8; the copied `nand.cpp` never references the block (see PENDING_DECOMP_CHANGES.md, NAND).

Equal on both sides: DVDCommandBlock 48, DVDDir 12, DVDDirEntry 12, DVDFileInfo 60, GXColor 4, GXColorS10 8, GXLightObj 64, GXRenderModeObj 60, GXTexObj 32, GXTlutObj 12, KPADStatus 132, Mtx 48, NANDBanner 61600, NANDFileInfo 140, OSContext 712, OSMutex 24, OSThread 792, OSThreadLink 8, OSThreadQueue 8, OSTime 8, OSTick 4, Vec2 8, WPADInfo 24.

Only on one side (not comparable): spm only: DVDResult, EXIEcb, FstEntry, ImageHeader, KPADFsExt, MEM* (allocator, EXPHeap), PaletteHeader, RelHeader, TPLHeader, Vec3, Mtx34; Petari only: OSAlarm, OSCalendarTime, OSMessageQueue, OSMessage, NANDStatus, WPADStatus, Quaternion, Vec. Sizes equal does not prove field names or offsets equal; only sizes were compared.

Raw output: `reports/header-sizes.txt`.

## Wii side check (partial)

Files changed against master in src/rel/spm-headers/config/tools, preprocessed WITHOUT `__3DS__` (with `__MWERKS__` defined), compared with the text at the branch point (merge-base with master).

| File | Result |
|---|---|
| rel/dan.c | identical (46201 tokens) |
| rel/relf_01.c | identical (19191 tokens) |
| src/charmwindow.c | identical (4292 tokens) |
| src/eff_score.c | identical (8709 tokens) |
| src/evt_env.c | identical (16073 tokens) |
| src/hitdrv.c | identical (20001 tokens) |
| src/mario_status.c | identical (33513 tokens) |
| src/system.c | identical (6827 tokens) |

**All identical.**

This proves only that the preprocessed Wii source is the same. It does not replace building and checking the `main.dol` / `relF.rel` checksums.

## Wii build check on port/3ds (real build)

2026-12-21, tree `spm-decomp-port` (branch `port/3ds`, all decomp edits listed in PENDING_DECOMP_CHANGES.md, no `-fpermissive`).
Command: `python -I notes/tools/build.py --wii-check --root spm-decomp-port` (configure, full `ninja`, then `dtk shasum -c config/EU0/build.sha1`).

Result: `ninja exit 0`, **main.dol OK, relF.rel OK**. The first run (5 edits) and the second run (after the 6 further fixes: system.h shim, casts, `DAN_STATIC`) both passed.

Local-only inputs copied from `spm-decomp` (all ignored by git, none tracked): `orig/EU0/sys`, `orig/EU0/files`, `build/compilers`, `build/tools`.
