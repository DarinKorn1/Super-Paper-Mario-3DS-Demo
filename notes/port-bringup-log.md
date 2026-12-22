# Port bring-up log (Azahar, harness folders only)

Each run: `python -I platform/3ds/tools/run_azahar.py` in `spm-decomp-port` (builds, runs `build/3ds/spm3ds.3dsx` through `azahar_test.py`, shows `sdmc:/spm/log.txt`).

## 2026-12-21
| Run | How far | What stopped it | Change made |
|---|---|---|---|
| 1 | Host started, disc folder scanned (4 entries), game main entered | `MEMAllocFromExpHeapEx` was a logging stub: `OSPanic` "memory alloc error" in `memory.c` | Copied the MEM expanded-heap sources and OSMessage/OSMutex from GalaxyCTR's snapshot (Petari, CC0) into `platform/3ds/sdk/` |
| 2 | Same | Still panic (id 0, 79872 B): the heaps were never set up | `spmarioInit` (hand-written, `__3DS__`) now calls `memInit` first |
| 3 | `memInit` ran, arenas 17 MB MEM1 / 44 MB MEM2 | Panic id 7, size 198 MB: `OSGetMEM1ArenaLo/Hi` missing, not the same functions as GalaxyCTR's `OSGetArenaLo` | `rvl/os_mem1.cpp` (aliases), `rvl/msl_abs.cpp` (`__abs`) |
| 4 | Heaps ok; `smartInit` ran | `MEMGetSizeForMBlockExpHeap` stub, then writes to address ~0x2F4 in `OSLockMutex` | `rvl/mem_extra.cpp`; `main()` now calls `rvlInit()` so the main thread is an `OSThread` |
| 5 | Game loop runs and does not crash; `fileInit` asks for `./font/papermarioset_JPN.bfn` | **The file is not in the extracted disc files**: `orig/EU0/files` holds only `rel/relF/nlzss` (3 MB), the game's data (font, msg, maps, textures, sound) is not extracted. `DVDMgrReadAsync` then dereferences a NULL entry | Switched on the `dvd:` lookup log (`kLogLookups`) so every requested path shows in the log |

**Blocker:** the title needs the game's data files from the user's own disc copy (extracted, EU0, into `orig/EU0/files`, then `python -I platform/3ds/tools/copy_game_files.py`). Not extracted by Claude (disc image, never touched).

Stubs still hit before the first draw (next ones to replace): `OSGetFontEncode/OSLoadFont/OSGetFontTexel` (ROM font, needs the font file), `lightInit`, `msgInit` (undecompiled game code), `CXGetUncompressedSize/CXUncompressLZ` (LZ decompression, GalaxyCTR may have `cx`), `func_8005bd04`.

## 2026-12-21, later: game data extracted
Disc extracted with Dolphin's DolphinTool (read-only) to `C:\Users\ender\SPM_extract`, its `DATA/files` copied into `orig/EU0/files` (git-ignored, 405 MB, 2,744 entries on the SD folder).

