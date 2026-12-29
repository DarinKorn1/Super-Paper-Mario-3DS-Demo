# Boot path: from `main` to a working title screen (paper check)

Written 2026-12-20. Read-only study of `spm-decomp` master (EU0) and the build output in `build/EU0` (dtk asm and `report.json`, state of 2026-12-20 15:32).
Nothing built, edited or run; nothing in `spm-decomp` touched. Other notes read: `phase4-feasibility.md`, `galaxyctr-study.md`, `remeasure.md`, `resume.md`.
All counts come from a call graph built from the disassembly (`bl`/`b` targets and every `symbol@ha/@l/@sda21` reference, so function pointers passed
as arguments count) plus the status data of the repository. The scripts are in the session scratchpad, not in the repository; they can be re-run and kept in
`notes/tools/` if you want them.

## 1. Findings in short

1. **The title screen is a NW4R layout (`nw4r::lyt`).** `seqTitleInitLayout` (`seq_title.c`) loads `lyt/title.bin.<lang>`, builds a `Layout`, binds two `.brlan`
   animations and `Draw`s it every frame. The layout engine is **not decompiled and has no names** (only 9 `lyt` symbols exist; the rest of the engine is `func_802e....` to
   `func_8030....`, reached through vtables). Following vtables, the title layout needs about **238 undecompiled functions, 61,732 B** in that address range. This is the largest single dependency
   of the first milestone and is not visible in the "remaining work" counts.
2. **`spmarioInit` is a stub** (near-miss, 85.88%). It is the one boot function still a stub and it is mostly OS/VI/GX setup that the 3DS replaces anyway: write it by hand for the port.
3. **relF is not needed for the title screen.** No main.dol function on the path references a relF function. `relMain` only loads and links `relF.bin`
   and calls its `_prolog` (16,916 B, relF unit `relf_03`), which registers every map by calling `mapDataPtr` 468 times. `isRelLoaded` is called only by `seq_mapChangeMain`.
   (Section 3: what to replace.)
4. **The game code on the path (sets A+B below) is 662 functions, 289,704 B. 541 functions (133,344 B, 46% by size) are finished** (linked or exact).
   **121 functions (156,360 B) are not**: 98 near-misses, 22 huge deferred, 1 not attempted (`fsort`). After taking out what the 3DS replaces anyway
   (all of `spmario_snd`: 12 functions, 16,872 B, and `wpadMain`), **108 functions, 136,640 B remain** that someone has to write.
5. **The camera is the biggest hole** (16 functions, 27,816 B in `camdrv`, `cam_road`, `cam_shift`); then animation (`animdrv`, 13 functions, 22,284 B),
   which is needed for the logo and possibly the title.
6. **Skipping the logo shrinks the work** (suggested for milestone 1): the logo scene needs `seq_logoDisp` (huge, 3,136 B), `animPoseEntry` (huge, 2,380 B), the `msg`/`evt`
   machinery for the "hold the Remote sideways" script (`lbl_804e5280`, 30 function pointers), and TPL/LZ loading. A hand-written `spmarioInit` can start in `SEQ_TITLE` directly.
7. **Almost all the data on the path is raw** (section 5): .bss 79,980 B, .data 11,321 B, .rodata 63,384 B, .sbss 333 B, .sdata 369 B, .sdata2 2,320 B. Only a few hundred bytes are defined in C.
8. **GX needs 54 functions for the narrow path** (logo, title, camera draw, init) and 86 for the whole path; the title layout alone adds the TEV and vertex-format calls (section 6).
9. **Sound is isolated behind `spsnd*`** (17 functions called from the path, 4 direct `AI*`/`AX*` calls): a silent milestone is a no-op stub file (section 7).

## 2. The path, step by step

### 2.1 Entry and main loop (`src/main.c`, 26 lines, linked)

`main` calls `spmarioInit()` then `spmarioMain()` once, then loops forever: `DEMOBeforeRender` → `spmarioDisp` → `spmarioMain` → `DEMODoneRender`.
`spmarioDisp` only calls `camDraw()` (the draw is driven by camera entries, see 2.5). `__start` and the C runtime init are library (`Runtime.PPCEABI.H`, `__init_*`): replaced by the 3DS entry.

### 2.2 `spmarioInit` (not decompiled; asm read from the original build)

In order of the asm call list: `DEMOInit` (17 call sites; sets up VI, OS, the MEM heap `DemoUseMEMHeap`, the frame buffers, GX), then OS/VI/SC setup
(`OSGetResetCode`, `OSSetResetCallback`, `OSSetPowerCallback`, `SCGetAspectRatio/Language/ProgressiveMode`, `VIGetTvFormat/ScanMode/DTVStatus`, `VISetPostRetraceCallback(viPostCallback)`,
`VIWaitForRetrace`, `GXSetCopyClear`), creates and resumes the DVD check thread (`OSCreateThread(wiiDvdCheckThread)`, `OSResumeThread`), `DVDMgrInit`, `DVDSetAutoFatalMessaging`,
then the game init calls, all single, straight-line: `debugInit`, `smartInit` (heaps), `fileInit`, `sysInitMutex`, `sysRandInit`, `fontmgrInit`, `romFontInit`, `dispInit`, `camInit`, `lightInit`,
`msgInit`, `animInit`, `acInit`, `bgInit`, `caseInit`, `effInit`, `envInit`, `evtmgrInit`, `extInit`, `fadeInit`, `frameInit`, `hitInit`, `homebuttonInit`, `hudInit`, `iconInit`, `imgInit`,
`itemInit`, `mapInit`, `marioInit`, `mobjInit`, `nandInit`, `npcInit`, `offscreenInit`, `pausewinInit`, `pouchInit`, `relInit`, `shadowInit`, `spsndInit`, `sptextureInit`,
`swInit`, `winMgrInit`, `windowInit`, `wpadInit`, `seqInit_SPMARIO`, `seqSetSeq` (first sequence). Five of these init functions are near-misses (`camInit` 47.84%, `lightInit`, `marioInit`, `msgInit`, `spsndInit`); the rest are exact or linked.
Wii-specific game code that the port replaces: `viPostCallback`, `wiiDvdCheckThread`, `wiiRumbleCheck`, `resetButtonRestart`, `shutdownConsole`, `homeButtonRestart`, `returnToWiiMenu` (all in `spmario.c`, exact C; they drive reset/power/disc-cover/Remote-rumble logic).

### 2.3 `spmarioMain` (exact C, in `spmario.c`), every frame

`wpadMain` → `homebuttonMain` (if it returns false) → `seqMain`, `nandMain`, `sptextureMain`, `msgdrvMain`, `bgMain`, `shadowMain`, `animMain`, `camMain`, `windowMain`, `mapMain`, `hitMain`,
`evtmgrMain`, `hitRecalcMatrices`, `mapDisp`, `marioMain`, `pouchMain`, `mobjMain`, `fadeMain`, `frameMain`, `imgMain`, `lightMain`, `offscreenMain`, `itemMain`, `npcMain`, `caseMain`, `iconMain`,
`extMain`, `envMain`, `winMgrMain`, `hudMain`, `pausewinMain`, `acMain`, `effMain`, `relMain`; then `spsndMain`, then the reset/shutdown checks (`DVDGetDriveStatus`, `OSRestart`...).
`seqMain` runs the current sequence through the table `seq_data` (`seqdef.c`): logo → title → (game, map change, game over, load). Boot starts at the logo; `seq_logoMain` ends with `seqSetSeq(SEQ_TITLE)`.

**Sets used in the tables.** A = boot (`main`, `spmarioInit`) + logo/title sequence functions + `spmarioDisp`. B = the per-frame drivers that I judge to run real code at the title
(`wpadMain seqMain nandMain sptextureMain msgdrvMain camMain windowMain evtmgrMain fadeMain frameMain imgMain lightMain relMain spsndMain winMgrMain hudMain iconMain shadowMain animMain bgMain offscreenMain extMain effMain envMain`).
C = drivers whose work needs a map, Mario, NPCs or a menu (`mapMain mapDisp hitMain hitRecalcMatrices marioMain pouchMain mobjMain itemMain npcMain caseMain acMain pausewinMain homebuttonMain`).
**This split is a judgement from reading the first lines of each `*Main`, not a trace** (eight of C are stubs on master, so I could not read their guards). The title does call
`marioReset` and `marioPoseInit`, so `marioMain` may run real code (Mario on the title or logo): it is the first thing to confirm in Dolphin (section 9).

### 2.4 Logo and title

- `seq_logo` (logo): `seq_logoInit` loads the "hold sideways" TPL (`holdSidewaysTpl`, 18,256 B, `TPLBind`, `CXUncompressLZ`), `seq_logoMain` runs the event script `lbl_804e5280` (984 B, 30 function pointers: `evt_msg_print`, `evt_msg_select`, ...), fades, draws Mario's pose (`animPoseEntry`, `marioPoseInit`) and `seq_logoDisp` (huge, 60 inline FIFO writes). Ends with `seqSetSeq(SEQ_TITLE)`.
- `seq_title` (title, **linked**): `seq_titleInit` resets sound, configures the HUD (`func_8019be84`), `fadeEntry`, `marioReset`, **`seqTitleInitLayout`** (the NW4R layout above, loaded from the disc with `fileAllocf` + `CXUncompressLZ`, own MEM expanded heap),
  starts BGM. `seq_titleMain` waits for the fade (`fadeIsFinish`), then **`wpadGetButtonsPressed(0)` bit 8** (the A/Start-type button) → fade → `seqSetSeq(SEQ_LOAD)` (file select; not part of milestone 1); after 1,800 frames without input it fades and starts the intro (`seqSetSeq(SEQ_MAPCHANGE, "aa4_01")`).
  `dispEntry(CAM_ID_2D, 4, 1000.0, seqTitleDispCb, ...)` registers the draw; `seqTitleDisp` animates and draws the layout, and blinks the "push" pane through its `Material`.
  **"Responding to input" therefore needs: `wpadGetButtonsPressed`, `fadeEntry/fadeIsFinish`, `seqSetSeq` and the next sequence's `Init` not crashing** (or a stub `seq_load` that shows nothing).

### 2.5 Drawing

`camDraw` (called from `spmarioDisp`) walks the camera list and runs the `dispEntry` callbacks queued during the frame in camera/order (`dispdrv`, `camdrv`). Callbacks expected at the title (from the static graph, not traced) are
`seqTitleDispCb`, the fade overlay (`fadeMain`/`fadeDisp`), `shadowDisp` (queued every frame by `shadowMain`: 8 entries, `strncmp(gp->mapName, ...)`), `animPaperPoseDisp`, `hudDisp` and anything `windowMain`/`winMgrMain`/`iconMain`/`frameMain` queue.
Setup for each camera is `GXSetViewport/Scissor/Projection/ZMode/BlendMode/...` (30 GX call sites, 11 distinct, in the `camDraw` subtree).

### 2.6 NAND, DVD, heap (what boot touches)

- Heaps: `DEMOInit` creates a MEM expanded heap; the game's own allocators `smartInit`, `__memAlloc`, `memClear` are linked. `MEMCreateExpHeapEx`, `MEMAllocFromExpHeapEx`, `MEMAllocFromAllocator` are library.
- DVD: `DVDMgrInit` and `dvdmgr.c` (linked) sit on `DVDConvertPathToEntrynum`, `DVDOpen`, `DVDReadAsyncPrio`; `filemgr.c` (linked) is the file layer used by the title (`fileAllocf`, `fileAsyncf`).
- NAND: `nandInit` (linked) and `nandMain` (exact) run every frame; they reference `lz_saveImagesTpl` (20,567 B, the save banner images) and the `NAND*Async` family. A port that reports "no save" is enough for milestone 1.

## 3. What the REL loader does, and what the 3DS replaces

`relMain` (`relmgr.c`, linked) runs every frame until `wp->loaded`:

| Step | What it does | 3DS replacement |
|---|---|---|
| 1 | Looks for `<DVDRoot>/rel/relF.bin` (LZ-compressed), else `relF.rel`, with `DVDConvertPathToEntrynum`, loads it with `fileAsyncf`/`fileAllocf` | Not needed: relF is linked into the program |
| 2 | Decompresses with `CXGetCompressionHeader` + `CXUncompressLZ` into a `HEAP_MAIN` block (or copies the plain `.rel`) | Not needed |
| 3 | Allocates and clears the REL's bss (`relFile->bssSize`) | relF's globals are ordinary `.bss` in the port |
| 4 | `OSLink(relFile, bss)`: resolves relocations against main.dol, so relF code can call game functions and game code can call into relF | Done by the linker (the gap: relF functions have `func_80c4....` names; they need real symbols, `relf_00..04` are asm only) |
| 5 | `relFile->prolog()`: relF's `_prolog` (16,916 B) calls `mapDataPtr` 468 times and writes 447 data addresses into the map table (the map list lives in relF's data) | Port version `relfInit()` that fills the map table directly (a loop over data, no decompilation needed if the table is converted as data) |
| 6 | Sets `loaded = true`; `isRelLoaded` is read only by `seq_mapChangeMain` | `relMain` becomes "set loaded"; the title never needs the REL's functions |

For milestone 1 `relMain` is a no-op that sets `loaded = true`. relF matters at the first map change (section 8, after the title).

## 4. Status of every function on the path

Status names: **linked** = file marked `Matching` and linked; **exact** = 100% and values checked in a `NonMatching` file; **near-miss** = stub on master with a `wip/` branch (percent is "Line %" from `notes/remeasure.md`; `-` means the branch does not build or is not applied on current master);
**not attempted**; **huge/deferred** = over 2,044 B, no `wip/` branch; **unsplit gap** = no source file; **library/SDK** = Wii SDK, MSL, NW4R, Bluetooth and similar code (`library tail` after `0x80256728` and the runtime units); **library (runtime/libc)** = `memcpy`, `memset`, `strlen`, `__div2i`..., which are unnamed-unit gap functions but are runtime code.
Cells are functions / bytes. (Sets: section 2.3. The library/SDK count for the boot set is large because `DEMOInit`, `VIInit` and the Bluetooth/WPAD init chains are reached from `spmarioInit`; what matters is the boundary in section 4.3.)

| Set | linked | exact | near-miss | not attempted | huge/deferred | unsplit gap | library/SDK | library (runtime/libc) |
|---|---|---|---|---|---|---|---|---|
| A. Core: boot + logo/title + draw | 68 / 26,560 | 173 / 39,148 | 46 / 37,744 | 1 / 1,456 | 10 / 28,532 | 0 / 0 | 1720 / 457,120 | 19 / 3,116 |
| B. Active per-frame drivers (added) | 173 / 29,972 | 127 / 37,664 | 52 / 51,360 | 0 / 0 | 12 / 37,268 | 0 / 0 | 59 / 8,628 | 0 / 0 |
| A+B (title path) | 241 / 56,532 | 300 / 76,812 | 98 / 89,104 | 1 / 1,456 | 22 / 65,800 | 0 / 0 | 1779 / 465,748 | 19 / 3,116 |
| C. Gated world/pause/HOME (added) | 42 / 10,568 | 731 / 184,768 | 320 / 250,896 | 2 / 860 | 51 / 197,928 | 155 / 67,744 | 154 / 41,648 | 0 / 0 |
| A+B+C (static upper bound) | 283 / 67,100 | 1031 / 261,580 | 418 / 340,000 | 3 / 2,316 | 73 / 263,728 | 155 / 67,744 | 1933 / 507,396 | 19 / 3,116 |

### 4.1 Totals for the title path (A+B, game code only)

- **662 game functions, 289,704 B. Finished: 541 functions, 133,344 B. Not finished: 121 functions, 156,360 B** (98 near-miss, 22 huge, 1 not attempted).
- Of the 121 not finished: sound `spmario_snd` 12 functions (16,872 B) are replaced by stubs; `wpadMain` (2,848 B, huge) is replaced by the platform's input layer; **108 functions, 136,640 B remain.** They split as:
  - near-misses **at 85% or better**: 16 functions, 13,296 B (mostly register or ordering differences; usable as they are for a port that does not need exact matches);
  - near-misses **below 85%**: 36 functions, 30,184 B;
  - near-misses **whose branch does not build or is not applied** (no usable percent): 37 functions, 39,028 B (`cam3dMain`, `mapSetMaterialTev` 10,212 B, `hudMain`, `msgdrvMain`, `camMain`...);
  - huge: **18 functions, 52,676 B**: `animPoseMain` 5,180, `hudDisp` 3,612, `func_8019b0dc` 3,496, `func_800513d0` 3,464, `renderProc` 3,420, `iconGX` 3,344, `func_80050684` 3,172, `seq_logoDisp` 3,136, `func_8004fa9c` 3,048, `func_80052734` 2,660, `func_8006a3ac` 2,544, `animPoseEntry` 2,380, `animPaperPoseDispSub` 2,336, `fadeMain` 2,272, `func_8004ec64` 2,264, `animPoseRefresh` 2,216, `func_800603b0` 2,072, `func_80075b40` 2,060;
  - 1 not attempted: `fsort` (`system.c`, 1,456 B).
- **Unsplit gaps:** none of the 19 gap functions on the path is game code; they are runtime routines (`memcpy`, `memset`, `strlen`, `__div2i`, `__cvt_*`, `__va_arg`, `__throw_catch_compare`, ...). The game-code gaps (155 functions, 67,744 B, effects and similar) are only in the gated set C.

### 4.2 Not-finished functions by unit (A+B)

`[A]` marks functions in the core set (boot, logo/title, draw); unmarked ones come from the per-frame drivers (B). Total 156,360 B (the sum of the table; it includes sound and `wpadMain`).

| Unit | Fns | Bytes | Functions (bytes, %) |
|---|---|---|---|
| `animdrv` | 13 | 22,284 | `animPoseMain` 5,180 (huge); `renderProc` 3,420 (huge); `animPoseEntry` 2,380 (huge) [A]; `animPaperPoseDispSub` 2,336 (huge); `animPoseRefresh` 2,216 (huge) [A]; `_animPoseDrawMtx` 1,888 does not build; `animSetMaterial_Texture` 1,644 82.18%; `animPoseRelease` 1,012 95.27% [A]; `dispProc` 948 does not build; `animGroupBaseAsync` 328 does not build [A]; `animSetMaterial_ChangeTexture` 324 does not build; `textureGroupEntry` 320 does not build [A]; `func_8004cfa8` 288 does not build |
| `spmario_snd` | 12 | 16,872 | `spsndSFXMain` 5,960 (huge); `__spsndSFXOn` 2,264 (huge) [A]; `spsndBGMMain` 2,052 (huge); `func_80238b04` 1,484 75.69%; `func_80237bd0` 1,256 91.45% [A]; `spsndBGMOn_f_d` 1,124 85.06% [A]; `spsndENVMain` 836 59.83%; `spsndInit` 664 95.88% [A]; `func_802388f4` 528 95.77%; `func_802380b8` 404 46.53% [A]; `func_8023ce20` 244 71.88% [A]; `func_80237a10` 56 does not build [A] |
| `cam_road` | 6 | 14,000 | `func_800513d0` 3,464 (huge) [A]; `func_80050684` 3,172 (huge) [A]; `func_8004fa9c` 3,048 (huge) [A]; `func_80052734` 2,660 (huge) [A]; `func_80052158` 888 81.71% [A]; `func_80053d1c` 768 73.71% [A] |
| `mapdrv` | 4 | 12,648 | `mapSetMaterialTev` 10,212 does not build; `spline_maketable` 1,516 76.07%; `func_8007eff0` 460 86.89%; `func_8007ee24` 460 86.89% |
| `camdrv` | 8 | 11,992 | `cam3dMain` 4,688 does not build [A]; `func_80055ce0` 3,176 does not build [A]; `camMain` 1,260 not applied; `camInit` 1,020 47.84% [A]; `func_8005885c` 696 does not build; `func_80058404` 664 does not build [A]; `func_80056948` 280 does not build [A]; `func_80055c10` 208 does not build [A] |
| `hud` | 4 | 9,516 | `hudDisp` 3,612 (huge); `func_8019b0dc` 3,496 (huge); `hudMain` 1,428 does not build; `hudUpdateStats` 980 83.91% |
| `shadowdrv` | 10 | 6,468 | `shadowDisp` 1,688 25.17%; `shadowCharShadowDisp_Projection` 1,068 97.01%; `cylinderShadowDraw` 860 75.88%; `shadowCharShadowDisp_Collision` 628 35.19%; `projShadowEnd` 564 86.58%; `depthShadowEnd` 492 88.98%; `cylinder` 424 does not build; `shadowEntry` 364 24.73%; `shadowCharShadowInit` 232 not applied [A]; `shadowGetDepthShadowColor` 148 24.32% |
| `framedrv` | 6 | 6,420 | `func_8006a3ac` 2,544 (huge); `func_80069b8c` 1,572 does not build; `func_80067c94` 1,040 49.46%; `func_8006a1b0` 508 does not build; `func_800680a4` 432 does not build; `func_80069a48` 324 does not build |
| `fontmgr` | 8 | 5,320 | `FontDrawMessageMtx` 1,928 38.92% [A]; `_JUTFont_DrawPos` 1,192 -9.57% [A]; `FontGetMessageWidthLine` 848 75.86% [A]; `HSV2RGB` 496 60.15% [A]; `JUTFont_CodeToGlyph` 368 does not build [A]; `FontDrawStart` 224 25.42% [A]; `FontDrawStart_alpha` 216 does not build; `func_801a2ec4` 48 does not build [A] |
| `eff_sub` | 5 | 4,964 | `func_800603b0` 2,072 (huge); `func_8005bf88` 1,268 85.97%; `func_8006002c` 900 92.09%; `func_8005fc64` 544 64.33%; `func_8005ff78` 180 78.0% |
| `icondrv` | 2 | 4,668 | `iconGX` 3,344 (huge) [A]; `iconNumberDispGx` 1,324 65.82% |
| `imgdrv` | 3 | 4,632 | `func_80075b40` 2,060 (huge); `func_80075554` 1,516 89.87%; `func_80077240` 1,056 does not build |
| `fadedrv` | 2 | 4,312 | `fadeMain` 2,272 (huge); `fadeEntry` 2,040 68.36% [A] |
| `bgdrv` | 2 | 3,424 | `func_8004ec64` 2,264 (huge); `bgMain` 1,160 78.48% |
| `seq_logo` | 1 | 3,136 | `seq_logoDisp` 3,136 (huge) [A] |
| `wpadmgr` | 1 | 2,848 | `wpadMain` 2,848 (huge) [A] |
| `himo` | 2 | 2,484 | `func_801a5834` 1,432 56.27%; `func_801a5418` 1,052 48.33% |
| `envdrv` | 2 | 2,460 | `func_80064014` 1,700 does not build; `envMain` 760 73.98% |
| `mario_hit` | 1 | 1,832 | `func_80131ee8` 1,832 85.89% [A] |
| `cam_shift` | 2 | 1,824 | `func_80054080` 1,796 42.27% [A]; `func_80054784` 28 does not build [A] |
| `spmario` | 1 | 1,788 | `spmarioInit` 1,788 85.88% [A] |
| `winmgr` | 2 | 1,768 | `winMgrDisp` 1,004 61.28%; `winMgrSeq` 764 84.18% |
| `romfont` | 2 | 1,696 | `romFontPrintGX` 1,288 not applied [A]; `romFontGetWidth` 408 not applied [A] |
| `system` | 1 | 1,456 | `fsort` 1,456 (not attempted) [A] |
| `msgdrv` | 6 | 1,432 | `msgdrvMain` 488 does not build; `msgInit` 376 52.13% [A]; `msgSearch` 216 does not build; `msgGetCommand` 160 79.59% [A]; `msgPreLoad` 120 66.67% [A]; `msg_compare` 72 80.0% |
| `parse` | 3 | 1,408 | `parseGet1Next` 840 does not build [A]; `parsePush` 436 86.29% [A]; `getTag` 132 80.56% [A] |
| `mario` | 2 | 1,324 | `marioInit` 788 81.19% [A]; `marioReset` 536 79.86% [A] |
| `lightdrv` | 2 | 1,112 | `lightGetNearObj` 676 88.6% [A]; `lightInit` 436 81.65% [A] |
| `dispdrv` | 2 | 552 | `func_8005bd04` 468 71.79% [A]; `func_8005bf08` 84 does not build |
| `search` | 1 | 456 | `func_802498f4` 456 does not build [A] |
| `treasuremap` | 1 | 360 | `func_8019beb4` 360 not applied [A] |
| `itemdrv` | 1 | 344 | `itemTypeNameToId` 344 90.32% [A] |
| `levelupwindow` | 1 | 304 | `func_801817b8` 304 88.76% |
| `offscreen` | 1 | 176 | `offscreenNameToId` 176 89.8% |
| `acdrv` | 1 | 80 | `acIsRunning` 80 does not build |

### 4.3 Library boundary: what the platform layer must provide

Library or SDK functions called **directly from game code** on the path (A+B): **278 distinct**. "GalaxyCTR has" means a definition of that name in `galaxyctr-beta/platform/3ds/rvl/` or in the decompiled SDK files it reuses (name match only; the signature was not compared).

