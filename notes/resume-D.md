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
