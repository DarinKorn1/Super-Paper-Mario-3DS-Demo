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
