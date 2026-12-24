# Session D (3DS port) progress notes (own file; shared claims stay in resume.md)

## 2026-12-22 evening
- Title: correct in Azahar (texture padding rows were at the end of the texture; fixed), three texture units per draw, hardware package from commit e16365f (waiting for the user's hardware log).
- File select: real `loadMain`, `func_8017e880`, `func_8017e320` swapped in, `SPM3DS_SKIP_FILESELECT` off. Placeholders filled from main.dol (`dol_assets.py ADDR_DATA`, output only in build/). The file-select screen draws in Azahar (gradient, 4 file panels, 3 buttons), 0 null-page accesses. (PENDING #37)
- Blockers found, in order of what stops the next step:
  1. Text: `FontDrawStart`, `FontDrawMessageMtx`, `FontGetMessageWidthLine` (stubs), `msgSearch` (TEMPORARY platform stand-in returns ""); message data needs `msgLoad`, `msgSearch`, `msgAnalize`, `msgWindow_*`, `selectWindow_*` (sessions B/C). Choosing a file and starting a game goes through message windows, so A on the file select does nothing visible yet.
  2. `gxsubDrawQuadGradient` (platform stand-in), `iconGX`, `pausewinNumberToString`, nameent `func_80182bdc/be8/cbc/cc8` (stubs).
  3. 12 event-script helpers `func_800d45dc`, `func_80241408` ... `func_80241804` (stubs).
- Not started: seq_gameInit (`wip/seq_gameInit-2`) and helpers, mapLoad, mapSetMaterial, _mapDispMapObj, mapSetMaterialTev, mapSearchDmdJointSub2, seq_mapChangeMain: they sit behind file select -> new game.
- 3DS side of the text path: glyph sheet textures from the font file + glyph quads via the GX layer (waits for session A's TextBox/font functions).

## 2026-12-22 night: file select with input, first map reached
- Swapped in (merged from wip/ into port/3ds, PENDING #38): FontDrawStart-3, _JUTFont_DrawPos-3, FontDrawMessageMtx-2, FontGetMessageWidthLine-2, gxsubDrawQuadGradient-2, msgSearch/msgSearchNoFallback/msgLoad -pool, seq_gameInit-2 + 3 helpers, 10 mapdrv functions, seq_mapChangeMain, marioReInit-3. New units in the build: seq_game, nameent, evt_nand. Both stand-ins (msgSearch, gradient) are gone. `platform/3ds/tools/stub_check.py` lists stubs that have a usable/exact version (run before each build).
- `run_azahar.py` now fails on ANY unmapped access (a by-value GXColor passed to a pointer parameter showed up as reads at 0xFFxxxxxx; fixed for gxsubDrawQuadGradient with the same pointer-prototype trick as #37) and takes `--keys "frame hex;..."`.
- `SPM3DS_SKIP_MSGWINDOWS` (TEMPORARY, #38): file select opening event (evt_msg_print) and name entry (nameent) skipped. With it, scripted A on the file select reaches `mapLoad("aa1_01")` (log: `./map/aa1_01.bin`).
- Fixed on the way: the map archive (U8, big-endian header) goes through `layoutSwapArchive3ds` (#39).
- BLOCKERS at the map, in order:
  1. `Locate` (DMD chunk locator, stub) and the whole `map.dat` is big-endian (offsets, floats, structs: MapFileInfo, light/fog/vcd tables, joints, meshes, materials ... ~40 struct types in spm-headers mapdrv.h): needs a DMD converter like struct_data.py/layoutSwap (offsets are file-relative; `Locate` is what `mapSearchChunk` uses). Without it the `ver1.02` assert fails (OSPanic, the run stops with "FATAL: The game stopped").
  2. texture.tpl in the map archive (TPLBind/UnpackTexPalette must handle big-endian: the title's TPL path already does), camera_road.bin (big-endian, camLoadRoadNoRead), bg/*.tpl.
  3. Stubs hit before the map: `guideReInit`, `_fairyReInit`, `func_80152fec`, `mapUnLoad`, `func_8004e608`, `hudReInit`, `itemEventDataExit`, `func_8004e4b0` (all listed in Claims).
  4. Text on the file select is garbled (tiny marks instead of glyphs): the font glyph sheet path (3DS side, mine): romfont/JUTFont glyph textures; also ~420 draws per frame (one draw per glyph) so the file select runs at 20 fps in Azahar.

## 2026-12-23: map loads, setup file, draws batched
- Done: `mapDatSwap3ds` (DMD converter) + `Locate` (wip/Locate merged), raw display-list interpreter in gx3ds.cpp, setup/*.dat (v6) swap in dvd.cpp, 24 more wip merges (PENDING #40, #41), draw batching in gfx.c (the GPU command buffer used to overflow at ~1500 draws: svcBreak), GPU-wait timing logged apart.
- Answer to the `submit` question: the 15.7 ms was NOT work. The first draw of a frame calls C3D_FrameBegin(SYNCDRAW), which waits for the previous frame's GPU work and the screen refresh; with ~2 draws the real submit time is 0.04 ms and the wait 15.9 ms. The gx profile line now logs "submit (without the wait)" and "wait for GPU/screen in C3D_FrameBegin" separately.
- Azahar (`--old3ds`) after scripted A on the file select: the game loads aa1_01 (map, hit tree, setup file), reaches seq_mapChange stage 16 and the game sequence, no crashes or unmapped accesses, 7.5 fps (one 13852-vertex map batch). The screen is BLACK.
- BLOCKERS now, in order:
  1. Black map: all map draws are one batch with TEV stage 0 = constant colour (inputs zero, zero, zero, const), z-test off, vertex colour ffffffff, the same texture pointer as the fade quad. mapSetMaterialTev's no-texture branch (layerCount 0, GXSetTevOp(0, PASSCLR)) looks right in source, so suspects: material fields (`type` at 0xA, extra at 0x110), lights (lightEntry is a stub: no lights), the GXSetTevKColorSel / GXSetNumIndStages / GXSetTevSwapModeTable stubs, a fade that never ends. Next: dump the GX state per draw for the first map frame.
  2. camera_road.bin is still big-endian (format is in cam_road.c, only partly decompiled): the camera uses what the unconverted data gives.
  3. animation_table/curve_table not converted: mapMain is an empty stand-in (wip/mapMain conflicts with mapEntryAnimation in mapdrv.h).
  4. Stubs still hit: guideReInit (no wip branch), itemEventDataExit, animGroupBaseAsync, hitCalcVtxPosition (wip exists, not merged; hit data format), itemEntry (not decompiled), lightEntry / func_8004e10c / func_8019c234 / func_802498f4 (wip branches conflict), GXSetNumIndStages, GXSetTevSwapModeTable.
  5. Glyph sheets for the text (3DS side): not started. The file select text is still garbled marks.

## 2026-12-23 later: black map explained
- Quick checks the user asked for: (a) lighting off: not needed, the dump showed channel 0 already has lighting OFF with material colour 0xcccccc (lightEntry is a stub, so no lights; the map draws unlit). (b) fade draw skipped (switch SPM3DS_SKIP_FADEDRAW): the map appears, textured. So the fade was what hid it (flat purple silhouette of the map on black).
- Two real causes found: 1) `GXSetScissor(0,0,0,0)` reached the host (source of the zero scissor still unknown; the GX layer now ignores an empty scissor, logged once): everything was clipped. 2) The start fade draws a texture copied from the screen (EFB copy), which the GX layer does not implement; it painted the map's coverage in one flat colour. (The 13852-vertex batch was the map itself drawn with the fade's TEV colour state at that moment; my "host gets only one TEV stage" suspicion was this, not a bug in the TEV code.) The host TEV conversion needs no fix for the map so far.
- Debug aids left in gx3ds.cpp (off): SPM3DS_DBG_DUMP (GX state of distinct draw signatures, counts), SPM3DS_DBG_NOLIGHT.
- Map now (Azahar, `--old3ds`): house and trees recognisable, textured; BLACK background (bg textures `<map>_NN.tpl` not drawn yet); the ground is smeared in horizontal stripes and orange (texture coordinates / texture matrix of the ground material, or the lighting colours); no lights (lightEntry stub); 5 fps (batch of 13852 vertices, CPU transform). Next: lightEntry, ground texture, bg textures, vertex-shader transform.

## 2026-12-24: lightEntry, bgMain, speed plan
- wip/lightEntry merged (header reconciled: 9-argument pointer form, same register order as master; mapdrv call adapted). wip/bgMain merged and its stand-in removed. The background draw callback `func_8004ec64` is NOT decompiled (new stub, in Claims): the map background stays black until it exists.
- Lights: chan0 still shows lighting off in the dump; whether mapSetLight finds lights for the first map is not yet checked (screenshot identical before/after lightEntry).
- Ground/walls look striped and orange; texture coordinates in the dump look sane (u -6.6..-6.0, v 0..1 on a 16x256 texture, wrap repeat), so it may be the real texture (wood) or the texture matrix; NPOT repeat textures are now stretched to a power of two (no visible change). Needs a reference picture to judge.
- Speed (Azahar, old-3DS mode) per frame: decode 36.5 ms, transform+light 10.9 ms, submit 43 ms, ~190 ms draw. Plan for the vertex-shader transform: (1) cache the decoded vertices of each static display list (map meshes, keyed by DL pointer + vertex format) in linear memory once; (2) upload model-view and projection as uniforms and let the PICA vertex shader transform; (3) lighting stays per draw (uniform light colours) or is baked for the unlit case; (4) keep the CPU path for display lists that change. Not started.