| Run | How far | What stopped it | Change made |
|---|---|---|---|
| 6 | Font file found; `bgInit` writes through a NULL work pointer | `lbl_805adf60` and 7 more undecompiled work-area pointers are NULL | `game/stubs_3ds.cpp` defines them, each pointing at a zeroed 64 KB block |
| 7 | `frameInit` writes through NULL | `static FrameWork * framedrv_wp;` is never set in the decomp (also `effsub_wp`, `evt_door_wp`, `npcdrv_wp`) | `#ifdef __3DS__` own storage in those 4 files (PENDING #10) |
| 8 | **First graphics calls reached**: `TPLBind`, `GXGetTexBufferSize` hit (stubs). Stopped here as agreed | Still invalid writes in `imgInit` (same kind: NULL work pointer); `lightInit`, `msgInit`, LZ and OS font stubs still empty | none yet |

## 2026-12-21, evening: LZ, temporary msgInit/lightInit, work areas
| Run | How far | What stopped it | Change made |
|---|---|---|---|
| 9 | `msgInit` ran (reads `msg/jp/global.txt`) | `CXUncompressLZ` (stub) | Own `CXUncompressLZ`/`CXGetUncompressedSize` (LZ10, written from the format, `rvl/mem_extra.cpp`); temporary `msgInit`/`lightInit` from the `wip/` near-misses under `__3DS__` (#11; both labelled LOGIC in boot-path.md section 14, `msgInit` belongs to session C, not claimed at the time) |
| 10 | LZ called with `ag2tg` | `ag2tg` is an asset kept inside main.dol; the stub made the size garbage (15 MB alloc) | `build_3ds.py` wraps the disc's `a/ag2tg.bin` as literal-only LZ10 into `build/3ds/gen` (never committed) |
| 11 | `homebuttonInit` hit TPLBind/GX | Not a real GX milestone: removed from the 3DS `spmarioInit` | #12 |
| 12 | NULL work pointers in 8 more drivers | `static XWork * wp;` never set in the decomp | own storage under `__3DS__`, #10 extended |
| 13 | **All init functions finish and the main loop starts** (`wpadMain` stub hit). Real GX/TPL calls reached from `nandInit`/treasure map: `TPLBind`, `GXGetTexBufferSize`. Stopped as agreed | `nandInit` reads the save-image TPL that the stub `TPLBind` never relocated (about 10,000 invalid reads); `func_8005bd04`, `marioInit`, `shadowCharShadowInit`, `wpadMain`, `camMain`, `fadeMain`, `msgdrvMain` and the OS font functions are still stubs | none yet |

ROM font (item 4): not done yet. The OS font stubs (`OSGetFontEncode`, `OSLoadFont`, `OSGetFontTexel`) are still empty; `font/papermarioset_*.bfn` is on the SD folder. Next after the GX layer starts.

## 2026-12-21, night: GX/TPL layer, first picture
| Run | How far | What stopped it | Change made |
|---|---|---|---|
| 14 | GX layer (`platform/3ds/gx/gx3ds.cpp`, `host/gfx.c`, shader `gx.v.pica`) builds and links; `TPLBind` real, invalid-read flood gone | `seqdef.c` missing from the build (seq_data null → jump to 0) | added to UNITS |
| 15 | Game thread died with a null function | `__cntlzw` was a stub returning 0, so the scheduler picked the wrong thread | own `__cntlzw` (`rvl/msl_abs.cpp`) |
| 16 | Camera table null in `camMain` | `camInit` was not decompiled | near-miss `camInit` from `wip/camInit` under `__3DS__` (#15), storage for `lbl_805adf78` |
| 17 | dispEntry draws nothing: `pDispWork` was zeroed during `pausewinInit` | `func_80243958` (search.c) memsets a null work pointer; `charPixlItemWinInit` memset 0xa8 over a smaller ARM struct | storage for `lbl_805ae1c0`, padded storage in charpixlitemwin |
| 18 | **A real game picture draws** (the Wii Remote wrist-strap screen, TPL decoded from the disc's files, one textured quad) | upside down | projection `x' = -y` |
| 19 | Picture upright (Azahar). `.3dsx` built | stopped here as agreed | |

Also: the `.rodata` blobs and the pointer table `lbl_804285d0` now come from the user's own `main.dol` at build time (`tools/dol_assets.py`).

## 2026-12-21, night: Original 3DS XL test build
- The build needs nothing New-3DS-only at startup: no speed-up call, no second or third core thread, no extended memory request (a .3dsx has no exheader). The host's low-memory path (linear heap 22 MB when the application has 96 MB or less) was never linked in; `--wrap=__system_allocateHeaps` now is. New: a 12 MB linear heap tier when the application region is 72 MB or less (the usual 64 MB of an Original 3DS under the Homebrew Launcher): 17 MB MEM1 + at least 25 MB MEM2 + 2.5 MB host share + 12 MB linear = 56.5 MB.
- Azahar set to "Original 3DS" (config restored to New afterwards): application memory 98,304 KB (Azahar gives 96 MB in this mode, so the 64 MB tier is untested), heap 73,636 KB, linear 22,528 KB, game arenas MEM1 17,408 KB + MEM2 44,928 KB; the logo picture draws as before.
- New log line `System: Original|New 3DS, application memory ..., heap ..., linear heap ...` at the top of `sdmc:/spm/log.txt`.

## 2026-12-21, night: title background (runs 20-27)
- Run 20: `SEQ_TITLE`, loader crashed (read-after-swap bug in `lyt_3ds.cpp`), fixed. Run 21-22: camera tables were zero (`lbl_80407d88`, ...): now copied from `main.dol` data. Run 23: `gp->fps` was 0 so the animation frame never advanced: set to 60. Run 24-26: draws submitted but invisible: depth compare was mirrored (GX 0..1 vs PICA 1..0): fixed in `gfx.c` (`mapDepthTest`). Run 27: the NW4R interpolate stage needs two constant colours in one stage (PICA has one): `gfx.c` now splits such a stage into two combiners; alpha channel compared by `k[3]`.
- Result (Azahar, New 3DS mode): the title background draws (sky, clouds, hills). Open: a rainbow bar (a material/colour not handled yet), animations do not run (static), no text (ROM font next).

## 2026-12-21, night: after the first Original 3DS XL test
- The "empty stub" host functions in the user's log came from a `thread.c` that did not compile in that build (my sed error: `phase` undeclared); fixed and pushed with `hostGameFps`. Azahar 30 s run: frames count up (1200 by 30 s), no `STUB HIT: host*`.
- Language: gp->language was never set (0 = Japanese files). Now mapped from the 3DS system language as the original does.
- Title layout: no pane has rotation or negative scale; all picture texcoords are 0..1; the odd bits (rainbow bar, elements outside the view) are the pre-animation state: the layout animations (title_Start) are not applied yet. That is the next real step.
- The wrist-strap screen is skipped on purpose (PENDING 14: the sequence starts at SEQ_TITLE).

## 2026-12-22: ROM font, MEMFindContainHeap, timing, build stub rules
- Build: platform compile errors stop the build; stubs only from `platform/3ds/stub_list.txt`; summary at the end of every build (now 39 stubs: 26 game, 1 data, 8 SDK gaps, 4 host gaps).
- `MEMFindContainHeap` implemented (the hardware log ended at it, in `operator delete`). Azahar 75 s run: frames keep counting through the intro switch (3900 frames at 65 s, 59.8 fps, draws stop at 48,681 = blank screen). A frame without draws is now presented as a cleared frame, so the count no longer depends on drawing.
- Frame line now: elapsed time, fps over the last 5 s, logic time to the first draw, screen sync, draw time, retrace wait. Azahar (PC): about 0.1 ms logic + 2.7 ms draw per frame on the title.
- ROM font: glyphs from `papermarioset_EU.bfn` (checked: 'A' renders, width 17). The game's own JUT font (`fontmgrInit`, `JUTFontSetup`) now runs too: `func_801a2ec4`, `JUTFont_CodeToGlyph`, byte-swapped font file. No text is on the title screen itself: its text is only the HOME-menu/error text (ROM font) and message windows, so "text appears" is not reached yet.
- Layout animations (2026-12-22): the real `Layout::Build`/animation code (session A's near-misses, copies in `platform/3ds/nw4r/wip/`) now runs; a swap pre-pass (`lyt_swap3ds.cpp`) converts .brlyt/.brlan and the U8 node table to little-endian. Azahar: title animates into place, text readable, orientation correct (DrawQuad now builds from the bottom-left corner; gfx.c x' = +y). Open: a rainbow rectangle below Mario (a pane with an unloaded texture), `seq_mapChange*` left stubbed on purpose.
- Where the draw time goes (hardware: 6.86 ms for 27 draws, about 0.25 ms per draw on the Original 3DS; not optimised on purpose): each draw (1) transforms and copies its 4 vertices on the CPU in `flushDraw`, (2) re-sets the whole PICA state in `setState` (TEV combiners rebuilt, texture bind, depth/blend/cull), (3) issues its own `C3D_DrawArrays`/draw call with a texture-cache check. All of this is per-draw CPU on the ARM11 at 268 MHz (the Original 3DS XL has no extra clock), so cost scales with draw count, not pixels. Likely cheap wins later: skip `setState` when the state is unchanged, batch consecutive same-texture quads, cache TEV setups. The 8.6 ms screen sync is the wait for the previous frame's GPU work plus vblank.
- Master regression found: session A's commit `fbf7294` removed the exact `fadeMain` body (335 lines of fadedrv.c) and parts of mario.c/msgdrv.c; `5d0afaf` removed `func_8005885c` from camdrv.c. They are stubs again in the port. `fsort` was never decompiled on master. Exact and now linked: `func_8005bd04`, `func_8019beb4`.
- Swapped in `marioInit` (wip/marioInit-3) and `shadowCharShadowInit` (wip/shadowCharShadowInit-master). Finding: zero-filled `lbl_` stub data breaks any code that follows an `.sdata` pointer to a `.bss` struct (shadow works, treasure-map work): allocate them on the 3DS. `func_8019beb4` is returned early until the tag parser (`getTag`, `parseGet1Next`) is decompiled. The last Azahar run was not possible: the harness was busy with another session's run (`instr2-game`).
- `pouchInit` null reads were not pointers: the tick macros read the Wii bus clock word at 0x800000F8. Now a constant on the 3DS (`OS_BUS_CLOCK_WORD`); Azahar shows 0 unmapped accesses. Shadow work pointers verified zero in main.dol. `emu_lock.py` now has one lock per emulator (`emulator-azahar.lock`, `emulator-dolphin.lock`); an Azahar run completed while another session's Dolphin was running. Waiting for session B's verdict on `getTag`, `parseGet1Next`, `animGroupBaseAsync`.
- Clock check (Azahar, 10 s): OSGetTime already returns Wii timer ticks (60.75 MHz) converted from the 3DS system tick (268.1 MHz): 607,802,084 ticks for 10.005 s, 0 ppm off, RTC agrees (10,005 ms). Log line `clock:` every 10 s. The 243 MHz constant is correct. (Hardware to confirm.)
- Merged master (session A's restored functions); stubs now 44 (18 game functions); 0 unmapped accesses; title unchanged.
- **3D side of the GX layer (2026-12-22, `platform/3ds/gx/gx3ds.cpp`, `host/gfx.c`, test `game/gxtest3d.cpp`).** New: (1) indexed vertex data (`GXSetArray`, GX_INDEX8/16 for position, normal, colours, texcoords; the arrays are read natively, so the loader converts the big-endian map data); (2) normals, `GXLoadNrmMtxImm` (falls back to the position matrix), lights (`GXInitLight*`, `GXLoadLightObjImm`) and channel control with the SDK's per-vertex equations (ambient, material source, clamped/signed diffuse, spot, distance attenuation) computed on the CPU in view space; colour channels 4/5 (COLOR0A0/COLOR1A1) are now honoured (the title's rainbow bar was a symptom of ignoring them and is gone); (3) display lists as recordings of draws (the 32 bytes the game keeps hold a tag and a slot, so copies work); (4) viewport (folded into the clip matrix) and scissor (hardware scissor, mapping checked on screen) for the 608x480 game picture; (5) cull front/back/all with the rotation of the screen (a pure rotation now, so GX front = PICA front), depth as before; (6) vertex buffers on the heap (65,536 vertices per GXBegin, 1 MB FIFO) and `GXGetScissor/GetViewportv`.
- Test: `sdmc:/spm/gxtest3d` (empty marker file) makes `host/main.c` run `gxTest3d()` instead of the game: Flipside (`room_main.spm` from `spm3ds-demo`, copied to `sdmc:/spm/test/`, never committed) through indexed display lists with per-batch culling and blending, plus a lit cube in a viewport + scissor box. Azahar screenshot: room correct (no inside-out faces), the scissor box lands where computed, lighting plausible. Cost: 12 fps in Azahar (logic/decode 14 ms + draw 63 ms for 38,826 indices in 44 draws): the CPU decode of the whole room every frame. **Next for speed: cache decoded display lists (model-space vertices), then only transform/light per draw.**
- Session B's verdicts applied: `getTag`, `parseGet1Next` real. `animGroupBaseAsync` and `animPoseEntry` are in the source but OFF (`SPM3DS_REAL_ANIM`): see PENDING #30. `func_8019beb4` still returns early: it needs `itemDataTable` (big-endian structs with pointers) extracted from main.dol.

## 2026-12-22 — big-endian struct extractor, display-list cache

- `platform/3ds/tools/struct_data.py` (new, general): reads a struct layout from the decomp headers (`/* 0xNN */ type name;` lines + `SIZE_ASSERT`), converts each field to little-endian and turns pointers into assembler expressions through a `Resolver`. `DolResolver` (main.dol): a symbol of symbols.txt covering the address gives `sym+off`; for `char *` fields the C string is copied to a generated label. Unresolvable pointers become 0 and are reported. relF later needs only a resolver that reads the rel's relocation table and a `read()` over relF.rel (notes/relf-data-split.md). `dol_assets.py` `STRUCT_TABLES = [('itemDataTable','ItemData','ITEM_ID_MAX')]` (symbols.txt says size 0xD63; the real size is 538 x 0x2C, ending at itemEventDataTable). Output only in build/3ds/gen/dol.
- Check in the build (demo.cpp `itemTableCheck3ds`): 407 prefixed names (USE/COOK/CARD ranges) map back to their own id through the real `itemTypeNameToId`, 0 mismatches. `func_8019beb4` has no early return any more (it is not reached on the title, so its parse run is still untested).
- GX display-list cache (gx3ds.cpp): each recorded draw is decoded once into model-space vertices (`DecVert`: pos, normal, colour, texcoord, matrix index) plus its triangle indices; replay only transforms, lights, scales texcoords and submits. A cache entry is redone if the texgen source, the array base/stride or `GXInvalidateVtxCache` changed. Limit 24 MB. `gx profile` log line every 120 frames.
- gxtest3d in Azahar, same scene: before 12.0 fps (logic 14.2 ms + draw 62.9 ms per frame); after 59 fps (the display cap): decode 0.04 ms, transform+light 9.2 ms, submit 5.9 ms per frame, cache 1.6 MB. Hardware numbers still to come.
