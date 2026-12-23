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