| Family | Distinct | Call sites | GalaxyCTR has | Missing in GalaxyCTR |
|---|---|---|---|---|
| GX | 86 | 2890 | 0 | `GXBegin` `GXCallDisplayList` `GXClearBoundingBox` `GXClearVtxDesc` `GXCopyTex` `GXGetProjectionv` `GXGetScissor` `GXGetTexBufferSize` `GXGetTexObjFmt` `GXGetTexObjHeight` `GXGetTexObjWidth` `GXGetViewportv` `GXInitLightAttn` `GXInitLightColor` ... |
| unnamed func_ (sound lib, nw4r) | 32 | 60 | 0 | `func_802f4d0c` `func_802f54a0` `func_802f56d8` `func_802f5d64` `func_802fa8e4` `func_802fa8f4` `func_802fa928` `func_802fbf10` `func_802fc1f8` `func_802fc280` `func_802fcec0` `func_802fceec` `func_802fd018` `func_802fecb8` ... |
| OS | 28 | 62 | 19 | `OSGetFontEncode` `OSGetFontTexel` `OSGetMEM1ArenaHi` `OSGetMEM1ArenaLo` `OSGetResetCode` `OSLink` `OSLoadFont` `OSSetMEM1ArenaLo` `OSSetResetCallback` |
| matrix/vector | 27 | 2855 | 21 | `C_MTXFrustum` `C_MTXLightFrustum` `PSMTX44MultVec` `PSMTXInvXpose` `PSMTXRotRad` `PSVecMag` |
| MSL/other named | 25 | 1054 | 3 | `PPCHalt` `QUATMtx` `acos` `atan2` `bsearch` `cos` `floor` `fmod` `memcmp` `memmove` `pow` `printf` `sin` `sprintf` ... |
| KPAD/WPAD | 18 | 29 | 12 | `KPADCalibrateDPD` `KPADDisableDPD` `KPADEnableDPD` `KPADSetFSStickClamp` `WPADIsDpdEnabled` `WPADIsMotorEnabled` |
| NAND | 11 | 37 | 2 | `NANDChangeDirAsync` `NANDCheckAsync` `NANDCreateAsync` `NANDDeleteAsync` `NANDReadAsync` `NANDSafeCloseAsync` `NANDSafeOpenAsync` `NANDSeekAsync` `NANDWriteAsync` |
| VI | 10 | 58 | 7 | `VIGetScanMode` `VISetTimeToDimming` `VISetVSyncTimingTest` |
| MEM | 9 | 26 | 7 | `MEMFindContainHeap` `MEMGetSizeForMBlockExpHeap` |
| DVD | 7 | 13 | 6 | `DVDSetAutoFatalMessaging` |
| AX/AI | 4 | 4 | 2 | `AXInit` `AXQuit` |
| nw4r (named) | 4 | 8 | 0 | `Attach__Q34nw4r3lyt19ArcResourceAccessorFPvPCc` `GetFrameSize__Q34nw4r3lyt13AnimTransformCFv` `GetLayoutRect__Q34nw4r3lyt6LayoutFv` `Panic__Q24nw4r2dbFPCce` |
| runtime | 4 | 5 | 0 | `__ct__Q34nw4r3lyt19ArcResourceAccessorFv` `__ct__Q34nw4r3lyt6LayoutFv` `__throw` `__unexpected` |
| DEMO | 4 | 66 | 0 | `DEMOBeforeRender` `DEMODoneRender` `DEMOGetRenderModeObj` `DEMOInit` |
| SC | 3 | 13 | 3 | none |
| CX | 3 | 21 | 0 | `CXGetCompressionHeader` `CXGetUncompressedSize` `CXUncompressLZ` |
| TPL | 3 | 46 | 2 | `TPLGetGXTexObjFromPalette` |

The unnamed `func_802f....`-`func_8031....` group is the sound library and the NW4R layout/font code; the sound part disappears with the stubs of section 7. The hidden NW4R layout dependency is section 6.2.
**Wii-only game code on the path replaced by the platform:** `wpadMain` (input), the whole of `spmario_snd`, `homebuttonMain`/`homebuttonDisp` (the HOME menu belongs to the 3DS), `viPostCallback`, `wiiDvdCheckThread`, `wiiRumbleCheck`.

### 4.4 Units on the path with their function counts

(L = linked, E = exact, nm = near-miss, na = not attempted. Game units only.)

acdrv (2 E, 1 nm); animdrv (33 E, 8 nm, 5 huge); bgdrv (2 E, 1 nm, 1 huge); cam_road (2 nm, 4 huge, 6 E); cam_shift (2 nm, 1 E); camdrv (8 nm, 15 E); casedrv (1 E); charmwindow (3 E); charpixlitemwin (1 E); debug (3 L); dispdrv (7 E, 2 nm); dvdmgr (8 L); eff_sub (4 nm, 1 huge); effdrv (5 E); envdrv (5 E, 2 nm); evt_door (1 E); evt_img (1 E); evt_msg (1 E); evtmgr (24 L); evtmgr_cmd (129 L); extdrv (3 E); fadedrv (5 E, 1 nm, 1 huge); fairy (3 E); filemgr (14 L); fontmgr (5 E, 8 nm); framedrv (2 E, 5 nm, 1 huge); guide (1 E); gxsub (2 E); himo (2 nm); hitdrv (8 E); homebuttondrv (5 E); hud (2 E, 2 nm, 2 huge); icondrv (7 E, 1 huge, 1 nm); imgdrv (13 E, 2 nm, 1 huge); itemdrv (1 E, 1 nm); levelupwindow (2 E, 1 nm); lightdrv (2 nm, 5 E); main (1 L); mapdrv (10 E, 4 nm); mario (2 nm, 16 E); mario_fairy (2 E); mario_hit (1 nm); mario_motion (3 E); mario_pouch (12 L); mario_sbr (1 E); mario_status (4 E); memory (11 L); mobjdrv (1 E); mot_fairy_other (2 E); mot_slit (2 E); msgdrv (6 nm, 4 E); nandmgr (11 L); npcdrv (1 E); offscreen (7 E, 1 nm); parse (4 E, 3 nm); pausewin (1 E); relmgr (2 L); romfont (3 E, 2 nm); search (1 E, 1 nm); seq_logo (3 E, 1 huge); seq_title (6 L); seqdrv (4 L); shadowdrv (24 E, 10 nm); spmario (1 nm, 8 E); spmario_snd (9 nm, 23 E, 3 huge); sptexture (5 L); swdrv (11 L); system (16 E, 1 na); treasuremap (1 nm); windowdrv (5 E); winmgr (2 E, 2 nm); wpadmgr (9 E, 1 huge)

## 5. Data used by the path

Objects referenced directly by the path's functions (A+B), from the dtk asm of each unit. "Raw" means the object is only in the disassembled data blocks (`.rodata`/`.data` of `auto_*` splits)
or is only declared `extern lbl_...` in C, so it is **not C**. Sizes include everything reached, shared tables whole. Pointer tables are not followed.

| Section | Kind | Objects | Bytes |
|---|---|---|---|
| `.bss` | C-defined | 10 | 58,936 |
| `.bss` | raw: only extern in C | 4 | 6,024 |
| `.bss` | raw: unsplit .data/.rodata block | 26 | 15,020 |
| `.data` | C-defined | 4 | 540 |
| `.data` | raw: only extern in C | 12 | 1,460 |
| `.data` | raw: unsplit .data/.rodata block | 48 | 9,321 |
| `.rodata` | raw: only extern in C | 19 | 22,500 |
| `.rodata` | raw: unsplit .data/.rodata block | 83 | 40,884 |
| `.sbss` | C-defined | 23 | 78 |
| `.sbss` | raw: only extern in C | 3 | 16 |
| `.sbss` | raw: unsplit .data/.rodata block | 41 | 239 |
| `.sdata` | C-defined | 13 | 52 |
| `.sdata` | raw: only extern in C | 4 | 20 |
| `.sdata` | raw: unsplit .data/.rodata block | 49 | 297 |
| `.sdata2` | raw: only extern in C | 135 | 376 |
| `.sdata2` | raw: unsplit .data/.rodata block | 645 | 1,944 |

Totals: .bss 79,980 B, .data 11,321 B, .rodata 63,384 B, .sbss 333 B, .sdata 369 B, .sdata2 2,320 B. `.bss`/`.sbss` are zero-initialised (no raw data). **Initialised data to convert: about 77 KB**, of which `.rodata` is 63 KB. It is dominated by a few blobs; the rest is strings, jump tables and float constants (`.sdata2`: 2,320 B in about 780 objects):

| Object | Section | Bytes | Where |
|---|---|---|---|
| `lz_saveImagesTpl` | `.rodata` | 20,567 | nandmgr.s |
| `holdSidewaysTpl` | `.rodata` | 18,256 | auto_06_80349538_rodata.s |
| `ag2tg` | `.rodata` | 9,416 | auto_06_80349538_rodata.s |
| `itemDataTable` | `.data` | 3,427 | auto_07_803F5CE0_data.s |
| `homeButtonNotAllowedTpl` | `.rodata` | 2,128 | auto_06_80349538_rodata.s |
| `treasureMapText` | `.rodata` | 1,824 | auto_06_80349538_rodata.s |
| `lbl_80326828` | `.rodata` | 1,640 | auto_06_80326378_rodata.s |
| `lbl_804e5280` | `.data` | 984 | auto_07_804E5280_data.s |
| `lbl_803241f0` | `.rodata` | 984 | auto_06_8031BF80_rodata.s |
| `lbl_8042a550` | `.data` | 840 | spmario.s |
| `lbl_80408540` | `.data` | 814 | auto_07_80406D28_data.s |
| `lbl_804062a0` | `.data` | 736 | auto_07_803F5CE0_data.s |

- Event scripts: only `lbl_804e5280` (logo script, 984 B, 30 function pointers, all `exact`/`linked`). Skipping the logo removes it. No relF data is used.
- Table of function pointers outside the set found in reached data: `seq_data` (the sequence table, 72 B, 12 pointers; needs the other sequences' functions to exist, or stubs), `lbl_80426bb8` (Mario motion table, 624 B, from `marioChgMotSub`), `lz_saveImagesTpl`.
- Files read at run time (not in the binary): `lyt/title.bin.<lang>` (LZ, NW4R layout archive), `wicon.tpl`, `wicon.bin` (HUD icons), message files, fonts, the sequence TPLs.
  These are disc files for the converter, not `.data`.
- Needed conversions: big-endian to little-endian for the `.sdata2` floats, `.rodata` jump tables (the compiler rebuilds them), strings (bytes, unchanged), and the TPL headers (`holdSidewaysTpl`, `lz_saveImagesTpl` keep their texel data as is).

## 6. GX subset

### 6.1 Calls from game code (static call sites in the asm, not counting calls inside library code)

**Narrow path (logo + title + camera draw + init): 54 distinct functions, 274 call sites:**
GXSetVtxAttrFmt 15, GXSetVtxDesc 15, GXSetZMode 13, GXSetAlphaCompare 12, GXSetBlendMode 12, GXSetZCompLoc 12, GXSetTevColor 10, GXSetChanCtrl 9, GXSetTevOrder 9, GXSetTevColorIn 8, GXBegin 7, GXLoadPosMtxImm 7, GXSetNumChans 7, GXSetProjection 7, GXSetTexCoordGen2 7, GXClearVtxDesc 6, GXLoadTexObj 6, GXSetChanMatColor 6, GXSetCullMode 6, GXSetCurrentMtx 6, GXSetNumTevStages 6, GXSetNumTexGens 6, GXSetTevAlphaIn 6, GXSetTevAlphaOp 6, GXSetTevColorOp 6, GXGetTexBufferSize 5, GXGetTexObjHeight 5, GXSetFog 5, GXGetTexObjWidth 4, GXInitTexObjLOD 4, GXInitLightColor 3, GXInitLightPos 3, GXInitTexObj 3, GXLoadLightObjImm 3, GXLoadTexMtxImm 3, GXSetScissor 3, GXSetTevOp 3, GXInitLightAttn 2, GXSetAlphaUpdate 2, GXSetTevSwapMode 2, GXGetProjectionv 1, GXInitLightDir 1, GXInitLightDistAttn 1, GXInitLightSpot 1, GXReadDrawSync 1, GXSetChanAmbColor 1, GXSetColorUpdate 1, GXSetCopyClear 1, GXSetDrawSync 1, GXSetTevDirect 1, GXSetTevKColor 1, GXSetTevKColorSel 1, GXSetViewport 1, GXSetZScaleOffset 1.

**Added by the rest of the title path (A+B), not in the narrow set:**
GXSetArray 19, GXCallDisplayList 10, GXSetTexCopyDst 10, GXCopyTex 9, GXPixModeSync 9, GXSetTexCopySrc 9, GXClearBoundingBox 6, GXReadBoundingBox 6, GXSetProjectionv 6, GXSetTevKAlphaSel 6, GXSetTevSwapModeTable 6, GXGetViewportv 5, GXGetScissor 4, GXSetNumIndStages 4, GXInvalidateTexAll 3, GXSetLineWidth 3, GXLoadNrmMtxImm 2, GXSetZTexture 2, GXGetTexObjFmt 1, GXInitTexObjCI 1, GXInitTexObjData 1, GXInitTexObjFilter 1, GXInitTexObjWrapMode 1, GXInitTlutObj 1, GXInvalidateVtxCache 1, GXLoadTlut 1, GXProject 1, GXSetIndTexCoordScale 1, GXSetIndTexMtx 1, GXSetIndTexOrder 1, GXSetTevColorS10 1, GXSetTevIndWarp 1.

Notes:
- Inline FIFO writes (`GXPosition3f32`, `GXColor`, `GXTexCoord2f32`... are inlines that store to the GX FIFO): 854 write instructions on the title path, in 21 functions. The big ones: `windowDispGX2_Waku_col` 180 (exact), `shadowCharShadowDisp_Projection` 112,
  `iconGX` 72 (huge), `seq_logoDisp` 60 (huge), `func_8006a3ac` 54 (huge, `framedrv`), `renderProc` 48 (huge, `animdrv`), `_JUTFont_DrawPos` 44, `func_8004ec64` 40 (huge, `bgdrv`). The immediate-mode layer must support
  `GXBegin` with quads, triangles and strips, position/colour/texcoord in f32, u8 colour and s16 forms.
- The first version of the layer can be driven by the order above: viewport/scissor/projection/Z/blend/alpha/cull/colour-update (camera setup), `GXSetVtxDesc/AttrFmt/ClearVtxDesc`, the TEV stage family (`GXSetTevOrder`, `ColorIn/AlphaIn/ColorOp/AlphaOp`, `SetTevOp`, `SwapMode`), `GXLoadTexObj/InitTexObj`, `GXLoadPosMtxImm/SetCurrentMtx`, `GXBegin`.
  `GXSetTevOrder` (73 sites) and the four TEV in/op functions (about 65 each) are the most used: **the TEV is the heart of the layer**, as it is in GalaxyCTR (`tev_compile.cpp`).

### 6.2 The title's NW4R layout adds GX through undecompiled code

`seqTitleDisp` calls `Layout::Draw`, which runs inside the library (about 238 functions, 61,732 B in the nw4r range `0x802e....`-`0x8030....`). From those functions the GX calls are:
GXSetVtxAttrFmt 21, GXSetVtxDesc 21, GXSetChanCtrl 15, GXSetTevOrder 15, GXSetTevAlphaIn 11, GXSetTevColorIn 11, GXSetTevSwapModeTable 11, GXSetTevSwapMode 9, GXSetBlendMode 8, GXSetNumTevStages 8, GXSetTevDirect 8, GXClearVtxDesc 7, GXSetNumChans 7, GXSetNumIndStages 7, GXSetNumTexGens 7, GXSetTexCoordGen2 7, GXSetFog 6, GXSetZTexture 6, GXSetTevAlphaOp 5, GXSetTevColorOp 5, GXSetTevKColor 4, GXSetTevOp 4, GXInitTexObj 3, GXSetTevColorS10 3, GXSetTevKAlphaSel 3, GXSetTevKColorSel 3, GXBegin 2, GXInitTexObjLOD 2, GXLoadTexObj 2, GXSetAlphaCompare 2, GXSetTevColor 2, GXSetTevIndirect 2, GXGetTexObjTlut 1, GXInitTexObjCI 1, GXInitTexObjTlut 1, GXInitTlutObj 1, GXLoadPosMtxImm 1, GXLoadTexMtxImm 1, GXLoadTexObjPreLoaded 1, GXLoadTlut 1, GXReadDrawSync 1, GXSetChanMatColor 1, GXSetCurrentMtx 1, GXSetDrawSync 1, GXSetIndTexCoordScale 1, GXSetIndTexMtx 1, GXSetIndTexOrder 1, GXSetProjection 1.
New compared with the narrow list above: GXGetTexObjTlut, GXInitTexObjCI, GXInitTexObjTlut, GXInitTlutObj, GXLoadTexObjPreLoaded, GXLoadTlut, GXSetIndTexCoordScale, GXSetIndTexMtx, GXSetIndTexOrder, GXSetNumIndStages, GXSetTevColorS10, GXSetTevIndirect, GXSetTevKAlphaSel, GXSetTevSwapModeTable, GXSetZTexture. These include `GXSetTevIndirect`/`SetTevDirect` and `GXSetNumIndStages` (indirect texturing), `GXSetTevSwapModeTable` (11 sites), `GXSetTevColorS10`, `GXInitTexObjTlut`/`GXLoadTlut` (palette textures).
**Implication:** the title screen needs an NW4R layout engine, not only GX. Two ways, to decide before the milestone starts: (a) decompile `nw4r::lyt` (about 238 functions, but there is also the `ut` font part); (b) take Petari's `src/nw4r` and `libs/nw4r` (CC0, compiled by GalaxyCTR) if the version is compatible
(not checked: layout/Pane struct layouts and `brlyt` versions must match what SPM's files use). Either way the layout materials go through a TEV-to-combiner compiler, which GalaxyCTR already has (`tev_compile.cpp`, MIT).

## 7. Sound: what a silent milestone must stub

Game-side wrapper (`spmario_snd.c`), the only sound API the rest of the game sees. Functions called from the title path (A+B) and the number of static call sites over the whole static scope:
`spsndSFXOn` 111, `spsndSFX_flagOn` 29, `spsndSFXOff` 9, `spsndBGMOff_f_d_alt` 9, `spsndBGMOn` 8, `spsndExit` 6, `spsndClearFlag` 6, `spsndSFXOnVol` 5, `func_8023dc90` 3, `func_8023b38c` 3,
`spsndSFX_chkName` 2, `spsndSFX_chk` 2, `spsndSetSFXReverbMode` 1, `spsndMain` 1, `spsndInit` 1, `spsndGetFlag` 1, `func_8023ce20` 1.
Added by the gated set C (world, pause): `spsndSFXOn_3D`, `spsndPause`, `spsndUnpause`, `spsndSetFlag`, `spsndBGMOff`, `spsndGetSFXEntry`, `spsndSetSfxPlayerPos`, `spsndSFX_vol`, `spsndSFX_pit`, `spsndSFXOn_UnkEffect`, `func_8023d0dc`, `func_8023b77c`, `func_8023cfe8`, `func_8023ce1c`, `func_8023b680`, `func_8023cc98`, `func_8023dda4`.
Direct library calls from game code: `AIInit`, `AIRegisterDMACallback` (in `spmarioInit`), `AXInit`, `AXQuit`. Everything else in the sound subtree sits below these functions (the unnamed `func_802f....`-`func_8031....` AX and NW4R snd code) and goes away with the stubs.

Rules for the stub file: every function above returns 0 or does nothing, **except** the query functions that other code may wait on: `spsndGetFlag` (called by `seq_logoMain`), `spsndSFX_chk`, `spsndSFX_chkName` and `spsndBGMOn` return values: return 0 and check that no loop on the path waits for a sound to start or end.
The title itself plays `BGM_EVT_TITLE1` (`spsndBGMOn`) and `SFX_SYS_PRESS_START1` (`spsndSFXOn`), nothing else needs to be heard. No sound file is read when these are stubbed.

## 8. Priority order when decompilation resumes

This is a proposal. **"Exact" is not needed for the port**: a function that is functionally right (a near-miss of 85% or more, or a hand-written version) is enough, so the matching rules (attempt caps, good-enough stop at 98%) can be relaxed on the path.

| Priority | What | Size | Why first |
|---|---|---|---|
| P0 | **Platform rewrites, not decompilation:** `spmarioInit` (start in `SEQ_TITLE`), `relMain` (no-op), `wpadMain`+`wpadGetButtonsPressed` glue, `spmario_snd` stub file, Wii-only functions in 2.2, `homebuttonMain`. Choose the nw4r layout route (6.2). | `spmario_snd` (12 stubs) + `wpadMain` + about 8 Wii-only functions | No decompilation needed; unblocks everything and removes 19,720 B from the list |
| P1 | **Camera cluster:** `camdrv` (8 fns, 11,992 B: `cam3dMain` 4,688, `func_80055ce0` 3,176, `camInit` 47.8%, `camMain`...), `cam_road` (6 fns, 14,000 B, four of them huge), `cam_shift` (2 fns, 1,824 B) | 27,816 B | Nothing draws without a camera; it is about 20% of what is left |
| P2 | **Cheap near-misses on the path** (at 85% or more), starting with `fadeEntry`, `marioInit`, `lightGetNearObj`, `msgGetCommand`, `animPoseRelease`, `shadowCharShadowDisp_Projection`, `itemTypeNameToId`... | 16 fns, 13,296 B | Quick wins, mostly already written on `wip/` branches |
| P3 | **Text and fade:** `fontmgr` (8 fns, 5,320 B: `FontDrawMessageMtx` 38.9%, `_JUTFont_DrawPos` -9.6%), `romfont` (2, `romFontPrintGX` and `romFontGetWidth`), `msgdrv`, `parse`, `fadedrv` (`fadeMain` huge 2,272 B) | about 14 KB | The title text, fade and any message draw |
| P4 | **Draw support:** `dispdrv` (2), `framedrv` (6 fns, 6,420 B), `shadowdrv` (10, 6,468 B), `bgdrv` (2), `imgdrv` (3), `hud` (4, 9,516 B, two huge), `icondrv` (2, `iconGX` huge), `eff_sub` (5), `winMgr` (2), `envdrv` (2) | about 50 KB | Registered every frame; some may turn out not to run at the title (confirm first) |
| P5 | **Animation:** `animdrv` (13 fns, 22,284 B: `animPoseMain` 5,180, `renderProc` 3,420, `animPaperPoseDispSub` 2,336, `animPoseEntry`...) | 22,284 B | Needed for the logo's Mario; the title needs it only if Mario is shown |
| P6 | **After milestone 1:** gated set C (world, Mario, NPCs, items, map), the 155 game-code gap functions, relF (`_prolog` and map data) for the first map change; `seq_load`, `seq_game`. | the rest | |

**Huge functions on the path (the "large-function" candidates):** 18 functions, 52,676 B after leaving out `spsndSFXMain`, `__spsndSFXOn`, `spsndBGMMain` and `wpadMain`: `animPoseMain` 5,180, `hudDisp` 3,612, `func_8019b0dc` 3,496, `func_800513d0` 3,464, `renderProc` 3,420, `iconGX` 3,344, `func_80050684` 3,172, `seq_logoDisp` 3,136, `func_8004fa9c` 3,048, `func_80052734` 2,660, `func_8006a3ac` 2,544, `animPoseEntry` 2,380, `animPaperPoseDispSub` 2,336, `fadeMain` 2,272, `func_8004ec64` 2,264, `animPoseRefresh` 2,216, `func_800603b0` 2,072, `func_80075b40` 2,060.
Skipping the logo drops `seq_logoDisp` and `animPoseEntry` from this list.

### Weekly allowance split

I could not find a definition of "the large-function plan" in the notes (`resume.md` says `large-plan.md` was not created and its definitions were never given), so I assume it means the deferred huge and large functions. On that assumption:

| Share | What | Note |
|---|---|---|
| **40%** | P2 + P3 + P4 non-huge: the near-misses and the unattempted `fsort` on the path | about 89 functions, 82,508 B, most with a `wip/` branch |
| **30%** | The large-function plan, **restricted to the path's huge functions first** (list above, camera `cam_road` first) | Each costs much more than a normal function; these are the order the plan should take |
| **15%** | P0 platform rewrites and the GX/layout work | Not decompilation; shifts weekly allowance to the porting sessions |
| **15%** | Keep running: cleanup retries of 98-99% near-misses (they are mostly on the path anyway) and Antigravity merges | The old 25% cleanup share folds in here |

relF (the former 75% strand) stops until the first map change: the title needs none of it. If you prefer to keep it going, put it at 10% taken from the first row.

## 9. What I could not determine, and how to settle it

- **Which drivers really run code at the title** (sets B and C are my judgement). Cheapest check: Dolphin's CPU profiler or a breakpoint list on the harness build, or a run with `hybrid` builds that stub each gated driver in turn and watch for a difference. Until then A+B is an estimate, and the real path is somewhere between A and A+B+C.
- **The NW4R layout closure** (238 functions) was followed through vtables that the dtk output keeps as `lbl_8050....` data; virtual calls through objects created elsewhere (for example pane types built by `Layout::Build`) may add more. Treat it as a lower bound.
- **Function pointers inside script data** other than the logo script and the vtables were not followed; event scripts of the title are not known to exist (the title seems to use none).
- **Percentages** are "Line %" from `remeasure.md` (2026-12-19) or the parked value; for near-misses whose branch does not build, there is no value.
- **Whether skipping the logo is safe**: `seq_titleInit` does not obviously depend on logo state, but the logo loads textures (`holdSidewaysTpl`) and primes `sptexture`/`msg`; test it.
- **Whether `wpadGetButtonsPressed(0) >> 8 & 1`** is the button that maps to the 3DS A or START: from the `WPAD_BUTTON_*` bits it is probably the Wii A button (bit 8): check in `wpadmgr.c`.
- **GalaxyCTR coverage** is by name only (section 4.3).

---

# Addendum, 2026-12-21: measured in Dolphin, NW4R comparison, near-miss classifier

Nothing in `spm-decomp` was touched and no decompilation was resumed. Scripts used live outside the project (session scratchpad); the harness files are in `C:\Users\ender\SPM_harness\instr\`.

## 10. Which functions actually run (Dolphin, measured)

**Method.** The original `main.dol` (the harness's copy, sha equal to `build/EU0/main.dol`) was patched in a copy: the first instruction of each of 4,895 functions (every main.dol function from 0x8001da60 to 0x8031bf00 that is game or SDK code, minus compiler helpers, `__OS*` and exception vectors) was replaced by a branch to a 16-byte trampoline. The trampoline writes one 16-bit flag into unused C++ exception-table space, runs the displaced instruction and jumps back. Dolphin ran it from a fresh user folder under `emu_lock`; the script only reads the flag block with `ReadProcessMemory` (read-only handle) and ends only the Dolphin it started. The flags show *that* a function ran, not how often or with which arguments. relF was not instrumented (only `relMain` runs from it). Nothing from the disc was written to the repo.

| Run | Variant | Result |
|---|---|---|
| 1 | untouched boot (`SEQ_LOGO`), no input | logo (`now_seq` 0), then it fell to `SEQ_MAPCHANGE`/`SEQ_GAME` by itself after about 45 s (seq 3, 2): the game does not stop at the title when nobody presses a button |
| 2 | `spmarioInit`'s `seqSetSeq(0,...)` patched to `seqSetSeq(1,...)` (start at the title), 12 s of idle, then key `2` (Wiimote button 2 in the harness config) | title drawn and animated (screenshot checked), key accepted, `now_seq` went 1 → 5 (`SEQ_LOAD`) within 0.5 s, load screen ran 6 s |
| 3 | as 2, with 12 world drivers made `blr` | title identical, input accepted, 1,804 functions |
| 4 | as 2, with 29 drivers made `blr` (`mapMain`, `mapDisp`, `hitMain`, `hitRecalcMatrices`, `marioMain`, `pouchMain`, `mobjMain`, `itemMain`, `npcMain`, `caseMain`, `acMain`, `pausewinMain`, `evtmgrMain`, `bgMain`, `shadowMain`, `animMain`, `effMain`, `envMain`, `extMain`, `imgMain`, `iconMain`, `lightMain`, `offscreenMain`, `frameMain`, `winMgrMain`, `hudMain`, `relMain`, `nandMain`, `spsndMain`) | title screenshot identical, input accepted, `now_seq` 1 → 5 | 

A second, partial instrumentation (the 3,862 main.dol game-range functions not in the first set, 16 more ran, all on the load screen) was folded into the totals. One attempt that instrumented the OS/SDK tail crashed in `__OSInitAudioSystem` (its patched `DCFlushRange` is entered before the exception tables are usable; unrelated to the game) and was dropped.

**Result 1: the world drivers are not needed.** In run 4 the title is drawn and answers input with all 29 drivers above stubbed to return. So `marioMain`, `npcMain`, `mapMain`, `hitMain`, `pausewinMain`, `itemMain`, `caseMain`, `acMain` etc. (set C and most of set B in section 4) can be **empty stubs for the silent-title milestone**. They are still called every frame, and they run real code in the unmodified game (run 2: 281 of the 662 predicted game functions ran, plus 69 outside set A+B), but nothing on the title depends on their result. One caveat: the milestone must not then go further than the title (`SEQ_LOAD` and the intro need the world).

**Result 2: totals, measured (run 4, the minimal path: boot → title idle → input accepted → load screen started).**

| | static estimate (section 4, A+B) | measured, drivers stubbed | measured, nothing stubbed (run 2) |
|---|---|---|---|
| game functions that run | 662 / 289,704 B | **219 / 90,516 B** | 366 / 237,664 B |
| of which finished (linked or exact) | 541 / 133,344 B | 175 / 47,876 B | 271 / 79,904 B |
| of which not finished | 121 / 156,360 B | **44 / 42,640 B** | 95 / 157,760 B |
| not finished, without sound and `wpadMain` | 108 / 136,640 B | **36 / 33,780 B** | 83 / about 130,000 B |

So the real hole for a silent title is **36 functions, 33,780 B**, a quarter of the static estimate. By class: 16 near-misses below 85% (11,248 B), 12 near-misses whose branch does not build or is not applied (9,844 B), 4 near-misses at 85% or better (4,400 B), 3 huge (6,832 B), 1 not attempted (`fsort`, 1,456 B). 1,353 library/SDK functions also ran (572 unnamed-by-prefix "other", 375 unnamed `func_`, 108 `GX*`, 55 `OS*`, 37 `WPAD*`, 23 `AX*`, 19 `MEM*`, 18 `WUD*`, 18 `SC*`, 17 `DVD*`, 12 `KPAD*`, 10 `VI*`).

**Result 3: the worst gaps, measured (36 functions, in this order of bytes):**

| Unit | Functions (bytes) | Status |
|---|---|---|
| `camdrv` | `cam3dMain` 4,688 (does not build), `camMain` 1,260 (not applied), `camInit` 1,020 (47.8%), `func_8005885c` 696 (does not build) = **7,664** | only 4 of the 16 camera-cluster functions are needed for the title (cam3dDraw etc. ran only with the world drivers) |
| `fontmgr` | `FontDrawMessageMtx` 1,928 (38.9%), `_JUTFont_DrawPos` 1,192, `FontGetMessageWidthLine` 848, `HSV2RGB` 496, `JUTFont_CodeToGlyph` 368, `FontDrawStart` 224, `FontDrawColor` 156, `func_801a2ec4` 48 = **5,260** | the text path of the title menu; 8 functions, all far from matching, but small |
| `fadedrv` | `fadeMain` 2,272 (huge), `fadeEntry` 2,040 (68.4%) = **4,312** | the fade at the title |
| `animdrv` | `animPoseEntry` 2,380 (huge), `animGroupBaseAsync` 328, `textureGroupEntry` 320 = **3,028** | title uses 3 of the 13 |
| `homebuttondrv` | `homebuttonMain` 2,180 (huge) | runs from the first frame; could be a stub (HOME menu) |
| others | `func_80131ee8` 1,832 (85.9%), `spmarioInit` 1,788 (85.9%), `fsort` 1,456 (not tried), `parse` ×3 1,408, `marioInit`/`marioReset` 1,324, `msgdrv` ×4 1,152, `gxsubDrawQuadGradient` 536, `func_8005bd04` 468, `lightInit` 436, `itemTypeNameToId` 344, `func_8019beb4` 360, `shadowCharShadowInit` 232 | |

Plus **8 functions / 8,860 B of sound and `wpadMain`** (`spmario_snd` and `wpadMain`, 2,848 B), which the silent milestone stubs (section 7).

**Result 4: what the static estimate got wrong.**
- *Wrongly in the path:* most of set B and all of C (world, pause, HOME): about 80% of the static bytes. They run but are not needed (result 1).
- *Missed by the static graph:* 13 game functions outside set A+B ran in the minimal run (small, reached through function pointers). Sound's functions, `wpadMain` and `homebuttonMain` run from frame 1, as predicted.
- *`mapMain`/`mapDisp`/`hitMain`:* run, but with an empty or near-empty body in the title (their subtrees ran 1 of 7, 10 of 62 and 3 of 7 functions).
- *Camera cluster:* of the 16 functions / 27,816 B, 4 / 7,664 B are on the title path (the camera is initialised and ticked). `cam_road` and `cam_shift` do not run.
- *nw4r range:* of the 239 functions / 62,056 B in 0x802e0000–0x80310000 reachable through the layout vtables (section 4), **124 / 30,148 B ran**; the 115 that did not (31,908 B: `func_802ee768` 3,656, `func_802e8b80` 2,652, `func_802e68e4` 2,648, ...) are probably the window, text-box, animation-blend and exception paths that this title does not exercise. The title shows pictures, panes and one animation only, so the minimum for the milestone is roughly half of the 238 (about 30 KB), not all. A different part of the title (a later menu) was not exercised.
- *Not exercised:* the 1,800-frame idle timeout (the intro), the save-file prompt, the Wiimote pointer, the `SEQ_LOAD` screen after 6 s. A run of 12 s idle is enough for the title loop to run; the demo and the file select would add functions.

**Updated priorities.** Section 8 stands except that P1 (path near-misses, about 30 functions) and P2 (path huge) shrink to the 36 functions above, and the camera, world and HOME drivers move out of the milestone. The three huge ones that remain on the path are `fadeMain` (2,272 B), `animPoseEntry` (2,380 B) and `homebuttonMain` (2,180 B, stub-able).

## 11. NW4R: this project against GalaxyCTR (Petari) and ogws

**What is available locally (nothing was downloaded).** `galaxyctr-beta/src/nw4r` (db 2 files, lyt 15, math 2, ut 10 = 5,975 lines of source) and `libs/nw4r/include` (44 headers). `ogws` is **not** on this machine (`MKW-3DS/licenses/ogws-CC0.txt` is only a licence file; `ttyd/` is the Paper Mario TTYD decomp and has no nw4r). A comparison with ogws needs a separate download, which I did not do.

**Same version or not.** Galaxy (Super Mario Galaxy 2, 2010) uses a later NW4R than Super Paper Mario (2007):
- SPM's `Layout` vtable (`lbl_80507330`, 56 bytes) holds 11 function pointers; Galaxy's `Layout` declares 13 virtual functions (`Build`, three `CreateAnimTransform` overloads, `BindAnimation`, `UnbindAnimation`, `UnbindAllAnimation`, `SetAnimationEnable`, `CalculateMtx`, `Draw`, `Animate`, `SetTagProcessor` and the destructor). Two are missing in SPM's.
- The 2010 headers have 23 virtuals on `Pane`, 16 on `Window`, 10 on `TextBox`, 8 on `Material`, 7 on `Picture`; SPM's other vtables were not counted; only `Layout` was (11 against 13).
- Resource (`.brlyt`) formats may differ between the two versions; not checked.
- Galaxy's tree has no `nw4r::g3d` or `snd`; SPM does not need them for the title either (its sound engine is `spmario_snd`/AX).

**By module (function counts in Galaxy's sources; SPM numbers are the title-path closure from section 4).**

| Module | Galaxy (Petari) | SPM title path (not finished) | Taking it directly | Adaptation |
|---|---|---|---|---|
| `lyt` (pane, picture, window, textBox, material, layout, group, bounding, animation, texMap, common, resource accessors) | 15 files, 4,242 lines, 285 functions (pane 43, material 59, window 57, textBox 28, layout 20, picture 18, animation 19) | most of the 239 (124 ran); all of `lyt` | **reference first, not drop-in**: same class tree, same names, same algorithms (the matching decomp is of the 2010 build); Layout/Pane/Material layouts differ by one or two members and vtable slots | every function must be re-matched against SPM's compiler output (Metrowerks, different library version), but Petari's source is a good first draft (names, member offsets, control flow). How many need only small edits is not measured |
| `ut` (CharWriter, TextWriterBase, Font, ResFont, RomFont, LinkList, CharStrmReader, TagProcessorBase) | 10 files, 1,259 lines | few on the title (8 `nw4r` named, `LinkListImpl` dtor, glyph reading by the text path) | closest match: `ut` changed least between versions | the 3DS glyph path in Galaxy (`CharWriter` native triangles) is port code, not decomp |
| `math` | 2 files, 314 lines | small | `MTX`/`VEC` wrappers: take directly | none |
| `db` | 2 files, 160 lines | debug only | skip | stub |
| `g3d`, `snd` | none | none on the title | n/a | n/a |

I could not measure function sizes or percent-equal from the Galaxy side: Petari's repository contains source, not the compiled sizes for SPM's compiler, and no byte comparison is possible without compiling it with SPM's toolchain. Judged by structure only: **the 238-function closure is the same set of classes with the same roles**, which is worth most as a *source of names, struct layouts and control flow*, so a function can be matched in fewer builds; it is not a source of matching code. A proper measurement would be: take Petari's function for the same class, compile with SPM's flags, and `fdiff` it; I did not run that (matching is paused).

**Licences.** Petari's decompilation (the `src/nw4r`, `libs/nw4r` and `LICENSE-Petari` files) is CC0, so it can be copied freely. GalaxyCTR's own port code (`platform/3ds/…`, `#ifdef __3DS__` blocks inside `src/nw4r`) is MIT: copying needs the MIT notice kept. The `pysar-core` and `qt-pyside6` files (GPL) are not used. In SPM's decomp, copied code from Petari should be recorded in the commit message and the project's licence note even though CC0 requires nothing.

**How GalaxyCTR draws layouts, and what it covers.** Read: `platform/3ds/gx/tev_compile.cpp` (354 lines), `tev_terms.h` (454), `include/TevCompile3DS.hpp`, `HARDWARE_LIMITS.md`, `PENDING_DECOMP_CHANGES.md`.
- **Path.** Layout materials do not go through a GX emulation (the 3DS target links no GX or GD function). `Material::SetupGX` is edited under `#ifdef __3DS__` to call `rvl...` helpers that fill an `RvlTevDesc` (the `GXSetTevOrder/ColorIn/AlphaIn/ColorOp/AlphaOp/KColorSel/KAlphaSel/SwapMode/SwapModeTable/ColorS10/KColor` values as data); `tev_compile.cpp` compiles that to PICA texture combiner stages, with rules and approximations in `tev_terms.h`. Quads go out as native textured triangles (`lyt_common.cpp`, `lyt_material.cpp`).
- **Swap tables: covered.** `texSwap`/`rasSwap` per stage are resolved through `swapTables` (`rvlTevDefaultSwapTables` sets the GX defaults); `tev_terms.h` has a "Swap tables" section (`swappedColorOp`). The only lost case is a swap that the PICA cannot express in one stage (reorder of three channels, not yet measured).
- **`GXSetTevColorS10` (the TEV colour registers): covered** (named in the header, mapped to constant/buffer stages).
- **Palettes (`GXInitTexObjTlut`, `GXLoadTlut`): covered at load time.** Indexed images are expanded to RGBA8 by `rvl3DSGetNativeTIMGTexture` (native.cpp); I did not check what happens when a palette is replaced after loading. The PICA has no palette lookup.
- **Indirect textures (`GXSetTevIndirect`, `GXSetIndTexOrder`, `GXSetIndTexMtx`, `GXSetIndTexCoordScale`, `GXSetNumIndStages`): approximated, partially.** The PICA has none. For layout materials, one texture plus one indirect stage = a blend of two samples (`setupDistortion`/`addDistortionStages`, e.g. the smoke picture); every other indirect layout material is drawn without the offset; particles get a CPU grid. **Measured in Dolphin (run 4, section 10):** at the title `GXSetTevSwapModeTable`, `GXSetTevSwapMode`, `GXSetTevColorS10` and `GXSetTevKColor` run, so the swap-table and TEV-colour support matters for the title and exists in GalaxyCTR. `GXSetTevIndirect`, `GXSetTevDirect`, `GXSetNumIndStages` and `GXSetIndTexCoordScale` also run, but `GXSetIndTexOrder` and `GXSetIndTexMtx` do not: the layout only sets the "direct" (no indirect stage) case. No title material uses an indirect texture. `GXLoadTlut` and `GXInitTexObjCI` do not run: no palette (TLUT) texture is used at the title (`GXInitTexObjTlut` is outside the instrumented set, not measured).
- **Conclusion for the title.** What the title needs from the GX layer (108 GX functions ran, mostly init) is covered in design by GalaxyCTR's lyt/TEV path; the indirect-texture gap does not touch the title.

## 12. Matching rule draft: "register/ordering only" or "changes logic"

**Script (draft, not run on the queue): [notes/tools/classify_diff.py](tools/classify_diff.py).** It takes the original function (dtk `.s`) and ours (the same disassembly `fdiff.py` makes) and returns one of `IDENTICAL`, `REG_ONLY`, `POOL_ONLY`, `ORDER_ONLY`, `COSMETIC_MIX`, `LOGIC`, with the reasons for a `LOGIC`. `--selftest` runs 5 invented snippets (no game code) and passes.

**Procedure.**
1. Normalise labels (already in `fdiff.py`).
2. *Whole-function signals first, any difference is LOGIC:* opcode multiset, call targets in order, symbol and pool references (`@ha/@l/@sda21`), immediate operands (pool-offset `addi`s excluded), branch opcodes in order.
3. If all those are equal, only register numbers, instruction order and pool offsets can differ. Split into hunks (difflib on the normalised lines) and test each: same shape with registers blanked → *register hunk*, which must be a **consistent one-to-one register mapping** (an inconsistent mapping means a value is read from somewhere else: LOGIC); same shape with `addi` offsets blanked → *pool*; same multiset of instructions moved → *order hunk*, accepted only if stores, calls and branches keep their order and each register's producers/consumers are unchanged.
4. A function is **cosmetic** when every hunk is one of those three. That feeds the existing "good enough" rule (≥ 98%, 3 attempts); a `LOGIC` result at a high percentage means the source differs in meaning, so it goes to "cleanup retries" even at 95%+.
5. Where it will be wrong: (a) an instruction reorder across a possibly aliasing load and store (the check is conservative, so these show as LOGIC, not missed); (b) a changed constant that happens to appear elsewhere (the multiset test can miss swapping two equal-count constants: `check_values.py` stays the arbiter); (c) a different but equivalent opcode (`mr` vs `ori`, `cntlzw` forms): shows as LOGIC though it is cosmetic. It never says a function is matched.

**Validated on 2026-12-21: see 12.1** (10 real cases and 20 mutants). It was then run on the unfinished title-path functions (section 14), not on the whole queue.

### 12.1 Validation on real code (2026-12-21) and the fixes it caused

**Method.** `git log --all` in `spm-decomp` has pairs "WIP <fn> (measured 99.x%)" followed by "Decompile <fn> (cleanup retry ...)" (20 functions). For each, the near-miss version is the unit source at the WIP commit; I compiled it with the unit's own flags from `build.ninja` (compiler run directly on a copy under the scratchpad, nothing written in the repo, no `build.py` attempts used), disassembled it with `dtk`, and ran `classify_diff.py` against the original `.s`. The ground truth is the source change of the final fix (what the retry commit actually edited). 10 of the 20 could be compiled (the other 10: two touch only relF, one has no WIP source, seven do not compile any more against today's headers: "illegal function overloading" and similar).

| Function | What the fix changed in C | Label (final script) | Verdict |
|---|---|---|---|
| `shadowCharShadowDisp_Projection` | order of two declarations | REG_ONLY | agree |
| `mobj_sui_15` | removed a temporary variable | REG_ONLY | agree |
| `parsePush` | order of two statements, `d = ++depth` | COSMETIC_MIX (addi immediates flagged) | agree (review step catches it) |
| `func_801cce10` | removed temporaries; stack frame differed | COSMETIC_MIX | agree |
| `func_800524d0` | regrouped a float expression (changes fused multiply-add use) | LOGIC | agree (rounding can differ) |
| `wiiDvdCheckThread` | `* 0.5f` became `/ 2` (other constant and opcode) | LOGIC | agree |
| `func_801161b0` | null check written as a conditional expression (same meaning, other branch layout) | LOGIC | same meaning, so a false alarm |
| `msgGetCommand` | `u8`/`char` casts (same meaning, other extend/load instructions) | LOGIC | false alarm |
| `func_80022590` | `if` restructured around a temp (same meaning) | LOGIC | false alarm |
| `func_801bcc8c` | condition inverted and branches swapped (same meaning) | LOGIC | false alarm |

Result: **10 of 10 consistent with the rule "cosmetic labels are only given to changes that did not change the instruction mix or data flow"**: 4 of 4 cosmetic fixes were labelled cosmetic, 2 of 2 real changes were LOGIC, and 4 same-meaning rewrites were labelled LOGIC (the script cannot prove them equal, so they stay in the queue: it is conservative, not wrong). No cosmetic label on a function whose fix changed behaviour.

**Mutation check (the sample has no behaviour-changing fixes, so I made some).** For the same functions, the final source was altered (first integer constant + 1, first `==` to `!=`, `<` to `>`, or `+` to `-`) and recompiled: 20 mutants, 14 compiled, **14 of 14 labelled LOGIC**, none cosmetic.

**What the first version got wrong, and the fixes (all in the script).**
1. Unnamed pool labels differ in name (`lbl_805af7c4` in the original, `"@1907"` in ours): all anonymous pool references now compare equal; the reference *kind* (`@ha`/`@l`/`@sda21`) is compared; the value behind it is left to `check_values.py`.
2. A named variable (`work`) against the original's unnamed data (`lbl_...`) was reported as a symbol difference: now blanked the same way.
3. Register mapping had to be one-to-one per hunk, which wrongly rejected ordinary register-allocation differences (one register reused for two values in one version, two registers in the other). Replaced by a whole-function **data-flow signature** (producer shape, consumer shape, operand slot, register-blind and order-blind); it is the check that catches "a value now comes from another instruction".
4. Stack offsets and frame size counted as immediates and as shape differences (every function with a different spill layout was LOGIC): stack slots (`N(r1)`), `addi rX, r1, N` and the frame size are now ignored.
5. A moved instruction shows as a delete and an insert in different places: the hunk is now judged over the whole span from the first to the last change, with `addi` immediates treated as pool offsets there.

**Known limits.** (a) A real `addi` constant change inside a mixed hunk is reported as COSMETIC_MIX with a "verify with check_values.py" note, never as REG/POOL/ORDER_ONLY. (b) Floating-point fusion differences (`fmadds` against `fmuls`+`fadds`) are LOGIC (they change rounding). (c) A swapped-branch rewrite is LOGIC even when equal in meaning. (d) The check does not know about aliasing between loads and stores, it only requires stores, calls and branches to keep their order. (e) A label is not a match: only the official percentage and `check_values.py` decide that.

### 12.2 Classifier update (2026-12-22)

Changes to `classify_diff.py` after the four layout-loader functions came out LOGIC on a missing `mr`, and the script stopped at its first signal:
1. **A register copy is not a signal.** `mr` is left out of the opcode count and of the hunk comparison. The data-flow signature follows a copy to the value it copied, so a copy only matters when some consumer, an operation or a **call argument**, ends up with a different value. A copy into an argument register that nothing else read counts as an argument.
2. **It reports everything.** There is no early exit: every opcode, call, constant, branch, hunk and data-flow difference is listed, and the verdict is LOGIC if any of them is real.
3. Other fixes the loader functions showed: labels nothing jumps to are dropped before numbering (they shifted every later label); label names are blanked inside hunks; stores to different offsets with no call or branch between them may trade places (stack slots count as separate objects), but two stores to one offset keep their order; a label reached only by a jump takes the register state from that jump, so one `case` no longer seems to flow into the next; the operands of commutative operations compare in either order; `addi` constants and `@l` halves count as the same kind of pool offset.
4. Indexed loads and stores (`lwzx`, `stfsx`, ...) compare base and index in either order.
5. Known limit added: two stores to the same offset through different base registers are compared by shape only, so swapping them is not seen.

**Validation rerun.** The 10 history cases: the 4 cosmetic fixes are still cosmetic (2 REG_ONLY, 2 COSMETIC_MIX), `func_800524d0` (rounding) and `wiiDvdCheckThread` (constant and opcode) are still LOGIC, and `func_801161b0` (null check as a conditional expression, same meaning) now reads REG_ONLY, which is right. The three other same-meaning rewrites stay LOGIC, the safe direction. The 14 compiled mutants (constant + 1, `==` to `!=`, `<` to `>`, `+` to `-`): **14 of 14 still LOGIC**. The built-in self-test has 7 cases, including an extra copy into a call argument (LOGIC), a swapped store pair at one offset (LOGIC) and a pair at two offsets (ORDER_ONLY). The six hand-reviewed functions above now read ORDER_ONLY, COSMETIC_MIX or REG_ONLY.

### 12.2b Classifier: swapped `fcmpu` operands and local static names (2026-12-22, session A)

Session C found `fcmpu a,b` against `fcmpu b,a` reported as LOGIC in `mapSetTextureMatrix`. New rule (`canon_fcmpu` in `classify_diff.py`): when every branch that reads the compare's condition register, up to the next compare of the same register, is `beq` or `bne`, the two operands are put in a fixed order before comparing, because equal / not equal is the same answer in either order (an unordered NaN result is "not equal" both ways). If any `blt`, `bgt`, `ble` or `bge` reads the register, or no reader is found, the compare is left alone. `fcmpo` is not touched (it also raises the invalid-operation flag on a quiet NaN). The self-test has 5 new cases (swap + `beq`, swap + `bne`: IDENTICAL; swap + `blt`, swap + `bgt`, swap + `beq` then `bgt` on the same compare: LOGIC), 12 of 12 pass.

`mapSetTextureMatrix` then still read LOGIC for a second reason: ours uses a compiler-named local static (`texMtxIds$2091`) where the original has a `lbl_` label, and the number showed up as a different immediate. Names of the form `identifier$number` are now treated like the other unnamed pool labels (the value behind them is `check_values.py`'s job). With both changes `mapSetTextureMatrix` reads IDENTICAL (its 27 differing lines are all pool labels and the swapped compares); it is in the validation set (`wip/mapSetTextureMatrix-2`).

Rerun: the 10 history cases give the same verdicts as before (21 pairs listed in the harness, all unchanged), the 20 compiled mutants (constant + 1, `==` to `!=`, `<` to `>`, `+` to `-`) are still all LOGIC, and four mutants made from the real `mapSetTextureMatrix` (swap + `blt`, swap + `bgt`, `blt` alone, on each of four `fcmpu` sites) are all LOGIC.

### 12.2c Classifier: commuted float multiplies (2026-12-22)

`func_8018385c` showed `fmuls a,b,c` against `fmuls a,c,b` and `fmadds d,a,c,b` against `fmadds d,c,a,b`. Multiplication is commutative for the result, NaN included (rounding is the same), so the data-flow signature now treats the two multiplied operands of `fmadd`/`fmadds`/`fmsub`/`fmsubs`/`fnmadd`/`fnmsub` (and their `s` forms) as unordered (`FMA_FAMILY` in `classify_diff.py`; `fmul`/`fmuls` already were). The added operand is not commutative. Self-test now has 19 cases: swapped `fmuls`, swapped `fmadds`/`fmsubs` multiplied operands are REG_ONLY; swapping the added operand with a multiplied one (both `fmadds` and `fmsubs`, in either position) and swapped `fsubs` operands stay LOGIC. Old against new classifier on all 1,718 functions with a build in the scratch folder: 0 verdicts changed (so no false relabels). `func_8018385c` itself is still LOGIC for other reasons (pool offsets, instruction counts).

### 12.3 Safeguard in `safe_push.py --merge` (2026-12-22)

After the checksums, a merge-folder run now finds the functions whose definitions the merge adds or changes (non-indented added lines in `src/` and `rel/`; a constructor or destructor is matched by its class name) and runs `check_matches.py` on them; any function below exactly 100%, or with a wrong value, refuses the push (the same rule as `land.py`). `--dry-run` does every check and pushes nothing. Test with throwaway branches (deleted afterwards): a mixed branch (the whole near-miss `nw4r/material` source) was refused with 20 functions checked, 5 units with near-misses (Picture `DrawSelf`, Material `SetupGX`, TexMap `Get` and `ReplaceImage`, `SetResource`, both `Animate`); an exact-only change to the `Bind` definition passed with 1 function checked. A change inside a body is caught (tested with a deliberately changed `Bind` body: refused at 98.98%) through the function name git prints in the hunk header (it is the nearest non-indented line above, so a nested helper can hide behind it; the unit-wide `--unit` value check still runs).

## 13. What this addendum could not settle

- The title was tested through the sequence the game uses at start, with the Wiimote button 2; the A button (mouse) path, a controller-less start and the first 12 s only were not covered; the instrumented functions show *that* a function ran, not that its result matters (that was settled only for the 29 stubbed drivers, by looking at the picture and the sequence number).
- A flag does not distinguish a function that ran once at init from one called every frame. For frame-rate and per-frame budgeting, a counter variant is needed.
- relF functions (the map table fill, `_prolog`) were not instrumented; only `relMain` showed in the flags.
- The NW4R comparison is by structure and vtable sizes only; no function was compiled and diffed. ogws was not available.

## 14. Labels for the unfinished title-path functions (2026-12-21)

The 36 unfinished title-path functions (section 10, sound and `wpadMain` excluded). Near-miss source = the `wip/<function>` branch tip, compiled and classified as in 12.1. The percentages in the "was" column are the old `remeasure.md` values and can be stale (for instance `camInit` is listed at 47.84% but 215 of its 255 instructions are identical today).

**Hand review, 2026-12-21 (session A).** For each function I read every differing hunk and, where the classifier could not see it, compared the data behind the difference: pool constants by value (every `lfs`/`lfd` pool entry, original against ours, as raw bytes), string-pool offsets by the string found at each offset, and the symbol and call lists. Method files are in the scratchpad, not in the repo.

**Usable for the port now: 7 functions, 6,868 B** (source = the `wip/<function>` branch tip; none is on master yet)

| Function | Unit | Bytes | Label | Why every difference keeps the meaning |
|---|---|---|---|---|
| `camMain` | camdrv | 1,260 | REG_ONLY | register numbers only (321 of 327 instructions identical) |
| `func_8019beb4` | treasuremap | 360 | REG_ONLY | register numbers only |
| `camInit` | camdrv | 1,020 | COSMETIC_MIX, reviewed | four copies of "load constant, divide, store" with the float registers renumbered and one load moved; all 105 pool references have the same values |
| `gxsubDrawQuadGradient` | gxsub | 536 | COSMETIC_MIX, reviewed | the GX FIFO address is in r3 instead of r4 and the byte loads are scheduled before the stores; the sequence, count and offsets of the FIFO stores are identical |
| `msg_compare` | msgdrv | 72 | COSMETIC_MIX, reviewed | the same four instructions in another order (link-register save and the load of `msgStrings` swapped) |
| `func_80131ee8` | mario_hit | 1,832 | REG_ONLY (classify, 2026-12-22, `wip/func_80131ee8-3`, 99.91%) | string-pool base is another object (offsets 0x53... against 0x37...) but the five strings at those offsets are identical (`A_1_b`, `A_4_b`, `A_1_c`, `A_4_c`, `A_4`); the rest is a float-register swap; all 54 pool references equal |
| `spmarioInit` | spmario | 1,788 | LOGIC, reviewed | r30/r31 swapped, two `addi rX,rY,0` written as `mr`, string offsets differ but the strings are the same (`default`, the SJIS "already registered" message, the assert line 0x2e9), jump tables and calls identical |

**`itemTypeNameToId` is now exact on master** (2026-12-22; the wrong prefix `ITEM_ID_KEY_` was fixed to `ITEM_ID_COOK_`). **`parsePush` (436 B) is exact on master**: `270b299` ("Decompile parsePush (cleanup retry ...)") is in `master`'s history (session C merged `cleanup/work`), so it leaves the list; `msgGetCommand`, `shadowCharShadowDisp_Projection` and `func_801161b0` from 12.1 are there as well. Caution for the port: `camMain` and `camInit` live in `camdrv.c`, which session B has uncommitted edits in (claim `cam3dMain`), so merge by function, not by file.
| `lightInit` | lightdrv | 0x1CC | scheduling + data symbol naming (classify says LOGIC only due to `sym+off` operands) | `wip/lightInit-cleanup2` | 3 instruction-order lines (`addi r4`/`sth` around strcpy) and the 0xFF colour bytes as one 4-byte object instead of four symbols. No logic difference. **Usable for the port.** |
| `msgWindow_Entry` | msgdrv | | control-flow shape (classify: LOGIC) | `wip/msgWindow_Entry-pool` | The original `switch (entry->type)` is a 16-entry jump table (`jumptable_80405EF0`, cases 1, 5/15, 10, default); ours is a compare chain with the same targets. Same behaviour. **Usable for the port.** Later idea for matching (not tried): the type of the switch value (`u8`, `s32`, `int`) and the order of the cases. |
| `msgWindow_Clear_Main` | msgdrv | | control-flow shape (classify: LOGIC) | `wip/msgWindow_Clear_Main-pool` | Same cause as `msgWindow_Entry`: jump table vs compare chain, same behaviour. **Usable for the port.** Same matching idea, not tried. |

**Still LOGIC, in the queue: 15 functions, 7,660 B** (`fadeEntry` 2,040, `FontGetMessageWidthLine` 848, `marioInit` 788, `marioReset` 536, `HSV2RGB` 496, `func_8005bd04` 468, `lightInit` 436, `msgInit` 376, `JUTFont_CodeToGlyph` 368, `itemTypeNameToId` 344, `shadowCharShadowInit` 232, `FontDrawStart` 224, `msgSearch` 216, `FontDrawColor` 156, `getTag` 132). Not reviewed by hand.

A fix to my tooling: the compile helper had read the `wip/` source in the console code page, so any source with Japanese text (such as `spmarioInit`) compiled with garbled strings. After switching to UTF-8 all 22 labels were rerun and none changed; `spmarioInit` only looked different because of it.
| `marioInit` | mario | 788 | REG_ONLY (classify_diff), 99.26% | `wip/marioInit-3` | register numbering in the gravity Vec3 block (right/up/fwd get r3/r5/r4, original r5/r4/r3; tried 3 declaration orders and the store order). Data fixed: a 0x108-byte `marioRodataPre` array (pose/bone identifier strings + one Vec3 of ones, no dialogue) gives the original rodata offsets 0x120/0x12c/0x138/0x144. **Usable for the port.** Other mario.c functions unchanged (only stubs are non-exact) |
| `msgMain` | msgdrv | 1,788 | LOGIC by classify_diff, but only because 3 `extsb` are missing (opcode counts differ only in `extsb` 3 vs 0); instruction-order hunks at the 3 volume calls | `wip/msgMain-pool2` (older: `wip/msgMain-pool`) | (1) `spsndSFXOnVol(name, (u8)(s8)talkVolume)`: original sign-extends the byte (`lbz`+`extsb`), ours does not; the callee then does `(s8) volume` itself (`__spsndSFXOn(name, (s8) volume, ...)`), so the behaviour is the same. (2) the jump table is our own object, not the original `jumptable_80405E70` (data-blocked). Everything else (history index, switch on u16, loop locals) is shaped like the original. **Usable for the port**, session A to confirm the extsb reading. Source tricks used: `volatile` read of `progress` in the first compare; `(s32 *) ((u8 *) s + n*4 + 0xf044)` read for the history compare |

**No near-miss source that compiles or exists, so no label: 13 functions**
- compile against today's headers fails (9): `cam3dMain` 4,688, `FontDrawMessageMtx` 1,928, `_JUTFont_DrawPos` 1,192, `parseGet1Next` 840, `func_8005885c` 696, `msgdrvMain` 488, `animGroupBaseAsync` 328, `textureGroupEntry` 320, `func_801a2ec4` 48 (the `wip/` source needs to be ported to the current headers first; this was already the "does not build" state in `remeasure.md`).
- huge, deferred, no source (3): `animPoseEntry` 2,380, `fadeMain` 2,272, `homebuttonMain` 2,180 (stub candidate).
- not attempted (1): `fsort` 1,456.

**What this changes in the milestone count.** Of the 33,780 B unfinished for a silent title, 6,868 B (7 functions) can already be used, 436 B (`parsePush`) is done on master, 7,660 B (15) are LOGIC, and 18,700 B (13) have no near-miss to judge. **NW4R:** none of the 124 NW4R functions that ran has a near-miss branch (all are unsplit `func_802e...` code without source), so there is nothing to label there; see 15.

**Added 2026-12-21 (session C), msgdrv whole-pool and data work.** On master (pushed): the whole msgdrv string pool is one array in `msgdrv.c` (`msgPool`), which made `msgPreLoad`, `msgSetTalkPose`, `msgSetStayPose` and `msgWindow_Continue` exact (they were pool-blocked). The three below are not exact (the pool is now right, only registers differ) and `classify_diff.py` says REG_ONLY for each, so they are **usable for the port now (register numbering only)**; source = the `-pool` branch tip in `spm-decomp` (never on master):

| Function | Unit | Bytes | Label | Source branch | What is left |
| `msgdrvMain` | msgdrv | 428 | REG_ONLY (classify_diff) | `wip/msgdrvMain-pool` | register numbering only (n/2 temp, pool-base register); on origin as backup |
|---|---|---|---|---|---|
| `msgSearch` | msgdrv | 216 | REG_ONLY (classify_diff) | `wip/msgSearch-pool` | file pointer r30 vs r31 and the offset temp swapped (5 builds) |
| `msgSearchNoFallback` | msgdrv | 188 | REG_ONLY (classify_diff) | `wip/msgSearchNoFallback-pool` | the same r30/r31 swap (2 builds; same loop as `msgSearch`) |
| `msgLoad` | msgdrv | 340 | REG_ONLY (classify_diff) | `wip/msgLoad-pool` | `p` in r30 instead of r29 (6 builds) |

Not marked: `lightInit` (436 B; `wip/lightInit-cleanup`): two separate 0xFF colour constants now give the original data layout, but the classifier says LOGIC (immediate operands) and one `addi`/`sth` order difference remains, so it stays in the queue. `msgWindow_Entry` (`wip/msgWindow_Entry-pool`): data-blocked by the jump table object and LOGIC by the classifier. `msgWindow_Clear_Main` (`wip/msgWindow_Clear_Main-pool`): switch shape differs (LOGIC).

### 14.1 NW4R functions that are exact on master (for session D / the port), added 2026-12-21

All measured exactly 100% in a full worktree build, `check_values.py` 0 findings, merged through the merge folder (`origin/master`). Units: `src/nw4r/lyt_layout.cpp`, `lyt_pane.cpp`, `lyt_picture.cpp`.
- **Layout** (7): `__ct__`, `__dt__`, `BindAnimation`, `UnbindAnimation`, `CalculateMtx`, `Draw`, `Animate`.
- **Pane** (15): `__dt__`, `Draw`, `DrawSelf`, `Animate`, `AnimateSelf`, `BindAnimation`, `UnbindAnimation`, `UnbindAnimationSelf`, `FindPaneByName`, `FindMaterialByName`, `AppendChild`, `AddAnimationLink`, `GetMaterial`, `GetRuntimeTypeInfo`, `LoadMtx`.
- **Picture** (7 functions plus the colour constructor/destructor): `__ct__`, `__dt__`, `GetVtxColor`, `SetVtxColor`, `GetVtxColorElement`, `SetVtxColorElement`, `GetRuntimeTypeInfo`.
- **Window** (2): `__ct__`, `FindMaterialByName`. **Bounding** (2): `__ct__`, `GetRuntimeTypeInfo`. **TextBox** (1): `__ct__` (676 B; calls `Init`, `AllocStringBuffer`, `SetString`, which are not yet written). All on `origin/master` since 2026-12-21 (merge `3cb4fb715`).
- **Not yet exact but only register or store order different (not hand-reviewed, so not yet "usable"):** Pane `__ct__` 99.83% (one reordered store), Pane `CalculateMtx` 98.21%, Picture `DrawSelf` 99.55% (alpha register r29/r30). Branches `wip/nw4r-Pane-ctor`, `wip/nw4r-CalculateMtx`, `wip/nw4r-Picture-DrawSelf` on `origin`. These three are needed for drawing; review them next.
- **Material** (14 exact, `lyt_material.cpp`, merge `5d0afaf54`): `__ct__` (4.1 KB, 16 builds), `__dt__`, `ReserveGXMem`, the memory-block accessors (`GetTexMapAry`, `GetTexSRTAry`, `GetTexCoordGenAry`), `SetTextureNum`, `SetTexCoordGenNum`, `BindAnimation`, `UnbindAnimation`, `UnbindAllAnimation`, `Animate`, `AddAnimationLink`, `SetAnimationEnable`. **TexMap** (`lyt_texmap.cpp`, 2 exact): `Set`, `SetImageEntry` (reads a TPL image into a texture slot). `TexMap::ReplaceImage` is 99.03% (one register choice), branch `wip/nw4r-TexMap-ReplaceImage`.
- **ArcResourceAccessor / ResourceAccessor** (`lyt_resource.cpp`, 8 exact, merge `ec2252f51`): `ResourceAccessor` constructor and destructor, `ArcResourceAccessor` constructor, `Attach`, `GetResource`, `GetFont`, and the two archive-lookup helpers (`FindNameResource`, `GetResourceSub`). They need the ARC functions of the SDK (`ARCInitHandle`, `ARCOpenDir`, ... in the new header `wii/arc.h`); strings "." and ".." stay unpooled in `.sdata`, so the nw4r flags now drop `-str pool`.
- **Group / GroupContainer** (`lyt_group.cpp`, 5 exact): `Group` constructor and destructor, `GroupContainer` destructor, `AppendGroup`, `FindGroupByName`. **Common helpers** (`lyt_common.cpp`, 4 exact): `EqualsResName`, `EqualsMaterialName`, `TestFileVersion`, `TestFileHeader`.
- **Animation** (`lyt_animation.cpp`): on master (merge `3aa375d46`, 2 exact): `AnimTransformBasic` constructor and destructor. On `wip/nw4r-animation` (not on master, because they only differ in register numbers): the step and hermite key-curve functions (exact apart from pool labels), `AnimTransformBasic::SetResource` (registers and one increment order) and `Animate` for panes (registers only; uses the Gekko quantised store for the colour). They are not on master because the curves are file-local and vanish from the object until `Animate` is on master. `Bind`, the material `Animate` and `DrawInfo` are still to do. The NW4R compile flags now drop `-fp fmadd` and `-fp_contract on` (the SDK code has no fused multiply-add); a full rebuild kept every earlier exact function (Pane 16, Layout 7, Picture 8, TextBox 1, Window 2, Bounding 2, Material 14, TexMap 3) and the value check clean.
- **Layout loader: usable for the port (hand-reviewed 2026-12-22; not on master because they are not byte-identical)**, source on `wip/nw4r-layout-loader`. I compared calls, constants, branches and memory accesses by hand, and the updated `classify_diff.py` (12.2) agrees: `Layout::Build` 88.1% (ORDER_ONLY: the layout-size loads and stores are in another order, and the original keeps `this->mRootPane` in a register across the allocator call where ours reloads the same field after it; the allocator does not touch it), `BuildPaneObj` 90.9% (COSMETIC_MIX: the original copies the data pointer into a saved register in each `case`, ours once at the top), `CreateAnimTransform` 98.7% (COSMETIC_MIX: registers, and `li`/`add` swapped), `GetLayoutRect` 94.4% (ORDER_ONLY: the constant load and a store trade places; the constants are 0 and 0.5 in both). Every difference is a register copy, register numbering or instruction order; calls, constants (checked by value for `GetLayoutRect`), branches and the stores to memory are the same. Session D can drop its temporary versions.
- **Animation** (`lyt_animation.cpp`, `lyt_drawinfo.cpp`): **exact on master** (merge `a72dd35f0`): `AnimTransformBasic` constructor, destructor, `Bind(Pane*)` and `BindMaterial`; `DrawInfo` constructor and destructor; `Material::SetColorElement` (16 exact in `lyt_material`). **Usable for the port, hand-reviewed 2026-12-22, source on `wip/nw4r-animation`** (not on master, they differ only in register numbers, instruction order and pool labels): the step and hermite key-curve functions (file-local, exact apart from pool labels), `AnimTransformBasic::SetResource` (COSMETIC_MIX), `Animate` for panes (REG_ONLY) and `Animate` for materials (COSMETIC_MIX: registers, and the base and index of the `stfsx` swapped). In all three, calls, constants (0.5, the -1024/1023 clamp, the s16 and u8 quantised stores), branches and memory accesses are the same; the material `Animate` uses a local `TexMapData`, `ReplaceImage`, clearing the bias-clamp and anisotropy bits, then `Set`, as the original does. The NW4R compile flags drop `-fp fmadd` and `-fp_contract on` (a full rebuild kept every earlier exact function and the value check clean).
- **Material `SetupGX`** (`wip/nw4r-Material-SetupGX`, 82.7%, not matching): it only sets GX state (channels, texture objects, TEV stages, indirect stages, alpha compare, blend). Written for correctness from the draft's Wii path and untested at runtime; session D's 3DS layer may replace it. Same branch: `TexMap::Get` for the texture object (98.95%) and `SetIndTexMtx`. Still open: `CalcTextureMtx` (written, unscored), `SetColorElement`.
- **For the 3DS build:** `LoadMtx` ends in `GXLoadPosMtxImm`/`GXSetCurrentMtx` and `Picture::DrawSelf` calls the unwritten `DrawQuad`, `SetVertexFormat` and `Material::SetupGX`; those GX calls are where the 3DS layer plugs in (Galaxy replaces them with DirectDraw, see section 11).

## 15. NW4R: how to do the 124 functions that ran (proposal; pilot of 10 done 2026-12-21, results at the end)

**What the 124 are.** Of the 239 functions (62,056 B) reachable through layout vtables, 124 (30,148 B) ran at the title: 44 tiny (1,308 B), 24 small (2,352 B), 48 medium (12,312 B), 6 large (6,276 B), 2 huge (7,900 B). The other 115 (31,908 B: 48 tiny, 18 small, 40 medium, 6 large, 3 huge) are needed later (window, text box, other menus), not for the title.

**Checking the version match first (about half a day, no builds).** SPM's `Layout` vtable (`lbl_80507330`, 56 bytes) holds 11 functions, 284, 768, 388, 36, 36, 20, 36, 32, 32, 32 and 416 bytes long (10 of the 11 ran). Galaxy's `Layout` has 13 virtual functions. The first check is to map SPM's 11 slots to Galaxy's 13 by role and size (the 768-byte one is `Build`; the 36-byte ones are probably the bind/unbind pair), identify the two Galaxy slots SPM lacks, and compare data member offsets from the constructors (`__ct__Q34nw4r3lyt6LayoutFv`, 0x802eb4f0) with Galaxy's `layout.h`. Repeat per class (Pane, Picture, TexMap, Material, Group, Bounding, resource accessors, `ut::LinkList`): about 10 classes, each a small table (slot count, member offsets, sizeof). Where a class matches within one or two members, take Galaxy's source for it as the draft; where it does not, write it from the asm with Galaxy as a reference for names.

**Option A: decompile with Galaxy's source as the draft (matching, the project's method).**
- Effort, from this project's own history (`phase3-log.md`, 2,798 rows: tiny 1.4 builds and 96% exact, small 1.8 / 88%, medium 3.1 / 64%, large 6.4 / 27%, huge deferred): for 122 functions without a draft, about 62 + 43 + 149 + 38 = **290 builds**, **about 96 exact (79%)**, 26 left at near-miss or deferred, and about 63 subagent runs (tiny and small batch 8–10 and 5 per run: about 9 runs; medium and large one each: 54).
- With a draft: the structure and names come for free, so I would expect fewer builds, but that is a guess: Galaxy is a later NW4R and the compiler flags may differ in small things (inlining of the ut helpers). **Measure before promising**: pilot on 10 functions of `Layout` and `Pane` with and without the draft, count builds and exact results, then scale. A fair range for the whole 124 is **150 to 290 builds**, 1 to 3 weeks at the current pace (the pace depends on the weekly allowance, which I do not measure here).
- Cost outside matching: the header work (struct layouts and vtables, about 10 classes) and `#ifdef __3DS__` free code (Galaxy's port edits in `lyt_material.cpp` and `lyt_common.cpp` are separate and MIT).
- Result: all of `lyt` ends up as C in the decomp, so the later menus (pause, file select, windows, text boxes) are covered by the same work; the 115 other functions follow with the same method. The whole closure is about 239 functions, 62 KB.

**Option B: a 3DS-only layout player (not matching, written later).**
- The game's own title code calls the NW4R API (`Layout::Build`, `Draw`, `Animate`, `GetRootPane`, `FindPaneByName`, ...), so a replacement has to provide those entry points with the right behaviour; its internals are free.
- Scope for the title only: read the `.brlyt`/`.brlan`/TPL data, build the pane tree, draw pictures through Citro3D quads (GalaxyCTR's `tev_compile.cpp` handles the TEV), animate with key frames. Windows and text boxes would still be needed for later screens.
- Size: Galaxy's whole `lyt` is 4,242 lines; a title-only subset is probably **1,500 to 2,500 lines** of new C/C++, written once, with no matching builds but verification by screenshot against Dolphin (the harness can do that). Effort 1 to 2 weeks, but the work is **thrown away or redone** when the other screens need the full library, and it adds a second implementation to keep in step with the game's data formats.

**Recommendation.** Option A, in this order: (1) the version-match tables (no builds); (2) a pilot of 10 functions with and without the draft; (3) if the pilot averages 2 builds or fewer, the whole 124 (title-path first), otherwise fall back to B only for the classes that do not match, in particular the 2 huge ones (7,900 B), which the matching rules defer anyway. B is the contingency, not the first choice, because the full game needs the full library and A produces it.


### 15.1 Pilot results (2026-12-21, worktree `spm-decomp-nw4r`, branch `nw4r/pilot`, commit on that branch only)

**Version check first.** The Layout class matches Petari/Galaxy: size 0x24, same members (anim list +4, root pane +0x10, group container +0x14, size +0x18/+0x1c, origin type +0x20), Pane size 0xd4 and `mbUserAllocated` at 0xd2. Galaxy has 13 Layout virtuals, SPM has 11 (two extra `CreateAnimTransform` overloads); SPM's `Rect` field order is left, top, right, bottom (the old SPM header had bottom and right swapped; fixed). The SDK-style code is compiled with `-use_lmw_stmw off` (found from `__dt__`: the original saves with `_savegpr_27`, not `stmw`); compiler is the same GC/3.0a5.2 as the game code.

**Unit.** `src/nw4r/lyt_layout.cpp`, split 0x802EB4F0-0x802EBFC4. Measured with `fdiff.py --root` (compile and compare the disassembly; the official report % was not available because a full worktree build was not run, so "exact" here means 0 differing lines).

| Function | Size | Arm | Builds | Result |
|---|---|---|---|---|
| `__dt__` | 284 | with draft | 2 | exact |
| `BindAnimation` | 36 | with draft | 1 | exact |
| `CalculateMtx` | 32 | with draft | 1 | exact |
| `GetLayoutRect` | 100 | with draft | 6 | 21 of 26 lines; only float-pool order and one store order differ |
| `CreateAnimTransform` | 388 | with draft (partial) | 2 | compiles, 105 vs 110 lines, structure close, not matched |
| `__ct__` | 68 | no draft | 1 | exact apart from the pool label |
| `UnbindAnimation` | 36 | no draft | 1 | exact |
| `Draw` | 32 | no draft | 2 (one header fix) | exact |
| `Animate` | 32 | no draft | 1 | exact |
| `BuildPaneObj` | 524 | no draft | 6 | 121 of 144 lines; only the r31/r4 copy order differs |

**Reading it.** Arm A (draft): 3 exact of 5, avg 2.4 builds. Arm B (no draft): 3 exact + 1 pool-label-only of 5, avg 2.2 builds. For tiny functions the draft makes no measurable difference: the asm is a few lines either way and the SPM headers already described the vtable. The draft helped most where the logic is long and non-obvious (`__dt__`, the anim-list loop with `Erase`). It helped least on `CreateAnimTransform` (Galaxy's version is a thin wrapper around a different structure) and `GetLayoutRect` (compiler pool order). Most of the cost was header work (virtual signatures, `Rect` constructor, pane subclass sizes), which is a one-off for the whole `lyt` namespace and does not depend on a draft.

**Recommendation.** Do the remaining NW4R functions with the draft when the draft exists and its class layout was checked (as here), but do not wait for it: for tiny and small functions it is not needed. Budget about 2 builds for tiny and small, 5 to 6 for medium, as for the main game code. Do the header work once per class first (Pane, Material, Picture, TextBox, Window) because every function in the namespace needs it. Master push and the official % need a full build in the worktree and a clean `spm-decomp` master, so nothing from the pilot was pushed to master; the exact functions are on `nw4r/pilot`.

### 15.2 Official numbers, merge folder, first class (2026-12-21, later)

Full build in `spm-decomp-nw4r` (`build.py --wii-check`): both checksums OK. Official %: `__ct__`, `__dt__`, `BindAnimation`, `UnbindAnimation`, `CalculateMtx`, `Draw`, `Animate` exactly 100% and value-clean (7 functions, `check_values.py` 0 findings). Near-misses: `CreateAnimTransform` 87.2%, `BuildPaneObj` 90.9%, `GetLayoutRect` 94.4% (local branches `wip/nw4r-<name>`). The 7 exact ones reached `origin/master` through the new merge folder (`safe_push.py --root spm-decomp-merge --merge nw4r/exact`, merge commit `395e259`): checksums OK, value check clean, `spm-decomp`'s working tree untouched. The pilot commit with the near-miss bodies is in master's history, but the files on master hold only the exact seven.

**Pane class started** (branch `nw4r/classes`, claimed in `resume.md`): the real `Pane` member layout is now in `pane.hpp` (checked against the constructor: lists at 0x10/0x1c, material 0x28, translate/rotate/scale/size/matrices to 0xb4, names 0xb8/0xc9). The Pane constructor (`lyt_pane.cpp`, Petari draft) is 3 lines off: one reordered store (vtable store vs the child-link init) and the pool label; 3 builds, `wip/nw4r-Pane-ctor`. The other Pane functions (about 40 between 0x802EA15C and 0x802EB2D8) and the Material, Picture, TextBox and Window classes are not done.

**Update (Pane class, second merge).** Official numbers from a full worktree build (both checksums OK): 14 `Pane` functions exactly 100% and value-clean, all through `safe_push.py --root spm-decomp-merge` (branch `nw4r/exact2`): `__dt__`, `Draw`, `DrawSelf`, `Animate`, `AnimateSelf`, `BindAnimation`, `UnbindAnimation`, `UnbindAnimationSelf`, `FindPaneByName`, `FindMaterialByName`, `AppendChild`, `AddAnimationLink`, `GetMaterial`, `GetRuntimeTypeInfo`. Near-misses on pushed `wip/nw4r-*` branches: Pane constructor 99.83% (one store order + pool label), `SetColorElement` 88.9% (a trailing dead `blr`; the original ends in a tail call), `GetVtxPos` 74.4% (switch layout). **Builds:** 12 of the 14 matched on their first build with the Petari draft; the headers (Pane members, AnimationLink, AnimTransform and Material virtual slots, `Material::mbUserAllocated` at 0x59 and name at 0x44, `res::Pane`) took the effort, as predicted. Header facts found: the vtable slot order (taken from the vtable at 0x805072B8), `AnimationLink` fields (node, anim, index u16, disable flag at 0xe), `Size` default constructor zeroes. Not done yet: `CalculateMtx` (760 B), `LoadMtx`, and the Material, Picture, TextBox and Window classes. The draft helped clearly here (loops, list erasing, recursion), so the earlier recommendation stands.

**Tool changes (same day).** `sync_master.py` (used by `land.py`) refuses on uncommitted changes without touching them, rebases clean branches, aborts conflicting rebases; tested in a throwaway worktree for all three cases.

**Merge-folder race (2026-12-21, fixed).** Two sessions ran `safe_push.py --root spm-decomp-merge` at once; one moved the folder under the other, whose run reported success without its merge reaching `origin`. Fix in `safe_push.py`: an exclusive lock (`C:/Users/ender/SPM_harness/merge.lock`, owner pid; a second run waits 30 minutes then refuses with a message; a dead owner's lock is removed; tested: stale, live and normal), a check that the folder's HEAD is still the merged commit before pushing (refuses and leaves the folder alone if not), and after the push a fetch plus `merge-base --is-ancestor` check that `origin/master` contains the pushed commit (otherwise it exits with FAILED). **Audit:** all 1,266 log rows that name a plain commit hash exist and are on `origin/master`; `395e259` and `1e061ca` (my merges) are on `origin/master`. The merge folder's reflog shows one lost push: `832aa02` "Merge cleanup/work" is not on `origin/master`, but the same `cleanup/work` tip (`366029f`) was merged again as `401797f` and the whole branch is on `origin/master`, so no content is missing. Rule: nothing but `safe_push.py` may use the merge folder.

**Update 3 (CalculateMtx, LoadMtx, Picture).** Full build: Pane 15 exact (14 + `LoadMtx`), `CalculateMtx` 98.21% (760 B, first build with the draft; one register swap in the alpha conversion), Picture 8 exact (`__ct__`, `__dt__`, the four vertex-colour accessors, `GetRuntimeTypeInfo`, colour helper), `DrawSelf` 99.55% (register numbering only). Header facts: `DrawInfo::mFlag` is a bitfield (0x80 multiple view matrices, 0x40 influenced alpha, 0x20 location adjust, 0x10 invisible calc); `ut::Color` has a destructor (that is what makes the original return it by hidden pointer and destroy the array); `res::Picture` is the pane block plus four colours, material index at 0x5c, texture coordinate count at 0x5e; `TexCoordAry` is capacity, count, pointer. Builds: Picture constructor 5 (the `Min` helper compares as `b < a`, and the material lookup sits inside the allocation `if`), dtor 1, accessors 2. Material (1.9-4.2 KB functions) is deferred as huge; TextBox and Window are next.

**Update 4 (TextBox, Window, Bounding).** All five exact on master. Builds: Bounding 1, Window 1 (draft layout matched at once), TextBox ctor 5 (header inline order of `SetTextPositionH/V`, and this game's constructor does not copy the alignment byte that the Petari one does). `check_values.py` 0 findings. Window and TextBox contribute `res::Window`/`res::TextBox` block layouts and `ut::Font`/`ResFont` stubs to `spm-headers`.

**Update 5 (Material).** Draft helped on the whole class but the real cost was layout: the game's `ut::Color` is four bytes copied bytewise (and set from a u32 by assignment), `TexMap` has a 3-bit mag filter, the `TevStage` defaults, and two `-sdata2 8` and placement-new loops with null checks. Constructor builds: 16 (limit 20). Several loops needed `int` versus `u8` counters to match.

**Update 6 (resource accessor, groups, loader).** Seventeen new exact functions (resource 8, group 5, common 4) on master with both checksums OK. `Layout::Build` (768 B) compiles from the draft with identical logic but only 88%: the compiler assigns saved registers differently and loads the layout size later than the original; four attempts (struct copy, field order, a `Size` member, a temporary) did not fix it. `CreateAnimTransform` needed a `switch` on the block kind and a ternary for the allocation to get the same instructions.

## 16. Added 2026-12-21: undecompiled GQR5 setter for `hitdrv` (title-path queue)

The port replaces the paired-single load `psq_lx ..., 1, 5` in `hitLoadS16` (`hitdrv.c`, branch `port/3ds`, change #3) with C that
uses the scale last written by `evt_env.c`. The original sets GQR5 (s16 load scale) somewhere that is **not decompiled**: it is not in
`hitdrv.c` or `evt_env.c`'s `fastCastS16` path. Until it is found and decompiled, collision vertices read through `hitLoadS16` may be
scaled wrongly. Add to P1/P4 of section 8: find the `mtspr GQR5` writer in the callers of `hitCalcVtxPosition` (`hitdrv`) in the asm
(`build/EU0/asm`), decompile it or record the scale it writes, and replace the borrowed scale by it.


## 14. Matching results on the title path (session B, 2026-12-21/22)

Labels: **exact** = 100% and value-clean, on master. **usable** = >=98%, only register/ordering/pool-label differences (for the port). **review** = 85-98%, or >=98% whose remaining difference was not inspected (marked "not inspected"). **open** = below 85%, stays in the queue. Measured by `finish.py`/`land.py` (official %), branch = `wip/<name>` in `spm-decomp`.

| Function | Unit | Bytes | Result | Label | Branch / note |
|---|---|---|---|---|---|
| offscreenNameToId | offscreen | 176 | 100% (4 builds) | exact | master |
| animPoseRelease | animdrv | 1,012 | 100% (8) | exact | master |
| fadeMain | fadedrv | 2,272 | 100% (5) | exact | master (was huge) |
| func_8005885c | camdrv | 696 | 100% (2) | exact | master |
| func_801a2ec4 | fontmgr | 48 | 100% (5) | exact | master |
| shadowCharShadowDisp_Projection | shadowdrv | 1,068 | 99.89% | usable | f27/f28 numbering only; `-2` |
| func_80075554 | imgdrv | 1,516 | 99.91% | usable | pool labels only; `-2` |
| camInit | camdrv | 1,020 | 99.06% | usable | pool labels (named sdata2 floats vs literals); `-2` |
| animGroupBaseAsync | animdrv | 328 | 100% | EXACT on master (bf54be7, 2026-12-25); no longer in `wip/port-usable` | formerly 99.68% (`-2`), superseded |
| cam3dMain | camdrv | 4,688 | 99.65% | review (not inspected) | huge, 19 builds; `-2` |
| camMain | camdrv | 1,260 | 99.90% | review (not inspected) | `-2` |
| fadeEntry | fadedrv | 2,040 | 99.58% | review (not inspected) | `-2` |
| textureGroupEntry | animdrv | 320 | 99.62% | review (not inspected) | `-2` |
| FontDrawMessageMtx | fontmgr | 1,928 | 99.26% | review (not inspected) | `-2` |
| FontGetMessageWidthLine | fontmgr | 848 | 96.66% | review | `-2` |
| animPoseEntry | animdrv | 2,380 | 94.66% | review | r29/r31 swap + one assert branch shape; huge, 19 builds |
| JUTFont_CodeToGlyph | fontmgr | 368 | 93.70% | review | `-2` (the older `wip/JUTFont_CodeToGlyph` scored 96.01) |
| _JUTFont_DrawPos | fontmgr | 1,192 | 74.41% | open | `-2` |
| HSV2RGB | fontmgr | 496 | 67.70% | open | `-2` |
| FontDrawStart | fontmgr | 224 | 72.62% | open | `-2` |
| FontDrawColor | fontmgr | 156 | 38.15% | open | `-2` |

The "not inspected" rows are above 98% but nobody has checked whether the leftover differences are only numbering/order. A classifier run (section 12) would settle them; until then treat them as review.

**Addendum (2026-12-22), the rest of the measured list:**

| Function | Unit | Bytes | Result | Label | Note |
|---|---|---|---|---|---|
| fsort | system | 1,456 | 100% (4 builds) | exact | master; made static as in the original |
| func_8005bd04 | dispdrv | 468 | 100% (8) | exact | master |
| func_8019beb4 | treasuremap | 360 | 100% (2) | exact | master (old 99.41% was a pool shift) |
| parsePush | parse | 436 | exact on master by session C (270b299) | exact | my wip/parsePush-2 (99.68) superseded |
| func_80131ee8 | mario_hit | 1,832 | 99.90% | usable | one temp lands in f4 not f27; `-2` |
| parseGet1Next | parse | 840 | 99.71% | usable | out/j register swap; s32 return on branch; `-3` |
| getTag | parse | 132 | 99.55% | usable | register only; `-2` |
| marioInit | mario | 788 | 99.22% | usable | code identical; .rodata offset of Vec3 constants differs (earlier mario.c rodata not decompiled); `-2` |
| itemTypeNameToId | itemdrv | 344 | 99.97% | **back in the queue** (not usable) | session A found it uses the wrong prefix string (`ITEM_ID_KEY_`, the original has `ITEM_ID_COOK_`); the official % cannot see it. Session C is fixing it: do not take. `wip/itemTypeNameToId-2` is wrong |
| lightInit | lightdrv | 436 | 97.94% | review | `-2` |
| gxsubDrawQuadGradient | gxsub | 536 | 88.88% | review | colour load order, lis r4/r3; `-2` |
| shadowCharShadowInit | shadowdrv | 232 | 100% alone (3 builds), but as a separate function it makes the exact `shadowInit` 65.19% | **usable for the port** (exact standalone) | the original inlines it into `shadowInit`, so master keeps `shadowInit` exact and this stays a stub there; the 3DS build still calls it separately: take the standalone version from `wip/shadowCharShadowInit-master` (d27435c) |

msgdrv (msgInit, msgGetCommand, msgPreLoad, msgWindow_Continue, msgSetTalkPose/StayPose) and `marioReset` were done by session C; `msgdrvMain`, `msgSearch`, `msg_compare` not by me. Untouched on purpose: `homebuttonMain`, spsnd*, `wpadMain`, `spmarioInit`, NW4R, the 29 world drivers.

**Hand-review of the Review group (session B, 2026-12-22; details `notes/review-group-handreview.md`).** Each near-miss was diffed once against the original (calls, constants, branches, memory accesses, pool strings and switch tables compared by value, not by label). All ten are **usable for the port**, no behavioural difference found: `JUTFont_CodeToGlyph` (`wip/JUTFont_CodeToGlyph-2`, preferred over the older 96.01% branch), `FontDrawMessageMtx-2`, `FontGetMessageWidthLine-2`, `cam3dMain-2`, `camMain-2`, `fadeEntry-2`, `textureGroupEntry-2`, `animPoseEntry`, `gxsubDrawQuadGradient-2` (and the older `JUTFont_CodeToGlyph`). Port notes: `cam3dMain` references `extern f32 lbl_805afc00` (= 0.5f in the original), which the 3DS build must define; `animPoseEntry` calls a compiler built-in GXColor copy that the original does not have (on the 3DS it is a plain struct assignment). `lightInit` is session C's, not reviewed here.

**NW4R, 2026-12-22 (merge `0850e51dd`).** New on master, all exact: `lyt_texcoord.cpp` (`TexCoordAry` ctor/Free/Reserve/SetSize/Copy, `detail::IsModulateVertexColor`, `detail::MultipleAlpha`), `detail::FindAnimationLink` (func_802f3678), `Material::FindAnimationLink`, and `ResourceAccessor::GetFont` (the default virtual returning 0). Rule learned: an exact-only branch must be built as a patch of my own changes on top of `origin/master` (`git diff nw4r/exactN nw4r/material | git apply --3way`), never by checking out whole folders from `nw4r/material`, or it reverts other sessions' work (the safeguard in 12.3 caught this: `treasuremap` func_8019beb4). Tool fix: `check_values.py`/`hybrid_check.py` split `--funcs` on commas outside `<>`, so template-named functions can be checked.

**Text functions (session B, 2026-12-22).** `HSV2RGB` 67.70 -> **exact** (12 builds; `GXColor HSV2RGB(GXColor)`, master) and `FontDrawColor` 38.15 -> **exact** (13 builds, master) after the caps were raised (+8 builds each, my decision, recorded in `attempts.json`). `FontDrawStart` 95.89% (`wip/FontDrawStart-3`) and `_JUTFont_DrawPos` 75.97% (`wip/_JUTFont_DrawPos-3`, 22 builds) stay near-misses, but the hand-review (`notes/review-group-handreview.md`, "Text functions") finds both **usable for the port**: FontDrawStart differs only in register numbers, labels and the order of the same `a*alpha/255` instructions; `_JUTFont_DrawPos` has the same 51 calls/stores in the same order (GXBegin(0x80,0,4), 2 x irand(0x40), the four HSV2RGB arguments, 44 FIFO writes), the same 23 reads and values; frame size 0x120 vs 0x130 and one missing harmless `mr`. Port note: on `-3` use master's `HSV2RGB(GXColor)` prototype. All the text functions the title needs from fontmgr are now exact or usable; `FontDrawMessageMtx`, `FontGetMessageWidthLine`, `JUTFont_CodeToGlyph` were reviewed usable earlier.

**For session D, in this order:** 1. `getTag` -> `wip/getTag-2` (74a5848, 99.55%, register only); 2. `parseGet1Next` -> `wip/parseGet1Next-3` (0e926bf, 99.71%; it changes `parse.h` to return `s32` and `parseTagGet1` to test `!= 0`; take its change with `git diff master...origin/wip/parseGet1Next-3`, `parsePush` is already exact on master); 3. `animGroupBaseAsync` -> `wip/animGroupBaseAsync-2` (795f2f9, 99.68%). Do not use the unsuffixed or `-2` of parseGet1Next, nor the unsuffixed animGroupBaseAsync branch. Full table below.
**Hand-review verdicts (2026-12-22, details in `notes/review-group-handreview.md`, "Session D branches"):**
- `getTag` `-2`: **usable**. Same loop, the same comparisons (space, tab, `\n`, `\r`, 127, `>`), the same loads and stores; `tagBuf[128]` matches the original 0x80-byte bss buffer. Only difference: the byte store takes the sign-extended copy of the char instead of the raw byte; same byte written. `classify_diff.py` says LOGIC: false alarm (it reads that as different data flow). The original is local, so it can be `static`.
- `parseGet1Next` `-3`: **usable with one required change**. REG_ONLY by the classifier; hand check agrees (j/out swap r23/r24, `stbx` operands swapped; all 19 values equal: work+0x54, "j<64", "j<256", "%d", "%f", "0", both assert messages, the sscanf/__assert2 calls and the 3 recursive calls). Callers: it is only called inside parse (3 recursive calls multiplied with `mullw`; `parseTagGet1` passes r3 straight back), no other unit or relF calls it, so `s32` is the right type (bool would add a normalisation the original lacks). **But** the branch's `parseTagGet1` (`!= 0`) adds `neg/or/srwi` and drops from 100% to 88.46%; with the branch applied, `check_matches` on parse goes from 2 to 3 non-exact; evt_sub, treasuremap, dan unchanged. **Required: also make `parseTagGet1` return `s32` in parse.h and parse.c (`s32 r`, no `!= 0`).** One compile showed it back at the master level and `parseGet1Next` unchanged; the 42 call sites (evt_sub, treasuremap, relF dan/relf_02/auto_00) all overwrite r3 right after the call. **Not yet done:** a full build with this fix and a check that no exact function drops; `wip/parseGet1Next-3` itself does not contain the `parseTagGet1` fix.
- `animGroupBaseAsync` `-2`: **usable**. ORDER_ONLY by the classifier; same calls in the same order with the same arguments, the two 0x40 stack buffers swap places consistently, `strcmp(entry, search)` keeps its argument order, two independent loop increments swapped, all 17 values equal ("%s/%s", "a", "animdrv.c", line 0x1488, fallback name at +0x239), same -1/0 return chain.

**Branch to use for every function marked usable in section 14 (session B, 2026-12-22).** Rule: where a function has several `wip/` branches, use the one in this table. The unsuffixed `wip/<name>` and lower-numbered branches are older attempts on an older master and are superseded, even if their parked % was higher (for example `wip/animGroupBaseAsync` parked 99.76% on an old base and does not build on current master; `-2` is the one measured 99.68% on current master). "review" = hand-reviewed (`notes/review-group-handreview.md`); "matcher" = verdict from the matcher's report of the remaining differences, not hand-reviewed.

| Function | Use branch (origin) | Commit | Measured % | Basis |
|---|---|---|---|---|
| animGroupBaseAsync | `wip/animGroupBaseAsync-2` | 795f2f9 | 99.68 | matcher: stack-buffer and loop-increment order only |
| shadowCharShadowDisp_Projection | `wip/shadowCharShadowDisp_Projection-2` | 8b78e4e | 99.89 | matcher: f27/f28 numbering only |
| func_80075554 | `wip/func_80075554-2` | fa1f09f | 99.91 | matcher: pool labels only (the imgdrv.h prototypes are in that branch) |
| camInit | `wip/camInit-2` | 0938795 | 99.06 | matcher: pool labels only |
| func_80131ee8 | `wip/func_80131ee8-2` | c7436d1 | 99.90 | matcher: one temp in f4 instead of f27 |
| parseGet1Next | `wip/parseGet1Next-3` | 0e926bf | 99.71 | matcher: out/j register swap (s32 return in parse.h) |
| getTag | `wip/getTag-2` | 74a5848 | 99.55 | matcher: register only |
| marioInit | `wip/marioInit-3` | fe11597 | 99.26 | newer than `-2` (a9a1d19, 99.22): built on the mario.c rodata prefix, "register numbering only" per its commit message; not made by session B, not hand-reviewed |
| shadowCharShadowInit | `wip/shadowCharShadowInit-master` | d27435c | 100 alone | exact standalone (breaks `shadowInit` if put on master) |
| cam3dMain | `wip/cam3dMain-2` | 56b4aae | 99.65 | review (the port must define `lbl_805afc00` = 0.5f) |
| camMain | `wip/camMain-2` | 33ac82c | 99.90 | review (not `-master`, which is old) |
| fadeEntry | `wip/fadeEntry-2` | d4165dc | 99.58 | review |
| textureGroupEntry | `wip/textureGroupEntry-2` | efabe20 | 99.62 | review |
| FontDrawMessageMtx | `wip/FontDrawMessageMtx-2` | 1150fd6 | 99.26 | review |
| FontGetMessageWidthLine | `wip/FontGetMessageWidthLine-2` | c0832bc | 96.66 | review |
| animPoseEntry | `wip/animPoseEntry` | 378f6ae | 94.66 | review (only branch) |
| JUTFont_CodeToGlyph | `wip/JUTFont_CodeToGlyph-2` | 8b1f55b | 93.70 | review (preferred over the older 96.01% `wip/JUTFont_CodeToGlyph`, which conflicts with master) |
| gxsubDrawQuadGradient | `wip/gxsubDrawQuadGradient-2` | 778e0c9 | 88.88 | review |
| FontDrawStart | `wip/FontDrawStart-3` | f89a2a5 | 95.89 | review |
| _JUTFont_DrawPos | `wip/_JUTFont_DrawPos-3` | 13317e9 | 75.97 | review (use master's `GXColor HSV2RGB(GXColor)`) |

Exact on master (no branch needed): offscreenNameToId, animPoseRelease, fadeMain, func_8005885c, func_801a2ec4, fsort, func_8005bd04, func_8019beb4, HSV2RGB, FontDrawColor, parsePush. Left out on purpose: `itemTypeNameToId` (wrong string, session C) and `lightInit` (session C). Branch heads checked against origin on 2026-12-22.

**Audit of my merge-folder merges (2026-12-22) and the fix.** My NW4R commits `fbf7294`, `5d0afaf`, `3aa375d` and `3c1d37e` on master took whole files from my old branch and so reverted other sessions' work: `fadeMain` (`fadedrv.c`, 335 lines), `marioReset` (`mario.c`), `msgInit` (`msgdrv.c`), `func_8005885c` and `gxPos3s16` (`camdrv.c`), `func_801a2ec4` (`fontmgr.c`/`.h`), `fsort` (`system.c`) and a `GXGetScissor` declaration (`gx.h`). The other merges (`395e259`, `1e061ca`, `3cb4fb7`, `ec2252f`, `3c1d37e`'s nw4r parts, `a72dd35`, `0850e51`) changed only NW4R files, config renames and headers I meant to change. Restored by reverse-applying my commits' hunks in those files on `origin/master` (merge `3e95fbd23`): both checksums OK, exact functions 3066 -> 3072, nothing lost. **Safeguard 2** in `safe_push.py --merge`: it measures `origin/master` first (cached per commit), then refuses if any function exact there is not exact after the merge, touched or not. Test: a branch that put back the old `fadedrv.c` was refused (`lost: main/fadedrv/fadeMain`, 3072 -> 3071). Rule for me: merge branches are always patches of my own changes on top of `origin/master`.

### 12.4 String contents in the classifier (2026-12-22)

`classify_diff.py` called `itemTypeNameToId` POOL_ONLY although its pool held `ITEM_ID_KEY_` where the original has `ITEM_ID_COOK_`: the opcodes cannot show what text a pool offset points to. Fix: with `--orig-obj` and `--ours-obj` (or the `string_diff` argument of `classify()`) it follows the pool offsets the function itself uses (`lis sym@ha` / `addi sym@l` / `addi reg, base, off`, copies, and `lbl_<address>` labels read from the original `main.dol`), reads the text at each address and compares the two multisets; **any content difference is LOGIC** (also when the opcodes are identical). Only the strings the function addresses count, so other functions in the unit do not matter. Validation rerun: the 10 history cases are unchanged (4 cosmetic stay cosmetic, `func_800524d0`, `wiiDvdCheckThread` and 3 rewrites stay LOGIC) and `itemTypeNameToId` is now LOGIC (the new 11th case); selftest 7/7. Rechecked every title-path function the classifier labels POOL_ONLY: only `func_80131ee8` is left, and its strings are equal (the five strings I compared by hand in section 14), so POOL_ONLY stands for it; `itemTypeNameToId` is no longer in that group. A harness fix: scratch compiles now use the real file name (`parse.c`, not `parse.w.c`), which `__FILE__` strings had shown up as a false difference.

**`msgMain` talkVolume (session C's question), verdict: safe.** The original sign-extends the byte three times before `spsndSFXOnVol(name, volume)`; ours passes the plain `lbz`. The callee `spsndSFXOnVol` (0x8023B120) starts with `extsb r4, r4` and passes the result on, so it only reads the low 8 bits as signed whatever the caller left in the upper bits; the three calls in `msgMain` all go to `spsndSFXOnVol`. Same behaviour, so `msgMain` stays "usable for the port" (the jump table object is the remaining difference). Also: the pushed `safe_push.py` (commit `550b990`, session C's notes commit) is not half-finished: it equals the version I committed and tested (`d9d899c`, `98ecd37`, now `d031f75`), and `550b990` also added four `__pycache__/*.pyc` files to the repo, which should be removed from git by whoever owns them.

**relF near-misses usable for the port (2026-12-22, session A).** Both differ from the original only in register numbering (`classify`-style reading of the fdiff: every differing line is register/label only). `func_80c47310` (relf_01, 268 B, 99.85%: f29/f30 numbering of the `fmadds` result) on `wip/func_80c47310-2`; `func_80c48734` (relf_01, 168 B, 98.69%: pool base r5/r6 and two index temporaries) on `wip/func_80c48734-2`. Both are rebased on master (the older `wip/` branches no longer apply). `func_80c46d94` is exact on master.

## 15. Second path: title -> file select -> new file -> first map (Dolphin, measured)

**DRAFT, 2026-12-22.** Measured in the harness Dolphin with instrumented copies of the original code. Nothing in `spm-decomp`
was changed; the instrumented builds and flag dumps stay in `C:\Users\ender\SPM_harness\instr2\` (outside the repo).
"Exact" below means 100% in `spm-decomp/build/EU0/report.json` (build of 2026-12-22 02:23); `check_values.py` was not run.

### 15.1 Method and coverage

- **Instrumentation** as in section 10 (first instruction of each function branches to a trampoline in the exception-table
  space that sets a flag, runs the displaced instruction and returns), with 1-byte flags (17 B per function) so more fit.
  Only functions that did **not** run on session A's title path (its two title runs, 1,887 names) were instrumented, so
  every flag that is set is a new function. Two builds, each run once over the whole path:
  - `game`: 5,461 main.dol game functions (0x8001da60-0x80256728).
  - `lib`: 1,056 functions at 0x802a0000-0x8031bf00 (NW4R range and other libraries) plus **994 of the 1,033 relF functions**.
- **relF coverage (obtained).** `relMain` allocates the decompressed size of `relF.bin` from `HEAP_MAIN` and links it; it
  loaded at the same address in all runs (module at 0x80c45820, `.text` at 0x80c458fc, read from the OS module list,
  also with untouched code). So the relF `.text` bytes were patched directly (branch to a trampoline in main.dol, return
  branch to the fixed address), recompressed with `nlzss_compress.py`, and put on the run's disc copy. 39 relF functions
  whose first word carries a relocation were skipped. The run booted and reached the first map, and 54 relF flags were set.
- **Not instrumented:** the SDK tail 0x80256728-0x802a0000 (OS/GX/DVD/...: instrumenting it stops the boot at frame 0, as
  session A found), compiler helpers, 1 function whose first instruction is a `bl`. Flags only show that a function ran.
- **Input:** Wiimote buttons injected as keys into the harness Dolphin (brought to the front, as in section 10), fresh user
  folder **without** the game save (so the game creates one), screenshots for viewing only.
- **Session A's title-start patch is not usable beyond the title.** With `seqSetSeq(1)` (start at the title, skipping the
  logo) the text-window bubble is not drawn and the prologue stops for good at the Pure Heart scene in `mac_02`; a control
  run with the same patch and no instrumentation stops at the same place, and an untouched boot passes it. So the measured
  runs boot normally: logo, "no save file, create?" -> Yes, opening story (`aa4_01`, skipped with 2), title, Start, file
  select, File 1, name "A", Done, Yes, "Save complete", prologue, `mac_02`. One patched run (it stopped at the heart) was
  kept only to place functions that first ran in the opening story at the stage where they run on the path (387 functions).
- **Player can move** (checked in both runs): after the heart scene in `mac_02`, `mario.x` went 0 -> 169.7 (right 1 s) ->
  0.03 (left 1 s) and the HUD is shown. Then walk 3 s each way and jump: no further new function.
- **Not exercised:** reading at normal speed (text advanced with 2 every 1.4 s), the Tippi pointer, the pause menu, leaving
  `mac_02`, the 1,800-frame title timeout.

### 15.2 Stages

Functions first seen in each stage (count / bytes). Game = main.dol game code. Lib = 0x802a0000+ (all unsplit, mostly NW4R).

| Stage | Game new | of which exact | not finished | relF | Lib |
|---|---|---|---|---|---|
| 0 boot extras: logo, save creation, opening story (`aa4_01`) | 39 / 16,524 | 34 / 9,248 | 5 / 7,276 | 9 / 19,020 | 75 / 18,656 |
| 0b title (missed by the title-start baseline) | 1 / 120 | 1 / 120 | 0 | 0 | 13 / 2,624 |
| 1 file select, name entry, save | 101 / 66,552 | 79 / 20,604 | 22 / 45,948 | 0 | 0 |
| 2 new file: first map change | 116 / 56,048 | 87 / 20,712 | 29 / 35,336 | 0 | 0 |
| 3 prologue cutscenes (`aa1_01`, `aa1_02`, `aa2_01`, `aa2_02`) | 589 / 284,940 | 422 / 99,744 | 167 / 185,196 | 18 / 8,200 | 15 / 2,592 |
| 4 first map `mac_02` (Flipside) until control | 291 / 128,120 | 198 / 43,592 | 93 / 84,528 | 27 / 6,428 | 3 / 796 |
| 5 player control (move, jump) | 17 / 14,876 | 5 / 1,028 | 12 / 13,848 | 0 | 0 |

Stage 0 is on the real boot path but before the title (session A started at the title). Library functions first seen in
stage 0 may also run later (no patched run for them). Stage 1 includes the message windows ("Use this name?", "Save
complete") and the save write.

### 15.3 Totals for the path (stages 1-5, game code)

**1,114 new functions / 550,536 B; finished 791 / 185,680 B; not finished 323 / 364,856 B** (in 107 units).

| Status of the 323 | Functions | Bytes |
|---|---|---|
| near-miss on a `wip/` branch | 227 | 189,748 |
| - of which does not build / not applied (`remeasure.md`) | 87 | 71,340 |
| - of which below 85% | 95 | 83,444 |
| - of which 85-95% | 35 | 24,632 |
| - of which 95% or better | 8 | 8,544 |
| - no measured % | 2 | 1,788 |
| huge, deferred | 36 | 124,364 |
| unsplit gap (`auto_` unit) | 44 | 37,596 |
| usable for the port (sections 14 / review notes: `msgMain`, `msgWindow_Entry`, `msgLoad`, imgdrv `func_80075554`) | 4 | 4,808 |
| on master below 100%, no `wip/` branch (`_hitEnt` 99.0%, `func_800e6a94` 85.1%, ...) | 6 | 4,552 |
| not attempted (`evt_npc_glide_to` 1,668, `evt_read_setup_file` 916, `evt_shop_set_defs` 716, ...) | 6 | 3,788 |

By size class: huge 53 / 185,820 B, large 111 / 131,352, medium 136 / 45,948, small 13 / 1,388, tiny 10 / 348.
Boot extras (stage 0): 5 unfinished / 7,276 B (`seq_logoDisp` 3,136 huge, `func_8011bc08` 2,256 and `func_8011ceb4` 1,100
in `fairy`, `msgWindow_Clear_Main` 768 usable, `func_80061a34` 16).
relF: 54 functions / 33,648 B ran, 9 exact, **45 unfinished / 32,116 B**. Lib range: 106 functions / 24,668 B, all unsplit.

**Units with the most unfinished bytes (stages 1-5)**

| Unit | New (n / B) | Not finished (n / B) | Biggest unfinished |
|---|---|---|---|
| `npcdrv` | 82 / 63,568 | 39 / 55,772 | `func_801b84d4` 7,248, `func_801ba124` 5,592, `func_801cdb84` 3,972 |
| `mapdrv` | 63 / 55,736 | 30 / 36,828 | `mapSetMaterialTev` 10,212, `mapLoad` 8,840, `mapSetMaterial` 1,800 |
| `mario_hit` | 52 / 40,040 | 17 / 23,604 | `func_80138b38` 4,764, `func_80134dd8` 2,352, `func_8013c6f0` 2,220 |
| `msgdrv` | 19 / 21,044 | 10 / 19,556 | `msgAnalize` 6,800, `msgDisp` 3,276, `msgWindow_Main` 2,060 |
| `animdrv` | 39 / 28,844 | 9 / 16,744 | `animPoseDisp_MakeExtTexture` 4,372, `renderProc` 3,420, `animPoseRefresh` 2,216 |
| `cam_road` | 14 / 17,836 | 7 / 16,300 | `func_800513d0` 3,464, `func_80050684` 3,172, `func_8004fa9c` 3,048 |
| `eff_sub` | 16 / 14,564 | 8 / 14,224 | `func_8005c47c` 11,564, `func_8005f1a8` 1,668, `func_8005f82c` 432 |
| `mario` | 56 / 20,372 | 19 / 13,280 | `marioReInit` 2,140, `marioPreDisp` 1,896, `func_80125998` 1,692 |
| `mario_motion` | 27 / 16,164 | 10 / 9,132 | `func_80148c28` 2,648, `marioSetJumpPara` 2,224, `marioFall` 880 |
| `mobjdrv` | 16 / 9,632 | 11 / 8,768 | `mobjHitEntry` 3,800, `mobjCalcMtx` 1,008, `mobjEntry` 724 |
| `hud` | 4 / 7,556 | 3 / 7,536 | `hudDisp` 3,612, `func_8019b0dc` 3,496, `hudReInit` 428 |
| `evt_door` | 17 / 7,888 | 7 / 6,948 | `func_800e47a8` 3,852, `evt_door_enable_disable_dokan_desc` 720 |
| `auto_func_800c4160_text` | 1 / 6,248 | 1 / 6,248 | `func_800c4160` 6,248 (unsplit) |
| `framedrv` | 13 / 5,956 | 11 / 5,804 | `func_80069b8c` 1,572, `func_80067c94` 1,040, `func_80068358` 944 |
| `evt_npc` | 43 / 13,168 | 7 / 5,760 | `evt_npc_walk_to` 2,280, `evt_npc_glide_to` 1,668 |
| `nameent` | 5 / 5,076 | 2 / 4,840 | `func_80182cc8` 2,964, `func_8018385c` 1,876 |

### 15.4 The 30 biggest unfinished new functions (stages 1-5)

| Function | Unit | Bytes | Status | Stage |
|---|---|---|---|---|
| `func_8005c47c` | eff_sub | 11,564 | huge/deferred | 3 |
| `mapSetMaterialTev` | mapdrv | 10,212 | near-miss, does not build | 1 |
| `mapLoad` | mapdrv | 8,840 | near-miss, does not build | 2 |
| `func_801b84d4` | npcdrv | 7,248 | huge/deferred | 4 |
| `msgAnalize` | msgdrv | 6,800 | huge/deferred | 1 |
| `func_800c4160` | unsplit | 6,248 | unsplit gap | 3 |
| `func_801ba124` | npcdrv | 5,592 | huge/deferred | 5 |
| `func_80138b38` | mario_hit | 4,764 | near-miss 82.6% | 3 |
| `animPoseDisp_MakeExtTexture` | animdrv | 4,372 | huge/deferred | 3 |
| `func_801cdb84` | npcdrv | 3,972 | huge/deferred | 3 |
| `func_800e47a8` | evt_door | 3,852 | huge/deferred | 3 |
| `mobjHitEntry` | mobjdrv | 3,800 | huge/deferred | 4 |
| `func_800d6674` | evt_sub | 3,628 | huge/deferred | 4 |
| `hudDisp` | hud | 3,612 | huge/deferred | 3 |
| `func_8019b0dc` | hud | 3,496 | huge/deferred | 3 |
| `func_800513d0` | cam_road | 3,464 | huge/deferred | 3 |
| `renderProc` | animdrv | 3,420 | huge/deferred | 1 |
| `msgDisp` | msgdrv | 3,276 | huge/deferred | 1 |
| `func_80055ce0` | camdrv | 3,176 | near-miss, does not build | 3 |
| `func_80050684` | cam_road | 3,172 | huge/deferred | 3 |
| `mtx_setup` | npcdrv | 3,172 | huge/deferred | 3 |
| `func_8004fa9c` | cam_road | 3,048 | huge/deferred | 3 |
| `func_80182cc8` | nameent | 2,964 | huge/deferred | 1 |
| `seq_mapChangeMain` | seq_mapchange | 2,868 | huge/deferred | 2 |
| `func_8009b1b8` | unsplit | 2,860 | unsplit gap | 3 |
| `func_801b0ed4` | npcdrv | 2,832 | huge/deferred | 4 |
| `func_801b4514` | npcdrv | 2,744 | huge/deferred | 3 |
| `npcEntry` | npcdrv | 2,740 | huge/deferred | 3 |
| `func_801c25d8` | npcdrv | 2,680 | huge/deferred | 3 |
| `func_801b2928` | npcdrv | 2,680 | huge/deferred | 4 |

### 15.5 relF functions that ran

54 functions / 33,648 B (stage 0: 9 in `relf_03`, the opening story; stage 3: 18 in `relf_02`; stage 4: 13 in `relf_02` and
14 in `relf_01`, of which 9 exact). Unfinished, by unit (all "not attempted" unless marked):
- `relf_03` (stage 0, 9 / 19,020 B): `_prolog` 16,916 (huge/deferred; symbol size as listed), `func_80ca8bd8` 796,
  `func_80ca8a94` 324, `func_80ca88cc` 312, `func_80ca8fc4` 244, `func_80ca8a04` 144, `func_80ca90b8` 144,
  `func_80ca8ef4` 104, `func_80ca8f5c` 36.
- `relf_02` stage 3 (18 / 8,200 B): `func_80c7ed74` 3,136 (huge/deferred), `func_80c7fbac` 1,292, `func_80c80790` 536,
  `func_80c7f9b4` 504, `func_80c7ec18` 348, `func_80c803c0` 332, `func_80c80280` 320, `func_80c80154` 300,
  `func_80c7e938` 212, `func_80c7ea0c` 204, `func_80c80590` 188, `func_80c8064c` 188, `func_80c7eb78` 160,
  `func_80c7ead8` 160, `func_80c8050c` 132, `func_80c80744` 76, `func_80c80708` 60, `func_80c800b8` 52.
- `relf_02` stage 4 (13 / 3,728 B): `func_80c4c300` 1,200, `func_80c4ad58` 440, `evt_machi_set_elv_descs` 376,
  `func_80c4c1dc` 292, `func_80c4c0a0` 224, `func_80c4b4d0` 216, `func_80c4b6ec` 216, `func_80c4b15c` 168,
  `func_80c4b7c4` 164, `func_80c4b868` 132, `func_80c4b8ec` 108, `func_80c4c7b0` 100, `func_80c4c180` 92.
- `relf_01` stage 4 (5 / 1,168 B): `func_80c47098` 632 (near-miss, does not build), `func_80c47310` 268 (near-miss 97.0%),
  `func_80c45c78` 116 (near-miss 90.3%), `func_80c46554` 92 (near-miss, does not build), `func_80c486f8` 60 (near-miss 80.0%).

### 15.6 Proposed priority order

1. **Make the path's "does not build" near-misses compile again** (87 functions / 71 KB), first those of stages 1-2:
   `mapLoad` 8,840, `mapSetMaterialTev` 10,212, `mapSetMaterial` 1,800, `_mapDispMapObj` 1,588, `marioReInit` 2,140,
   `mapSetTextureMatrix`, `fairyEntry`, `makeDisplayList`, `mapSetMaterialFogMapObj`, `mapReset`, `_animPoseDrawMtx`,
   `dispProc`, `msgDispKeyWait`, `FontDrawCode`, `FontDrawStart_alpha`. Cheap compared with new work, and the source
   exists; then hand-review for "usable" as in section 14. Every map load goes through `mapdrv`.
2. **Stages 1-2, the rest** (51 functions / 81 KB in total for the two stages): the message system (`msgAnalize` 6,800,
   `msgDisp` 3,276, `msgWindow_Main` 2,060 huge; `msgWindow_disp`, `selectWindow_Main`/`_Disp`, `_evt_msg_print`, the
   font functions), `nameent` (`func_80182cc8` huge, `func_8018385c`), `seq_mapChangeMain` 2,868 (huge), `animPoseRefresh`,
   `renderProc`, `bgdrv` `func_8004ec64`, `hitdrv` `_hitEnt` (99.0% on master) and `hitCalcVtxPosition`. These run on every
   text box and every map change, so every later milestone needs them.
3. **Player control** (stage 5: 12 functions / 13.8 KB) and the per-frame drivers a controllable map uses: `mot_walk`
   `func_80119040`/`func_80119584`, `npcdrv` `func_801ba124`, the 7 unsplit functions at 0x800ba858-0x800c9cf4 (split them
   first), the unfinished `mario`/`mario_motion`/`mario_hit` functions (46 / 46 KB, many near-misses at 85-98%), `hud` (`hudDisp`,
   `func_8019b0dc`), `framedrv`, `cam_road`.
4. **First map and prologue scripts** (stages 3-4: 260 functions / 270 KB): the `npcdrv` cluster (39 / 55.8 KB, mostly
   huge), `evt_npc`/`evt_door`/`evt_sub`, `eff_sub` `func_8005c47c` 11,564, unsplit `func_800c4160` 6,248, and the relF map
   code (`relf_01`/`relf_02`, 36 functions / 13 KB, mostly small and not attempted). Idea, not tested: a port milestone
   could skip the prologue by starting the new file in `mac_02`, which would postpone most of this group.
5. **Boot extras** (stage 0): `seq_logoDisp`, the two `fairy` functions and the `relf_03` opening-story code, only if the
   port keeps the logo and the opening story.

### 15.7 Appendix: every unfinished new function by unit (stages 1-5, plus relF)

Codes: H huge/deferred, D near-miss that does not build or is not applied, N<n> near-miss at n% (`remeasure.md`),
N? near-miss without a %, U usable for the port, G unsplit gap, P<n> on master at n% without a `wip/` branch,
A not attempted, s0 = first ran in stage 0.

- `npcdrv` (39, 55,772 B): func_801b84d4 7248 H, func_801ba124 5592 H, func_801cdb84 3972 H, mtx_setup 3172 H, func_801b0ed4 2832 H, func_801b4514 2744 H, npcEntry 2740 H, func_801c25d8 2680 H, func_801b2928 2680 H, func_801cb754 2096 H, func_801c3d94 2064 H, func_801c4afc 1604 D, func_801b7a20 1604 N45, func_801d1580 1564 N67, func_801be9c4 1296 N71, func_801b8064 1136 N75, func_801b5214 1120 N47, func_801c8760 996 N54, func_801ceb08 932 N61, func_801bb6fc 832 N73, npcReadSetupFile 800 N74, npcDispSub 740 D, npcAddPart 616 N62, func_801bd584 600 N30, _npcSetAnim 564 N57, func_801b0264 540 N77, func_801be7c8 508 N61, func_801ceeac 500 N19, func_801c8b98 432 N81, func_801adda4 332 D, func_801c3bc4 240 D, func_801aabe4 192 D, npcUpdateSetupFile 176 N72, npcNameToPtr 168 N76, npcDisp_general 164 D, func_801c2558 128 N78, npcGetDefense 120 D, npcDisp 28 D, npcSetAnim 20 N0
- `mapdrv` (30, 36,828 B): mapSetMaterialTev 10212 D, mapLoad 8840 D, mapSetMaterial 1800 D, mapSetPolygon 1616 N32, _mapDispMapObj 1588 D, _mapEnt 1512 N50, mapCalcAnimMatrix 1016 N27, mapGrpFlagOn 972 N94, mapGrpFlag4On 972 N94, mapSetTextureMatrix 888 D, mapEntryAnimation 828 N83, mapGrpFlagOff 816 D, mapGrpFlag4Off 816 D, makeDisplayList 648 D, mapSetMaterialFogMapObj 640 D, mapUnLoad 516 N93, mapObjFlagOn 472 N88, func_8007ee24 460 N86, func_8007eff0 460 N86, Locate 348 N93, mapObjSetColor 220 N87, mapReset 212 D, func_800808f0 196 N96, mapSearchDmdMaterial 172 D, mapSearchAnmObj 164 D, func_8008f324 132 N81, func_8008f2a4 128 N78, mapSetFog 80 D, mapResetPaperAmbColor 64 A, mapSetPaperAmbColor 40 N10
- `mario_hit` (17, 23,604 B): func_80138b38 4764 N82, func_80134dd8 2352 N87, func_8013c6f0 2220 N19, func_8013a9ac 2156 N96, func_80137180 2036 N98, func_80137974 1944 N94, func_8013c084 1644 N95, func_8013a464 1352 N80, func_8013d408 1328 N91, func_8013dc60 1204 N90, func_80138260 664 N90, func_8014209c 632 N97, func_801429fc 424 N87, func_80133ca0 284 N72, func_8013cf9c 232 N83, func_80134ba8 188 D, func_80142ba4 180 D
- `msgdrv` (10, 19,556 B): msgAnalize 6800 H, msgDisp 3276 H, msgWindow_Main 2060 H, msgWindow_disp 2024 N11, msgMain 1968 U, selectWindow_Main 996 N41, msgWindow_Entry 768 U, selectWindow_Disp 568 N18, msgLoad 556 U, msgDispKeyWait 540 D
- `relF/relf_03` (9, 19,020 B): _prolog 16916 H s0, func_80ca8bd8 796 A s0, func_80ca8a94 324 A s0, func_80ca88cc 312 A s0, func_80ca8fc4 244 A s0, func_80ca8a04 144 A s0, func_80ca90b8 144 A s0, func_80ca8ef4 104 A s0, func_80ca8f5c 36 A s0
- `animdrv` (9, 16,744 B): animPoseDisp_MakeExtTexture 4372 H, renderProc 3420 H, animPoseRefresh 2216 H, _animPoseDrawMtx 1888 D, animSetMaterial_Texture 1644 N82, animPoseSetEffect 1412 D, dispProc 948 D, animPoseSetLocalTime 520 D, animSetMaterial_ChangeTexture 324 D
- `cam_road` (7, 16,300 B): func_800513d0 3464 H, func_80050684 3172 H, func_8004fa9c 3048 H, func_80052734 2660 H, func_800533cc 2300 H, func_80052158 888 N81, func_80053d1c 768 N73
- `eff_sub` (8, 14,224 B): func_8005c47c 11564 H, func_8005f1a8 1668 N?, func_8005f82c 432 N87, func_8005fe84 244 N26, func_80060bc8 144 D, func_8005f9e8 92 D, func_8005fab0 40 N20, func_8005fad8 40 N20
- `mario` (19, 13,280 B): marioReInit 2140 D, marioPreDisp 1896 D, func_80125998 1692 N77, marioMakeDispDir 1172 N75, marioHandleSqaush 924 N92, func_801289bc 864 D, marioUpdateRespawnPos 832 N68, func_80126e6c 732 N78, func_8012a168 492 D, func_80127f5c 412 D, func_801280f8 324 N85, func_80123f0c 296 N54, marioSetPaneBoundaries 280 N68, func_8012c948 272 N93, func_8012a064 260 D, marioUpdateCatch 244 D, func_8012b2c4 172 D, func_8012b218 172 D, marioIsAnimFinished 104 N69
- `relF/relf_02` (31, 11,928 B): func_80c7ed74 3136 H, func_80c7fbac 1292 A, func_80c4c300 1200 A, func_80c80790 536 A, func_80c7f9b4 504 A, func_80c4ad58 440 A, evt_machi_set_elv_descs 376 A, func_80c7ec18 348 A, func_80c803c0 332 A, func_80c80280 320 A, func_80c80154 300 A, func_80c4c1dc 292 A, func_80c4c0a0 224 A, func_80c4b4d0 216 A, func_80c4b6ec 216 A, func_80c7e938 212 A, func_80c7ea0c 204 A, func_80c80590 188 A, func_80c8064c 188 A, func_80c4b15c 168 A, func_80c4b7c4 164 A, func_80c7eb78 160 A, func_80c7ead8 160 A, func_80c8050c 132 A, func_80c4b868 132 A, func_80c4b8ec 108 A, func_80c4c7b0 100 A, func_80c4c180 92 A, func_80c80744 76 A, func_80c80708 60 A, func_80c800b8 52 A
- `mario_motion` (10, 9,132 B): func_80148c28 2648 N83, marioSetJumpPara 2224 N36, marioFall 880 D, func_8014a2bc 744 N98, func_80144908 692 N81, func_8014465c 684 N79, marioSetFallPara 532 D, marioLandCamShake 436 D, marioChangeCharacter 148 N87, func_8014ab68 144 N90
- `mobjdrv` (11, 8,768 B): mobjHitEntry 3800 H, mobjCalcMtx 1008 N88, mobjEntry 724 D, func_8002dfc4 692 N74, func_8002d2c0 672 N64, func_8002e278 592 N26, func_80029e50 492 N79, mobjSetPosition 256 N89, func_8002ea54 184 N54, mobjNameToPtr 180 N88, func_8002d914 168 N78
- `hud` (3, 7,536 B): hudDisp 3612 H, func_8019b0dc 3496 H, hudReInit 428 N71
- `evt_door` (7, 6,948 B): func_800e47a8 3852 H, evt_door_enable_disable_dokan_desc 720 D, evt_door_set_dokan_descs 636 D, evt_door_enable_disable_door_desc 624 D, evt_door_set_map_door_descs 496 D, evt_door_enable_disable_map_door_desc 492 D, evt_door_flag_onoff 128 D
- `auto_func_800c4160_text` (1, 6,248 B): func_800c4160 6248 G
- `framedrv` (11, 5,804 B): func_80069b8c 1572 D, func_80067c94 1040 N49, func_80068358 944 D, func_8006a1b0 508 D, func_800698ac 412 D, func_80069420 364 D, func_80069334 236 D, func_8006958c 224 N80, func_800691c0 196 N60, func_80069284 176 D, func_80068254 132 N87
- `evt_npc` (7, 5,760 B): evt_npc_walk_to 2280 H, evt_npc_glide_to 1668 A, evt_read_setup_file 916 A, func_800fe92c 324 A, evt_npc_get_unitwork 236 D, evt_npc_set_unitwork 236 D, evt_npc_flip 100 A
- `nameent` (2, 4,840 B): func_80182cc8 2964 H, func_8018385c 1876 N66
- `guide` (7, 4,764 B): runMode2Main 2300 N83, func_8012167c 644 N80, guideReInit 600 D, runMode5Main 512 D, guideDispMain 396 D, runMode1Main 172 N57, func_801215f0 140 N89
- `effdrv` (3, 3,940 B): func_800623f8 2316 H, func_80061eb8 1344 N90, effEntryType 280 N73
- `camdrv` (3, 3,664 B): func_80055ce0 3176 D, func_80056948 280 D, func_80055c10 208 D
- `evt_sub` (1, 3,628 B): func_800d6674 3628 H
- `eff_pure_heart` (2, 3,620 B): func_80095cf0 2596 H, func_80094e44 1024 D
- `mario_sbr` (4, 3,512 B): func_80153978 1492 D, func_80154694 1376 N46, func_80152fec 352 N83, func_80153854 292 D
- `fontmgr` (7, 3,464 B): FontDrawStringMtx 1024 N45, FontDrawStringVecPitch 968 N35, FontDrawCode 536 D, FontDrawCodeMtx 448 D, FontDrawStart_alpha 216 D, FontDrawColorIDX 152 N79, kanjiGetWidth 120 N?
- `seq_mapchange` (2, 3,276 B): seq_mapChangeMain 2868 H, _unload 408 N96
- `evt_eff` (2, 3,272 B): evt_eff 2444 H, func_800e6250 828 P99.5
- `bgdrv` (4, 2,972 B): func_8004ec64 2264 H, func_8004e4b0 344 N67, func_8004e608 264 D, func_8004f5f0 100 N81
- `auto_func_8009b1b8_text` (1, 2,860 B): func_8009b1b8 2860 G
- `mot_walk` (2, 2,688 B): func_80119040 1348 N74, func_80119584 1340 N65
- `hitdrv` (2, 2,620 B): _hitEnt 1360 P99.0, hitCalcVtxPosition 1260 N39
- `icondrv` (4, 2,556 B): iconNumberDispGx 1324 N65, iconEntry 668 D, iconGetTexObj 400 D, func_80074fe8 164 N86
- `spmario_snd` (2, 2,556 B): func_80238b04 1484 N75, spsndENVOn_f_d 1072 N92
- `auto_func_800c2f70_text` (1, 2,504 B): func_800c2f70 2504 G
- `mot_stay` (1, 2,488 B): func_80111fe8 2488 N71
- `seq_game` (4, 2,204 B): seqGamePreloadConnectedMaps 972 N81, seqGamePreloadScriptsSpawnedNpcs 520 N88, seqGameReadConnectedMapNames 516 N69, seq_gameInit 196 N75
- `auto_func_800b69ac_text` (1, 2,200 B): func_800b69ac 2200 G
- `itemdrv` (2, 2,176 B): itemEntry 2044 D, itemNameToPtr 132 N87
- `mario_acrobat` (1, 2,124 B): func_8012db74 2124 N55
- `evt_mobj` (1, 2,072 B): evt_mobj_blk 2072 H
- `evt_env` (2, 2,048 B): func_800e6a94 1288 P85.1, func_800e679c 760 P99.8
- `evt_msg` (1, 2,004 B): _evt_msg_print 2004 N89
- `mot_swim` (1, 1,960 B): func_80114fa4 1960 N74
- `cam_shift` (2, 1,824 B): func_80054080 1796 N42, func_80054784 28 D
- `windowdrv` (1, 1,792 B): func_80039d40 1792 D
- `dispdrv` (1, 1,784 B): func_8005b60c 1784 N86
- `auto_func_800bb8c0_text` (1, 1,764 B): func_800bb8c0 1764 G
- `auto_func_800b606c_text` (1, 1,740 B): func_800b606c 1740 G
- `auto_func_8009c61c_text` (1, 1,696 B): func_8009c61c 1696 G
- `fairy` (2, 1,660 B): fairyEntry 872 D, _fairyReInit 788 N81
- `auto_func_800bad84_text` (1, 1,644 B): func_800bad84 1644 G
- `imgdrv` (1, 1,516 B): func_80075554 1516 U
- `auto_func_8009bce4_text` (1, 1,488 B): func_8009bce4 1488 G
- `auto_func_800ae3dc_text` (1, 1,188 B): func_800ae3dc 1188 G
- `auto_func_8009ad28_text` (1, 1,168 B): func_8009ad28 1168 G
- `relF/relf_01` (5, 1,168 B): func_80c47098 632 D, func_80c47310 268 N97, func_80c45c78 116 N90, func_80c46554 92 D, func_80c486f8 60 N80
- `shadowdrv` (3, 1,156 B): cylinder 424 D, shadowEntryMode 368 N46, shadowEntry 364 N24
- `eff_spm_get` (1, 1,004 B): func_80093c34 1004 N19
- `auto_func_800c2ba4_text` (1, 972 B): func_800c2ba4 972 G
- `auto_func_800b7244_text` (1, 944 B): func_800b7244 944 G
- `auto_func_8009c2b4_text` (1, 844 B): func_8009c2b4 844 G
- `auto_func_800c99a8_text` (1, 844 B): func_800c99a8 844 G
- `auto_func_8009ccbc_text` (1, 804 B): func_8009ccbc 804 G
- `evt_snd` (1, 732 B): evt_snd_get_bgm_wait_time 732 N64
- `evt_cam` (1, 728 B): evt_cam3d_evt_zoom_in 728 N96
- `mario_fairy` (1, 716 B): func_801311bc 716 N82
- `evt_shop` (1, 716 B): evt_shop_set_defs 716 A
- `mot_mega_star` (1, 716 B): func_80118bbc 716 N86
- `auto_func_800c3c30_text` (1, 684 B): func_800c3c30 684 G
- `auto_func_800c3edc_text` (1, 644 B): func_800c3edc 644 G
- `evt_mario` (2, 632 B): evt_mario_key_off 416 D, evt_mario_tamara_chg_mode 216 D
- `auto_func_800c39bc_text` (1, 628 B): func_800c39bc 628 G
- `auto_func_800c9cf4_text` (1, 620 B): func_800c9cf4 620 G
- `mario_status` (1, 596 B): func_80154ce8 596 N76
- `auto_func_800c2990_text` (1, 532 B): func_800c2990 532 G
- `auto_func_800ba668_text` (1, 496 B): func_800ba668 496 G
- `auto_func_800bb6fc_text` (1, 452 B): func_800bb6fc 452 G
- `offscreen` (1, 396 B): offscreenEntry 396 D
- `auto_func_800bac00_text` (1, 388 B): func_800bac00 388 G
- `auto_func_800ba858_text` (1, 376 B): func_800ba858 376 G
- `casedrv` (1, 352 B): caseDelete 352 N83
- `auto_func_800accfc_text` (1, 328 B): func_800accfc 328 G
- `auto_func_800bdb24_text` (1, 324 B): func_800bdb24 324 G
- `mot_fairy_other` (1, 312 B): func_80170384 312 D
- `auto_func_800ace44_text` (1, 308 B): func_800ace44 308 G
- `levelupwindow` (1, 304 B): func_801817b8 304 N88
- `auto_func_800bb3f0_text` (1, 304 B): func_800bb3f0 304 G
- `extdrv` (1, 296 B): extLoadTexture 296 N91
- `auto_func_800ba430_text` (1, 288 B): func_800ba430 288 G
- `auto_func_800bd97c_text` (1, 288 B): func_800bd97c 288 G
- `auto_func_800ba55c_text` (1, 268 B): func_800ba55c 268 G
- `treasuremap` (1, 264 B): func_8019c234 264 D
- `auto_func_800b5f68_text` (1, 260 B): func_800b5f68 260 G
- `evt_item` (1, 236 B): evt_item_entry 236 P99.7
- `auto_func_800ba9d0_text` (1, 232 B): func_800ba9d0 232 G
- `evt_hit` (1, 228 B): func_800eadec 228 D
- `auto_func_800b6864_text` (1, 228 B): func_800b6864 228 G
- `evt_map` (1, 220 B): evt_mapobj_color 220 D
- `map_data` (1, 216 B): mapDataEvtPtr 216 N83
- `auto_func_800bb520_text` (1, 216 B): func_800bb520 216 G
- `auto_func_800c98d8_text` (1, 208 B): func_800c98d8 208 G
- `auto_func_800bda9c_text` (1, 136 B): func_800bda9c 136 G
- `auto_func_800cbf18_text` (1, 132 B): func_800cbf18 132 G
- `auto_func_800b75f4_text` (1, 132 B): func_800b75f4 132 G
- `auto_func_800acc54_text` (1, 128 B): func_800acc54 128 G
- `evt_seq` (1, 80 B): evt_seq_wait 80 P99.0
- `acdrv` (1, 80 B): acIsRunning 80 D
- `auto_03_800ACCD4_text` (1, 40 B): func_800accd4 40 G
- `auto_03_800B6738_text` (1, 36 B): func_800b6754 36 G
- `auto_03_800BA550_text` (1, 12 B): func_800ba550 12 G

### 15.8 Usable for the port: first-map path (kept up to date by sessions B and C)

Same meaning as section 14: a function that is not exact but whose only difference to the original is register numbering, instruction order or label/pool naming (classifier `REG_ONLY`, `POOL_ONLY`, `ORDER_ONLY` or `COSMETIC_MIX`), or one that a hand review found logic-equivalent. Each row names the exact `wip/` branch (all pushed to `origin`; use the branch, not the older one of the same name). Anything with a logic difference stays out of this table. Sessions B and C: add a row here whenever you leave a near-miss that qualifies; keep rows in the order added.

**UPDATE 2026-12-25 (B): most rows below are now EXACT on master, so use master for them** (msgAnalize, msgDisp, msgWindow_disp, selectWindow_Disp, renderProc, func_8019b0dc, func_8006a3ac, func_80067c94, func_8006a1b0, func_800680a4, func_80069a48, mapSetMaterial, _mapDispMapObj, mapSetMaterialTev, marioReInit, func_8017e880, func_8017e320, all of cam_road, the 15 biggest npcdrv functions). mapMain, animPoseEntry and animPoseDrawShape followed on 2026-12-25. animGroupBaseAsync followed (bf54be7). `wip/port-usable` (head 66ba9f7, master ff134fd merged in) now holds only the six that are still not exact: hitCalcVtxPosition 96.67, hudDisp 99.61, mapLoad 99.79, seq_mapChangeMain 99.11, getTag 99.55, parseGet1Next 99.71 (with parseTagGet1 returning s32). See `notes/port-usable-branch.md`.

**SESSION D: take everything from the branch `wip/port-usable` (origin of `spm-decomp`).** It is the one cumulative integration branch of all usable near-miss functions below (it replaces `wip/port-msg-anim`), rebased on `origin/master` whenever master moves, built with both checksums OK, no exact function dropped, `check_values` clean (rule in `CLAUDE.md`). The per-function rows below stay as the record and give the individual branch and the reason. Contents and status of the branch are listed in `notes/resume-B.md`.

| Function | Unit | Size | `wip/` branch | Label | Reason |
| `evt_machi_set_elv_descs` | relf_02 | 376 | `wip/evt_machi_set_elv_descs` | ORDER_ONLY | Same calls, stores and loop; one `addi` (the loop counter) sits one instruction later than in the original. Uses `ElvTable`/`ElvEntry`/`ElvCtx` structs and the original assert label offsets (`lbl_80cb3484 + 8/0x14`). Builds on current master. |
| `func_80c4c7b0` | relf_02 | 100 | `wip/func_80c4c7b0` | REG_ONLY | Same camera/sequence test (`projectionType == 1` gives 2, else 0, written as the original mask idiom); register numbers only. |
| `func_80c4b15c` | relf_02 | 168 | `wip/func_80c4b15c` | REG_ONLY | Same name search over the table (entry 0x2c bytes, name at +4); r30/r31 hold table and count swapped. |
| `func_80c4ad58` | relf_02 | 440 | `wip/func_80c4ad58` | ORDER_ONLY | Switch a table entry's two resources on or off (flag bit per entry, `func_800e0d78` / `caseDelete`); same calls and loads, register numbering and one instruction order differ. |
| `func_80c4c1dc` | relf_02 | 292 | `wip/func_80c4c1dc` | LOGIC by classify_diff (branch layout), hand-reviewed same behaviour | Random-walk step clamped to the min/max arguments: same calls, constants and compares, but the final clamp is laid out with different branches (`blt` plus fall-through vs the original's `bge`/`b`). Usable, but not classifier-proven; session D should confirm before relying on it. |
| `func_80c7ea0c` | relf_02 | 204 | `wip/func_80c7ea0c` | COSMETIC_MIX (ORDER; REG) | Allocates the six-pose work block and loads each pose with its animation, then queues the draw callback; the original loads the animation name before storing the pose id, ours stores first (one load/store pair swapped, one register number). |
| `func_80c80154` | relf_02 | 300 | `wip/func_80c80154` | LOGIC by classify (one `lfs` fewer), hand-reviewed same behaviour | Sets up every particle of the work block (target x moved by the offset towards the middle, copies of two coordinates, `angleABf`, a random speed, state 1) and marks the block ready. The classifier flags `lfs` 16 vs 15 and the load/store order inside the two branches: the original reloads `f08` at the start of each branch, ours reuses the register from the compare. Between the compare and the reload there is only the branch itself (no call, no store), so the value cannot change. Everything else (constants, calls, stores, loop) is the same; float registers and the r29/r30 pair differ. |
| `func_80c80280` | relf_02 | 320 | `wip/func_80c80280` | LOGIC by classify (one `lfs` fewer), hand-reviewed same behaviour | Same shape and same cause as `func_80c80154` (mirror image: subtract on the right side, add on the left; speed is `one * (one + frand(..)) / d`). No call or store between the compare and the reload. |
| `func_80c803c0` | relf_02 | 332 | `wip/func_80c803c0` | LOGIC by classify (one `stfs` fewer), hand-reviewed same behaviour | Places every particle at the partner NPC (`npcNameToPtr` on the original name label) with a random delay and speed, state 10, and clears bit 1 of each pose entry. The original stores `particle->f18` twice in a row (the NPC y, then y plus an offset) with only float arithmetic in between; ours keeps just the second store, so the final memory is identical and no call or read sits between them. Registers: the two data-pointer registers r29/r30 are swapped. |
| `func_80c7f9b4` | relf_02 | 504 | `wip/func_80c7f9b4` | ORDER_ONLY | Resets every particle and its pose entry (random x/z, identity matrix with the position in the translation column, a random kind from `rand() % (count / 2)`, a time stamp from `gp` plus `rand()`, a second random value for kinds 2 and 4), then clears the ready byte. Same calls, constants and stores. The only difference is the order in which the float constants (`frand` limits, the int-to-float magic double) are hoisted into f27-f31: the magic double lands in f31 in ours and f29 in the original. The branch also carries `func_80c803c0`'s source. |
| `func_80c80790` | relf_02 | 536 | `wip/func_80c80790` | COSMETIC_MIX (ORDER; REG) | Reads the script arguments and sets four output values (x, y, width, height of a screen box): with the first argument 0 it takes them from `func_80153978` for Mario's slot, otherwise it projects the partner's position to the screen (`marioGetScreenPos`), asks `func_80154694` for the box and grows it by a constant factor around its centre. Same calls and arithmetic; the differences are the saved register holding the script argument pointer (r30 in ours, r31 in the original), the value register of the position copy and one swapped load/store order. The callee signatures (`func_80153978`, `func_80154694`) are guessed from the call sites. |
| `func_80c7fbac` | relf_02 | 1292 | `wip/func_80c7fbac` | ORDER_ONLY (150 differing lines, all register numbering and ordering) | Per-frame update of the particle group: for each active particle a state switch (0/8 idle with a random jump, 1 move toward a target and face it, 5 hop with gravity, 10 fly to the target, spin and fade out), then a second pass that advances each pose's animation frame from the elapsed time (`gp->time`). Same calls, constants, loops and stores; only the saved-register numbering (ours r20-r31, the original r19-r31) and the hoisted-constant register order differ. The 64-bit time maths is the same as `func_80c803c0`. Uses the group array and `groupCount` from `func_80c7ec18`. |
| `func_80c46554` | relf_01 | 92 | `wip/func_80c46554-2` | ORDER_ONLY | Sets the object's angle from its x position (`reviseAngle` of one of two constants, split at the x threshold). Same compare, calls and stores; only one `lfs` of the threshold constant sits one slot later in ours. |
| `func_80ca8fc4` | relf_03 | 244 | `wip/func_80ca8fc4` | LOGIC by classifier (`lbzu` vs `lbz`+`addi`), hand-reviewed same behaviour | Display callback of the opening story: sets a fade colour (fixed rgb from a table, alpha from a script value), runs the actor's pose and draws it in three passes. The original reads the three colour bytes with one update-form load (`lbzu`) and ours with a separate `addi`; the bytes, stores and calls are the same. |
| `func_80ca8bd8` | relf_03 | 796 | `wip/func_80ca8bd8` | LOGIC by classifier (`lbzu` vs `lbz`+`addi`, stack slots of the two colour copies), hand-reviewed same behaviour | Display callback of the opening story: sets up the GX state (no culling, no fog, one channel with a fixed colour and an alpha from a script value, one TEV stage, blend, Z, copied-screen texture) and draws a textured quad scaled by a camera field. Same GX calls with the same arguments in the same order and the same four vertices; only the byte-load form of the colour copies and the stack slots of the colour temporaries differ. |
| `evt_npc_glide_to` | evt_npc | 1668 | `wip/evt_npc_glide_to` | LOGIC by classifier (hand review: same behaviour; 44 of 443 lines differ) | Session A 2026-12-24, value check CLEAN. Differences: float registers of x/y/z/time (`f26/f27/f30/f29` in the original), operand order of two `fmadds` (original `diff*delta`, ours `delta*diff`, its scheduling of the second `lfs`), and `frsp`/`lfs` register pair in the `np->limit_time` assert. Needs `time = time;` in the empty `speed <= 0` branch to get the original branch shape. Asserts use the pool at `lbl_80330f4c` (0x37 file, 0x5B condition, 0x6A/0x88/0x9B messages). |
| `evt_npc_walk_to` | evt_npc | 2280 | `wip/evt_npc_walk_to` | LOGIC by classifier (not hand-reviewed; 111 of 590 lines differ) | Session A 2026-12-24, value check CLEAN. Open: `(speed*dt - 0.0f)` is folded to a plain multiply here but kept as `fmsubs` with a loaded 0.0 in the original; `frsp` before the `speed <= 0.1f` compare; the three `lbl_80330d58` vector copies; float scheduling. Uses int-word struct copies (`EvtNpcPos3`) for vectors, which is what gives the original `lwz/stw`. **Review before using.** |
| `func_800e47a8` | evt_door | 3852 | `wip/func_800e47a8` | LOGIC by classifier, but opcode counts and calls now equal; remaining: 12 `addi`s, register numbering (363 of 1,019 lines differ) | Session A 2026-12-24, value check NOTE only (the unit's own `evt_door_wp` duplicates `lbl_805ae020`). Open: the three-word table copies (original: first word direct, other two via an `addi` pointer), local register numbering. **Review before using.** |
| `evt_read_setup_file` | evt_npc | 916 | `wip/evt_read_setup_file` | LOGIC by classifier (hand review: same loads and calls; 48 of 243 lines differ) | Session A 2026-12-24, value check CLEAN. Only difference: the three-word copies of the spawn positions from `lbl_80330d58` use direct `0x90(r31)` offsets where the original builds `addi r3,r31,0x90` for the second and third word (8 `addi`s). Everything else (switch, strings `ls1_`..`tak_00` at pool `lbl_80330f4c`+0x183.., calls) matches. |
|---|---|---|---|---|---|
| `mapSetFog` | mapdrv | 80 | `wip/mapSetFog-2` | REG_ONLY | Same instructions and order; only register numbers differ (original wp in r11 and fogId*0x14 in r9). Builds on current master. |
| `mapSearchAnmObj` | mapdrv | 164 | `wip/mapSearchAnmObj-2` | REG_ONLY | Same loop; r29/r30/r31 hold entry, count and animCount in a different permutation. |
| `mapSearchDmdMaterial` | mapdrv | 172 | `wip/mapSearchDmdMaterial-2` | REG_ONLY | Same loops and calls; register numbering only. Needs the two local typedefs `MapFileMaterialName` and `MapFileMaterialNameTable` that the branch defines in `mapdrv.c`. |
| `mapReset` | mapdrv | 212 | `wip/mapReset-2` | COSMETIC_MIX (ORDER; REG) | Hand-reviewed from the fdiff report (14 register-only lines, 2 symbol-name lines `wp` vs `lbl_805adff0`, 0 other): same calls, stores and order; group/entry registers r29/r30 swapped. Uses `*(s32 *) wp->unknown_0x6a4 = 0` (header field is still `u8[4]` on master) and needs `#include <spm/memory.h>` in `mapdrv.c`. |
| `mapSetTextureMatrix` | mapdrv | 888 | `wip/mapSetTextureMatrix-2` | IDENTICAL (classifier, boot-path 12.2b; was LOGIC before it learned swapped `fcmpu` read only by `beq`/`bne`) | Hand review (session C), now confirmed by the classifier: fdiff line-by-line = 27 register/label lines, 0 other; the classifier's LOGIC comes from `fcmpu a,b` vs `fcmpu b,a` (5 scale/translate/rotation tests); every `fcmpu` is followed only by `beq`/`bne` (checked in the original asm), so the operand order cannot change behaviour. Needs the header prototype `void mapSetTextureMatrix(MapFileMaterial *)` (replaces the `UNKNOWN_FUNCTION` line) and the `MapTexLayerXform` typedef in `mapdrv.c`, both on the branch. |
| `mapSetMaterialFogMapObj` | mapdrv | 640 | `wip/mapSetMaterialFogMapObj-2` | LOGIC by classifier, hand-reviewed equivalent | Hand review (session C, from the fdiff report, 5 builds): the 54 differing lines are float register numbering (`t`/`1-t` in f3/f4 swapped), symbol names (`wp`, `fogTypeTable`, local pool labels), the four `0xFF` white-colour bytes read from our own `static const GXColor` instead of the original four 1-byte objects `lbl_805b01e4..e7` (same value 0xFF), and one `lwz r4,0x3c(r1)` scheduled earlier. No other opcode differs; calls to `GXSetFog` and all constants match. Needs the header prototype `void mapSetMaterialFogMapObj(MapObj *)` (replaces the `UNKNOWN_FUNCTION` line), on the branch. |
| `seq_mapChangeMain` | seq_mapchange | 2,868 | `wip/seq_mapChangeMain` (76347aa) | LOGIC by classifier (99.11%), **hand-reviewed by B 2026-12-22: usable** (113 block pairs, 17 cases, 188 values equal; cases 14/15 `stage++`: the original has two identical blocks, ours one shared block, same field/value; the extra `lfs` is case 16 `cam->unknown_0x10c = mp->position.y` reloaded instead of reusing f1, only camera fields written in between; headers: `bool mapLoad` (same line as `wip/mapLoad-3`), `bool func_8004e10c` (callers `cmpwi r3,0`), no exact function drops; the TEMPORARY `seq_mapchange_c_string_order` helper is now dead code: remove before linking) | All 17 switch cases written from the assembly; 8 builds of register numbering (ptr/i/cur/n/file/mn/bn order). Remaining: `name`/`mapName` locals take r29/r25 instead of r25/r28, cases 14/15 `stage++` reuse a register, one extra `lfs` of `lbl_805b306c`, stack copy of `count`/`ver` read order. Strings (`pause.tpl`, `p_dot_*`) are all code strings; assert text `ver == SETUPOBJ_FORMAT_VERSION` matches. `seq_mapchange_c_string_order` helper still present (shrinks only when the real function replaces all its strings). Header changes with it: `mapLoad` returns bool, `func_8004e10c` prototype, `SeqMapChangeWork.msgIdx/loadCnt`. |
| `seq_gameInit` | seq_game | 196 | `wip/seq_gameInit-2` | REG_ONLY (99.39%) | Only saved-register numbering of `mapName`/`globals`/`noCursor` differs; declaration order tried 5 ways. Pool-pad helper `seqGameStringPoolPad2` kept. |
| `seqGamePreloadScriptsSpawnedNpcs` | seq_game | 520 | `wip/seqGamePreloadScriptsSpawnedNpcs-2` | REG_ONLY (99.46%) | Register numbering and pool label names only. Header: parameter is `s32 * script`. `seq_gameInit` must come from `wip/seq_gameInit-2` (the helper branches carry an older version). |
| `seqGameReadConnectedMapNames` | seq_game | 516 | `wip/seqGameReadConnectedMapNames-2` | REG_ONLY (98.14%) | Register numbering only (`name`/`wp`/`dokan`). Needs header prototype `void seqGameReadConnectedMapNames();`. `seq_gameInit` must come from `wip/seq_gameInit-2` (the helper branches carry an older version). |
| `seqGamePreloadConnectedMaps` | seq_game | 972 | `wip/seqGamePreloadConnectedMaps-2` | REG_ONLY (99.05%) | Register numbering only after comparing the `fileAsyncf` result as `s32` against -1. |
| `msgDispKeyWait` | msgdrv | 540 | `wip/msgDispKeyWait-pool-2` | COSMETIC_MIX by hand review (92.44%; classifier could not parse the function) | Hand review of the fdiff report (session C): 32 differing lines are label names and float register numbering (`f4`/`f5` in one `fadds`/`fsubs` pair), one extra `fmr f4,f3` copy and one `fadds` scheduled earlier. No opcode, constant or call differs. Header: signature change in `msgdrv.h` comes with the branch. `check_values.py` only covers exact functions, so it does not check this one (unit run: 17 exact functions, 0 findings). |
| `dispProc` | animdrv | 948 | `wip/dispProc-2` | REG_ONLY (98.12%) | Classifier REG_ONLY. The original passes a second argument to `materialProc`: the branch now gives it two parameters (header and definition; the only caller is `dispProc`) and wraps it in `#pragma dont_inline on`, without which it is inlined into `dispProc` (0%). `materialProc` stays 100%. Constants come from our own pool labels; `check_values.py` does not cover non-exact functions, so the values were not checked by tool. Header: `renderProc(s32, s32)` prototype comes with the branch. |
| `guideReInit` | guide | 436 | `wip/guideReInit-2` | REG_ONLY (99.60%) | Written from the assembly (no earlier wip existed). Differences: local pool label names for the two `Vec3` constants, one register pair (`li r3,2` vs `li r0,2`). Strings `FRY_infom`/`FRY_info2`/`S_2` are first in the unit pool, so no helper needed. |
| `hudReInit` | hud | 380 | `wip/hudReInit-2` | REG_ONLY (99.49%) | r30/r31 swap only (two declaration forms tried). |
| `func_8004e608` | bgdrv | 140 | `wip/func_8004e608-2` | REG_ONLY (99.02%) | Register numbering of the unrolled recursion (`image`/`bit`/`i`); two declaration orders tried. |
| `func_8004ec64` | bgdrv | 2,264 | `wip/func_8004ec64` (e1381f7) | COSMETIC_MIX (ORDER; REG) by classify_diff | Session A 2026-12-25. Map background draw callback (the black background on the first map): fills the screen quad with the blend colour, then up to 32 textured quads per flag bit. Same calls, constants, loops and GX state as the m2c draft (all arguments checked by hand). Differences: saved-register numbering of floats (half/width/height), the stack slot of three 4-byte colour temporaries, and the scheduling of the four-component blend multiply. Adds the fields `blend[4]` and `colorS10` to `BgWork` (bgdrv.c only) and local `GXPosition3f32`/`GXTexCoord2f32` inlines; the 20-build cap was reached. |
| `lightEntry` | lightdrv | 816 | `wip/lightEntry-2` | LOGIC by classifier (address computation of the three attn table loads: orig `slwi`/`subf` + three `lfsx`, ours folds to `mulli` + offsets; one saved register more; string pool offsets shifted because `lightInit` is still a stub on master), hand-reviewed same behaviour | Session A 2026-12-25. Re-based the old wip on master's header (prototype replaces `UNKNOWN_FUNCTION(lightEntry)`, adds `#include <msl/stdio.h>`). Same flow as the original: unique-name search with `%s_%04d`, free-slot search with the two assert checks, memset, name copy, position/rotation/colour/spot/attn stores, flag per type (0 -> 0x8000, 1 -> 0x1000, 2 -> 0x2000, 3 -> 0x4000), bit 2 of the argument -> 0x80, returns the slot. 8 builds. |
| `func_8004e10c` | bgdrv | 932 | `wip/func_8004e10c-2` | LOGIC by classifier (only stack-slot immediates of the colour temporaries and register numbers; opcode counts equal, 0 pool-offset lines), hand-reviewed same behaviour | Session A 2026-12-25. Old wip (97.34%) re-applied on master (`func_8004e710` now takes a `GXColor`; `BgWork` fields `color2`, `rect[4]`, `BgEntry` `tpl/x/y`). Loads a background TPL by name into entry `id` (async file read, fallback to a green colour when missing). The branch also holds `func_8004ec64` with the same `BgWork`; take both. 3 builds. |
| `func_8019c234` | treasuremap | 264 | `wip/func_8019c234-2` | REG_ONLY (classify_diff; 8 of 71 lines differ, all register numbers) | Session A 2026-12-25, rewritten on master's `TmEntry`/`TmWork` (the old wip was a cast-heavy 94.23% version). Clears the 12-byte flag block of the treasure-map work, then for every map entry whose name equals the current map name and whose flag `GSWF(190 + i)` is clear it puts the entry's position, a marker pointer and `(item << 8) | i` into the first free of Mario's 10 marker slots (stride 0x18). Mario is r29 here instead of r31 (6 builds, 5 declaration shapes). |
| `func_802498f4` | search | 456 | `wip/func_802498f4-2` | LOGIC by classifier (opcode counts: 2 `li` more, 3 `lbz` fewer), hand-reviewed same behaviour (original bytes at `lbl_805b6485..87` are 0, 0, 0xff = our values) | Session A 2026-12-25. Old wip (90.70%) re-applied on master and improved to 18 of 118 lines differing: stage passed unmasked (`s32`), kc starts from a const colour. Search-light TEV stage callback: while the search state is 1..3 and bit 0 of its flags is set it adds one TEV stage (kc.r = 255 * pulse, grey = 255 - 48 * pulse). The original reads the kc bytes from sdata2 symbols, ours uses immediates; pool labels differ. Needs `#include <spm/system.h>` in search.c. 3 builds. |
| `mapSetPaperAmbColor` | mapdrv | 40 | `wip/mapPaperAmbColor-2` | ORDER_ONLY by classify_diff | Session A 2026-12-25. Copies a colour byte by byte into `wp->paperAmbColor`; only the load/register order differs (orig loads r, g first). 4 builds. |
| `mapResetPaperAmbColor` | mapdrv | 64 | `wip/mapPaperAmbColor-2` | label only (5 lines: `wp` and the default-colour symbol have other names than `lbl_805adff0`/`lbl_805adff4`; classifier says LOGIC because of the symbol operands) | Session A 2026-12-25. Sets the paper ambient colour to the default `{0x70, 0x70, 0x70, 0xFF}` (bytes read from the original data at 0x805adff4; the older `wip/mapSetPaperAmbColor` has 0xFFFFFFFF, which is WRONG: use this branch). |
| `marioPaperOn` | mario | 228 | `wip/marioPaperOn-2` | ORDER_ONLY (fdiff: 6 lines, one `mr r4, r28` before instead of after `mr r5, r30`; rest labels) | Session A 2026-12-25. Old wip (99.64%) re-applied on master unchanged; switches Mario to the paper-mode pose: releases pose 5, creates the paper pose by name, flag 1 unless the name is p_roll/p_plane/p_hune, sets the animation group. 2 builds (a ternary form was worse). |
| `func_8012244c` | mario | 1,060 | `wip/func_8012244c-2` | label/pool only per fdiff (17 label lines, 0 instruction differences) but NOT exact on the merge dry-run | Session A 2026-12-25. Old wip (99.94%) re-applied on master. Merge dry-run: the function does not count as exact and `marioReInit` is lost (the new strings and constants shift mario.c's pool and rodata offsets), so it stays off master. Usable for the port (same instructions). |
| `npcUpdateSetupFile` | npcdrv | 176 | `wip/npcUpdateSetupFile-2` | LOGIC by classifier (branch layout only: orig tests version==6 with bne + b and builds the table pointer after the test; ours hoists it), hand-reviewed same behaviour | Session A 2026-12-25. Upgrades an enemy setup file step by step: while version < 6 call the version-N-to-N+1 converter from a 6-entry table. `npcUpdateSetupFile0To1` and `1To2` are still stubs on master (wips at 70% and 49%), so they must be taken from their own wips. 4 builds. |
| `func_80119040` | mot_walk | 1,348 | `wip/mot_walk-2` | LOGIC by classifier (branch layout, one hoisted double constant, f0/f1 operand swap on the 0x4c compare); strings now match the original pool | Session A 2026-12-25. Walk motion update (stage 5, player control). Old wip had R_1/W_1 swapped against the original pool (W_1 is the walk fallback pose, 0x33; R_1 is 0x37): fixed. Needs mot_walk_c_string_order helper. 6 builds. Hand-reviewed same behaviour. |
| `func_80119584` | mot_walk | 1,340 | `wip/mot_walk-2` | operand order of the 0x4c / 0x168 float compares plus branch layout; strings and pool match | Session A 2026-12-25. Walk motion, second half (stage 5). Same branch as func_80119040, both in mot_walk.c. 2 builds beyond the re-apply. |
| `marioTakeDamage` | mario | 1,448 | `wip/marioTakeDamage-2` | 99.94% official; fdiff: 32 lines, all labels (marioWork, string and sdata2 pool), 0 instruction differences | Session A 2026-12-25. Old wip re-applied on master with the header change; merge dry-run refused only because the official % is 99.94 (pool label). Usable for the port. |
| `func_8013b668` | mario_hit | 2,228 | `wip/func_8013b668-2` | 99.46% old wip re-applied; differences: pool labels/offsets and one loop addressing difference (orig keeps a byte offset i*8 into the 'best' index array, ours a pointer; one extra li/add) | Session A 2026-12-28. Hand-reviewed same behaviour. 1 build beyond the re-apply (an idx += 2 form was worse). |
| `func_80134dd8` | mario_hit | 2,352 | `wip/func_80134dd8-2` | 99.56% old wip re-applied; differences: assert-string pool offset (0xaf vs 0x81), one dot-product float register order, one branch-target label | Session A 2026-12-28. Hand-reviewed same behaviour (opcode counts equal). 0 extra builds. |
| `func_80137974` | mario_hit | 1,944 | `wip/func_80137974-2` | 99.23% old wip re-applied; differences: float register numbering (f21/f2), assert-string pool offsets, loop pointer registers and one extra addi hoist | Session A 2026-12-28. Hand-reviewed same behaviour. 0 extra builds. |
| `func_80152fec` | mario_sbr | 150 | `wip/func_80152fec-2` | REG_ONLY (99.09%) | Register numbering only. |
| `_animPoseDrawMtx` | animdrv | 1,888 | `wip/_animPoseDrawMtx-2` | IDENTICAL by classifier (99.98%) | Old wip re-applied on current master (the wip's copy of `animPoseDrawMtx` stub dropped; shared inlines and `AnimDrawWork`/`AnimDrawPose` merged). The 0.02% is local pool label names; `check_values.py` does not cover non-exact functions, so the float constants (`@5330`..) were not checked by tool. |
| `itemEntry` | itemdrv | ~1,100 | `wip/itemEntry-3` | REG_ONLY by classifier (99.94%) | Re-applied on current master by taking only the function from the old wip. Header: `ItemEntry` 0x60..0x88 split into `spawnTime`, `spawnTime2`, `unknown_0x70/74/78`, `coinId`, `unknown_0x84` (master names kept for the rest); `ItemData.iconId` is now `u16` (original compares unsigned). Needs `#include <msl/stdio.h>`, `static u16 itemEntryCounter;`. Full build keeps main.dol and relF.rel OK. `check_values.py` does not cover non-exact functions. |
| `itemNameToPtr` | itemdrv | 132 | `wip/itemNameToPtr-2` | REG_ONLY by classifier (99.09%) | Old wip re-applied; only saved-register numbering of `w`/`entry`/`num` differs (tried 4 declaration orders, 99.09% best). |
| `func_801215f0` | guide | 140 | `wip/func_801215f0-2` | float register numbering only (99.43%; hand-reviewed, same operations and constants) | Mario-scale helper (1.0 + table[character], x0.4 if flags, x scale.y); only f0/f1 swapped for the 1.0 constant and the table value; 5 forms tried. |
| `func_80068254` | framedrv | 132 | `wip/func_80068254-2` | register numbering only (99.09%; fdiff: register/label-only) | Frame lookup by name (flags&1 + strcmp, entry stride 0x104); only the saved registers of wp/num are swapped (r31/r30); 4 forms tried. |
| `func_8012167c` | guide | 644 | `wip/func_8012167c-2` | REG_ONLY by classifier (99.72%) | Guide follow-position (sincosf of func_80150378, gravity dot/apply, a/b scaled by Mario scale); only float register numbering of the 1.0+table[character] sums differs (same issue as func_801215f0). Local Vec3 order out,grav fixed the stack slots. |
| `func_80055ce0` | camdrv | 1,5xx | `wip/func_80055ce0-2` | COSMETIC_MIX (99.52%), hand-reviewed | 2D camera follow (Mario-follow height, ground hit search, map clamps). Only f0/f1 numbering in three compares plus one swapped pair of independent instructions (li r27 / stw r5); same operations and values. Needs the temporary camdrv_c_rodata_order helper (two doubles) and mario.h unknown_0xd8 at 0xd8, hitCheckFilter callback cast to HitFilterCallback. |
| `func_8017e880` | seq_load_sub | 9296 | `wip/func_8017e880` (28f3c43, 99.65%) | LOGIC by classify_diff (false alarm), hand-reviewed same behaviour | File-select drawing. 283 values equal; rotated FP registers hold the same constants; the 4 swapped-operand lines are fmuls/fnmsubs (commutative) and two symmetric `fcmpu`+`bne` equality tests; swapped stack temps used consistently. Brings the TEMPORARY data placeholders of loadMain (data layout only). |
| `func_8017e320` | seq_load_sub | 728 | `wip/func_8017e320` (0498a08, 99.78%) | REG_ONLY | Pool labels and fmuls operand order only; 36 values equal. On current master it needs a prototype before the definition. |
| `mapSetMaterialTev` | mapdrv | 10212 | `wip/mapSetMaterialTev-2` (de31459, 98.33%) | LOGIC by classify_diff (false alarm), hand-reviewed same behaviour | Same 13-case switch; texMtxTable at another rodata offset with the same 10 entries; one `lbz` of a constant byte is a `li`; counter increments scheduled later; the four shadowdrv colour getters pass RGBA in r3 identically (port: give them a real GXColor prototype). Header hunks (mapdrv.h, shadowdrv.h) conflict with master and with `_mapDispMapObj-2`: merge by hand (`wp->unknown_0x6a4` becomes `(TevCbHolder *) wp->curObj`). |
| `mapLoad` | mapdrv | 8840 | `wip/mapLoad-3` (9a452e8, 99.67%) | LOGIC by classify_diff (false alarm), hand-reviewed same behaviour | Only differences are names for the same addresses (`wp` = lbl_805adff0, lbl_805adff4+N) and register numbering. `bool` return is right (seq_gameover x3 and seq_mapchange test r3). |
| `mapSetMaterial` | mapdrv | 1800 | `wip/mapSetMaterial-2` (f1e95c0, 99.99%) | LOGIC by classify_diff (false alarm), hand-reviewed same behaviour | Rodata offsets only (three tables sit after data of undecompiled functions); 80 values equal. |
| `_mapDispMapObj` | mapdrv | 1588 | `wip/_mapDispMapObj-2` (7740e3c, 99.88%) | POOL_ONLY | mapTestXLU arguments, cull table {1,2,3,0}, assert text bytes and line 2650 equal; r27/r31 swap consistent. |
| `marioReInit` | mario | 2140 | `wip/marioReInit-3` (0aed2cf, 95.43%) | LOGIC by classify_diff (false alarm), **hand-reviewed after the fix by B 2026-12-22: usable** (48 block pairs, 255 values equal, float constants equal; no header change, no exact function drops) | Fixed the effect-loop scale pair (0.8f / 2.0f instead of 0.6f / 1.0f). The reviewer's compile with that fix showed all values equal and only noise in tv.py; check_values.py shows no finding for it. save18/id7 kept in stack slots instead of registers: same values to the same fields. Use `-3`, not `-2`. |
| `msgAnalize` | msgdrv | 6800 | `wip/msgAnalize` (4cece8a, 97.52%) | LOGIC by classify_diff (false alarm), hand-reviewed same behaviour (B, 2026-12-23) | 211 value events equal (only the name `msgw` = lbl_805adf18, so every msgPool offset reaches the same string); 245 block pairs; R-tag block checked by hand (skip 1 for 'R' else 2, same count, same cell fields and counter; skip kept in a register instead of 0x240 is harmless). **Needs one fix before merging:** its local `s32 spsndGetSFXEntry(const char *)` clashes with master's `void *` version (spmario_snd.h): drop it and cast `(s32)` at the two uses. |
| `msgDisp` | msgdrv | 3276 | `wip/msgDisp` (18ff15a, 95.36%) | LOGIC (false alarm), hand-reviewed same behaviour | 16-entry jump table matches; line offset `(i<<2)+0x10000-0xfbc` = `(i+0x3c11)<<2` = i*4+0xF044; icon y-check is integer adds (grouping irrelevant). Header: `s32 msgDisp(SmartAllocation*, u8, f32, f32)`, `msgDispKeyWait(WindowEntry *)` (original callers keep r3). |
| `msgWindow_disp` | msgdrv | ~1900 | `wip/msgWindow_disp-2` (2cf10e9, 98.25%) | LOGIC (false alarm), hand-reviewed same behaviour | Both jump tables (16 and 13) match; only table labels differ; fog slot 0x18 vs 0x10 used consistently; no fmadds operand differs. |
| `selectWindow_Disp` | msgdrv | see symbols | `wip/selectWindow_Disp-2` (18fc9e6, 98.53%) | LOGIC (false alarm), hand-reviewed same behaviour | 23 value events, 0 diffs; the only opcode diff is two `frsp f2,f2` in the original after an already-single fmadds; `windowDispGX_ItemBox` gets the same values (7th argument in f5 is never read by it: the port can call the 6-argument prototype). |
| `renderProc` | animdrv | 3420 | `wip/renderProc-2` (3ec99d9, 90.27%) | LOGIC (false alarm), hand-reviewed same behaviour | 80 value events, 0 diffs; unrolled texture-coordinate loop reads texMap[count-k-1..-8] (lbzx vs lbz -1: same addresses) and writes 8 `sth` to the FIFO in the same order; polyCount in r25 instead of the 0xb0 slot. **Prototype:** `renderProc` never reads r4, but both original callers (dispProc, animPoseDrawShape) set r4 and their wips declare 2 parameters: use one shared 2-parameter prototype (second unused) instead of the branch's `renderProc(s32 shapeIdx)`. |
| Exact on master (B, 2026-12-22/23) | animdrv, msgdrv, seq_load_sub, mapdrv | | `animPoseRefresh` (afad34d), `msgWindow_Main` (e6ba1a0), `selectWindow_Main` (06d8c34), `loadMain` (028ad96), `mapSearchDmdJointSub2` (c45f44b) | exact | No branch needed. `animPoseRefresh` named the AnimPose buffer fields 0x50-0x74 `unknown_0x50`..`unknown_0x74` in animdrv.h: may clash with names on `wip/animPoseEntry` when that branch is merged. |
| **COMBINED BRANCH FOR SESSION D** | msgdrv, animdrv | | **`wip/port-msg-anim`** (2976248, from master 06d8c34) | all five hand-reviewed usable | **Use this branch for the message system and `renderProc`.** Holds `msgAnalize` 97.52 (with the `spsndGetSFXEntry` fix), `msgDisp` 95.36, `msgWindow_disp` 98.25, `selectWindow_Disp` 98.53, `renderProc` 90.27 with merged `msgdrv.h` and one shared `void renderProc(s32 shapeIdx, s32 unused)` (the definition leaves the second parameter unnamed). Full build: both checksums OK, 0 exact functions dropped of 3112, `check_matches` same as baseline, `check_values` 0 findings in msgdrv.c and animdrv.c. `renderProc` has `#pragma dont_inline on/reset` around it, otherwise `dispProc` swallows a copy of it and scores 0%. **Not in it:** `msgDispKeyWait` (`wip/msgDispKeyWait-pool-2`, 92.44%, COSMETIC_MIX by hand review: below the 95% bar for this branch; session C claimed it), `animPoseEntry` (names differ: its branch still has the old byte array at 0x50-0x88 and uses local names `buf50`..`buf74` where master has `unknown_0x50`..`unknown_0x74`, plus many fields master does not name; merging means renaming to master's names), `dispProc` and `animPoseDrawShape`. Tested on top of it (scratch only): `dispProc` (`wip/dispProc-2`) 98.12% needs `materialProc` with two parameters, its four local types and its `dont_inline` around `materialProc`; `animPoseDrawShape` (`wip/animPoseDrawShape`) 98.80% needs `(s32)` at its `renderProc` call and its own header changes (AnimWork fields at 0x18 `curPose`, `curAnimData`, `curPoseData`, and the prototype). Both build with no exact function dropped. |
| `hudDisp` | hud | 3612 | `wip/hudDisp` (ea7c484, 99.38%) | LOGIC by classify_diff (false alarm), hand-reviewed same behaviour (B, 2026-12-24) | 315 value events equal (only `wp` = lbl_805ae100 naming); 56 block pairs, 0 flags. `iconNumberDispGx(..., GXColor color, ...)` by value is right (compiler passes a pointer to a copy in r7, as the original caller does). TEMPORARY helpers `hud_c_string_order`, `hud_c_rodata_order1/2` in the branch: remove before hud.c is flipped to Matching. |
| `func_8019b0dc` | hud | 3496 | `wip/func_8019b0dc` (c8a1919, 98.87%) | LOGIC (false alarm), hand-reviewed same behaviour | Same values; `sousa_02` (first guide block) and `sousa_01` (second) have the same bytes in the same calls; 205.0f loaded one step earlier. Needs `HudFlipBox`/`HudWorkBoxes` and `HBOX`/`HS32` copied by hand (splice does not copy typedefs/macros). The two hud branches overlap in includes and the `iconGetWidthHight` declaration: combine by hand. |
| `func_8006a3ac` | framedrv | 2544 | `wip/func_8006a3ac` (d237b80, 99.98%) | LOGIC (false alarm), hand-reviewed same behaviour | 0 value diffs; 70 block pairs, 0 flags. Branch is from the old base de43c8e and conflicts with master's framedrv.c/.h (func_80069b8c, evtLineWidth at 0x9C): splice it in, do not merge. |
| `func_80067c94` | framedrv | 1040 | `wip/func_80067c94-2` (d905802, 96.22%) | LOGIC (false alarm), hand-reviewed same behaviour | Both args arrays [10] checked by hand: same values in the same slots; the 4 flags are temporaries r5-r10 at the two `evt_img_alloc_capture` calls (r3/r4 equal). Uses a local `FrameOv` view naming 0x70/0x74 destLength/destHeight: add it by hand and make it consistent with FrameEntry during cleanup. |
| `func_8006a1b0` | framedrv | 508 | `wip/func_8006a1b0-2` (08c2e5b, 99.96%) | LOGIC (false alarm), hand-reviewed same behaviour | 0 value diffs, 0 flags; the shadow-colour slot swap 0x10/0x14 is consistent. |
| `func_800680a4` | framedrv | 432 | `wip/func_800680a4-2` (01b9519, 99.12%) | LOGIC (false alarm), hand-reviewed same behaviour | 0 value diffs; case 10: the original stores `intplGetValue`'s f32 result directly, ours its `frsp` copy: same value. Needs framedrv.h fields x68/y6c (0x68/0x6C), animState/animTimer (0x88/0x8C) and a system.h include. |
| `func_80069a48` | framedrv | 324 | `wip/func_80069a48-2` (ce22d23, 79.67%) | LOGIC, hand-reviewed same behaviour (checked op by op) | Depth 1 same operations and grouping. Depth 2: the original multiplies by `1.0f/1.0f` before the fmadds and ours does not: an exact identity (also NaN, inf, -0). Same branches, calls, constants; the 6 unused stores to the `p[6]` array sit 4 bytes higher (consistent). The low % comes from float register allocation. |
| `hitCalcVtxPosition` | hitdrv | 1260 | `wip/hitCalcVtxPosition-3` (e7cd0b5, 96.67%); also in `wip/port-usable` at 94523f1 | COSMETIC_MIX (ORDER; REG) by classify_diff, hand-reviewed same behaviour (B, 2026-12-25) | Rebuilds the world-space collision triangles of a hit object from its triangle strips and returns how many it kept. Checked against the original: every second triangle swaps its last two vertices; the normal lists use s16 vertex indices (24-byte entries, first at +4) into float positions; the packed lists use u16 indices into packed s16 positions; triangles whose normal is (0,0,0) are skipped. Differences: saved-register numbering and one swapped pair of independent instructions; `check_values --wip` CLEAN. **Port, replace the asm:** drop the `mtspr GQR5` block and make `hitLoadS16(base, off)` return `(f32)(s16)raw * 2^-scale`, with `raw` the big-endian s16 at `base + off` and `scale = ((HitVcd *) work->entries[hit->mapEntryIdx].vcdTable)->scale` (u32 at 0x44; the hardware uses its low 6 bits, signed). The scale must be passed in, because the helper gets it through GQR5 today. The other raw reads are big-endian file data too: the list count (s32) and s16 indices of the normal lists, and in the packed lists the u16 count at +1 and u16 indices at +3, which can be unaligned. The caller `_hitEnt` stores the result in the s16 `totalTri` (cast `(s16)`); `hitReCalcMatrix2` ignores it. |
| `mapMain` | mapdrv | 1228 | **master** 655cab1 (no wip branch; replaces `wip/mapMain`); also in `wip/port-usable` at 694cbd0 | EXACT 100%, checksums OK, `check_values` 0 findings (B, 2026-12-25) | Advances every playing map animation and applies its tracks, then recomputes the map matrices if a mesh moved. The animation types of master's mapdrv.h were kept and extended. **Port:** no inline asm, no asserts. Time comes from `OSTicksToMilliseconds`, which divides by the bus clock read at address 0x800000F8: the port must supply that value. File structures (pointers are relocated 32-bit offsets, numbers big-endian): `MapFileAnimData` (0x20): name 0x00, duration f32 0x08, meshTracks 0x0C, materialTracks 0x10, lightTracks 0x18, lightColourTracks 0x1C; each list is s32 count at 0x0 and an array of pointers at 0x4; the first word of a mesh, material or light track is its name pointer. Work entry `MapAnimObj` (0x28): flags u16 0x00, startTime s64 0x08, timePlayed 0x10, playRate 0x14, fileData 0x18, meshObjs 0x1C, materialOuts 0x20 (three pointers per material track). `MATERIAL_OUT` steps a byte offset of 12, so pointers must stay 4 bytes. **Still stubs on master:** its callees `mapCalcAnimMatrix` (`wip/mapCalcAnimMatrix` 68fd8eb, 89.8%, not reviewed) and `func_80084098` (`wip/func_80084098` c7ddd81, 97.7%, not reviewed), and `mapEntryAnimation` (`wip/mapEntryAnimation` 574fd56, 97.7%, not reviewed), which creates the entries mapMain walks; with `animCount` 0 it does nothing. The last two branches name the same mapdrv.h fields differently, so splice them by hand. |
| `animPoseEntry` | animdrv | 2380 | **master** 2827d21 (replaces `wip/animPoseEntry` 378f6ae, 94.66%); also in `wip/port-usable` at 694cbd0 | EXACT 100%, checksums OK, `check_values` 0 findings (B, 2026-12-25) | Takes a free pose slot, loads the model through `animGroupEntry` and allocates the pose buffers. It had been reviewed as usable but was never in `wip/port-usable`. **Port:** no inline asm; one assert (line 0x276, no free slot); returns -2 if the file is missing. The four `#pragma` lines are for MWCC only and can be ignored. Reads five big-endian u32 counts of `AnimPoseData` (0x1B0): vertexPositionCount 0xF0, vertexNormalCount 0xF8, textureCoordinateTransformCount 0x12C, visibilityGroupCount 0x13C, groupTransformDataCount 0x140. Buffers come from a 0x238000-byte heap rounded to 32 bytes; when it is full `animPoseRefresh` rebuilds it. `AnimPose` is 0x188 bytes, pointers 4 bytes, `startTime` s64 at 0x18 (same bus-clock note as mapMain). Needs data the source only declares `extern`: `lbl_80326828` (string pool), `lbl_80407cc0` (4 x s32), `lbl_805adf5c` (s32). Callee `textureGroupEntry` (through `animGroupEntry`) is still a stub on master (`wip/textureGroupEntry` e8919be, 99.62%). |
| `animPoseDrawShape` | animdrv | 852 | **master** b56f2db (replaces `wip/animPoseDrawShape` df65536, 98.80%); also in `wip/port-usable` at 694cbd0 | EXACT 100%, checksums OK, `check_values` 0 findings (B, 2026-12-25) | Draws one shape of a pose: saves the current draw state in `AnimWork`, clears the paper textures, runs `animPoseMain` if the pose was not evaluated yet, calls `renderProc(shapeIdx, ...)` and restores the state (twin of `func_8004d96c`). **Port:** no inline asm of its own; asserts at lines 0x333, 0x336 and 0xF75. Reads from `AnimPoseData`: vertexPositionCount 0xF0, vertexNormalCount 0xF8, anims 0x1AC (entries of 0x40: name 60 bytes at 0x00, data pointer at 0x3C). **Still a stub on master:** its callee `animPoseMain` (5,180 B). |
| framedrv.h / icondrv.h merge note | | | | | The three framedrv.h branches add non-overlapping fields that fit around master's `evtLineWidth` (0x9C): 0x68 x68, 0x6C y6c, 0x88 animState, 0x8C animTimer, 0x98 alpha98, 0xDC scale, 0xFC lines, 0x100 lineCount, the FrameLine struct (0x14); prototypes `(s32, FrameEntry *)` of func_8006a1b0/func_8006a3ac match their use as dispEntry callbacks. One full build per group (hud, framedrv) with these applied: both checksums OK, no exact function dropped (10216 functions, 3114 exact), `check_values` 0 findings. TEMPORARY `framedrv_c_string_order` is on master and in the branches: remove before framedrv is flipped to Matching. |

### 12.5 Value check for `wip/` near-misses (2026-12-23, session A)

`python -I notes/tools/check_values.py --wip-table` checks every function in table 15.8 and section 14 that lives on a `wip/`
branch (newest `-N` revision first): it detaches `spm-decomp-nw4r` at `origin/master`, takes the branch's unit source and headers,
compiles, runs `hybrid_check.py` (constants, calls, data symbols) and restores the tree. `--wip <branch> --unit <u> --funcs a,b`
checks one branch. Results: `notes/phase3-queue/value-check-wip.txt` (one line each) and `value-check-wip-detail.txt` (every finding).
`hybrid_check.py` now matches a near-miss's relocations as a bag (order ignored; each C reference needs an equal original one and the
other way round; `--positional` restores strict pairing). This removed the false alarms from reordered code and permuted pools
(`func_8017e880`, `mapSetMaterialTev`, `func_80ca8fc4`, `func_80ca8bd8`, `msgDisp`, `func_80182cc8` are now clean or NOTE).
Not covered: a wrong immediate (such as a string offset in an `addi`) is not a relocation; the classifier covers it.

Run of 88 functions: 25 CLEAN, 38 NOTE (only own copies of `camPtrTbl`, `msgw`, `wp`, `work`...), 3 WRONG, 0 not compiling.
`dispProc` is CLEAN for values.

**Reads a wrong value (do not use as is):**
- `msgDispKeyWait` (`wip/msgDispKeyWait-pool-2`): C has 20.0, 30.0, 10.0, 1.0 where the original reads 52.0 (`lbl_805af71c`),
  31.0 (`lbl_805af720`), 40.0 (`lbl_805af6e4`), 180.0 (`lbl_805af724`), and the `keyWaitColA/B` bytes differ. The key-wait
  arrow is drawn at the wrong place or size. The earlier hand review ("label names only") missed this.
- `func_80055ce0` (camdrv): the original reads 0.4363323 (25 degrees, `lbl_80326f90`); C has no such constant (it has the int-to-float
  constant 4503599627370496.0 instead). A camera angle is wrong or missing.
- `func_8019b0dc` (hud): the original reads `lbl_80337528` (a data table); C calls `msgSearch` instead. Different code path.

`func_80182cc8-2` is CLEAN for data but saves 9 registers where the original saves 8 (`_savegpr_25` vs `_savegpr_24`): a code shape
difference, not a value.

### 12.6 Classifier and tool fixes (2026-12-23, session A)
- Commuted float multiplies (`fmuls`, `fmadds`/`fmsubs` multiplied operands) were already accepted by `192e603` (`flow_sig`
  COMMUTATIVE/FMA_FAMILY); swapping the added operand stays LOGIC. Selftest all ok; validation set and mutants rerun: unchanged
  (mutants 20, LOGIC 14, none missed).
- `msgDispKeyWait` "missing in ours": the classifier read `%TEMP%\decomp-matcher\<unit>.ours.s`, which every session overwrites with its
  own last fdiff run. `fdiff.py` now also writes `%TEMP%\decomp-matcher\<checkout folder>\<unit>.ours.s` (private copy), and the
  error message names the file, how many functions it holds and the likely cause. With the right file the function classifies as
  LOGIC (correct: the constants really differ, see 12.5).
