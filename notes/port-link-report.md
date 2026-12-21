# Port link report (copy of the branch port/3ds report, 2026-12-21)


Link of 71 game objects + 12 platform objects for ARM (devkitARM, libctru). Flags as in `compile-report.md`.
Result: **linked** (`build/3ds/spm3ds.elf`, never run). 180 symbols had no definition and got an empty stub (functions return nothing; `lbl_` data is a 4 KB zero block).
A stub is a placeholder, not a proof the game works: it returns zero, which is wrong for any function whose result matters.

Left out of the link on purpose: `spmario_snd` (silent stubs planned) and all of `rel/` (relF is not needed for the title).

Stubs: every generated stub calls `hostStubHit(name)` once (logged through `svcOutputDebugString`), then returns 0 / 0.0 / NULL. Missing data (`lbl_`, vtables) is a 4 KB zero block, which may be too small.

## Decomp definitions replaced by the platform version (2)

Defined in a decomp file and in platform/3ds; the decomp one was made weak at link time (objcopy), nothing edited: `OSPanic`, `__assert`

## Missing symbols by area

| Area | Count | Examples |
|---|---|---|
| host world | 43 | `hostAllocAligned`, `hostAudioQueue`, `hostAudioSlotFree`, `hostAudioStart`, `hostDebugAudio`, `hostDirClose` |
| named game code with no definition (stub or huge function, or its file did not compile) | 42 | `__cntlzw(unsigned long)`, `acIsRunning`, `acMain`, `animGroupBaseAsync`, `animPaperPoseDispSub`, `bgMain` |
| undecompiled game code (func_...) | 24 | `func_8005bf08`, `func_8007ee24`, `func_8007eff0`, `func_800abf3c`, `func_800abfe4`, `func_80112a98` |
| undecompiled data (lbl_...) | 18 | `lbl_803245c8`, `lbl_8032486c`, `lbl_80327220`, `lbl_80327fd8`, `lbl_803367d0`, `lbl_80408540` |
| GX | 17 | `GXClearBoundingBox`, `GXGetProjectionv`, `GXGetTexObjHeight`, `GXGetTexObjWidth`, `GXReadBoundingBox`, `GXReadDrawSync` |
| SDK: NAND | 9 | `NANDChangeDirAsync`, `NANDCheckAsync`, `NANDCreateAsync`, `NANDDeleteAsync`, `NANDReadAsync`, `NANDSafeCloseAsync` |
| sound (spsnd*, spmario_snd) | 8 | `spsndBGMOff_f_d_alt`, `spsndBGMOn`, `spsndClearFlag`, `spsndExit`, `spsndMain`, `spsndSFXOff` |
| SDK: OS | 6 | `OSLink`, `OSRestart`, `OSReturnToMenu`, `OSSetResetCallback`, `OSShutdownSystem`, `__OSUnlockAllMutex` |
| SDK: MEM | 3 | `MEMAllocFromExpHeapEx`, `MEMFreeToExpHeap`, `MEMGetSizeForMBlockExpHeap` |
| SDK: CX (compression) | 2 | `CXGetCompressionHeader`, `CXUncompressLZ` |
| SDK: DEMO | 2 | `DEMOBeforeRender`, `DEMODoneRender` |
| SDK: matrix/vector | 2 | `PSMTX44MultVec`, `PSMTXRotRad` |
| NW4R (layout, ut, snd) | 2 | `nw4r::lyt::DrawInfo::DrawInfo()`, `nw4r::lyt::DrawInfo::~DrawInfo()` |
| SDK: TPL | 1 | `TPLGetGXTexObjFromPalette` |
| runtime / MSL C library | 1 | `__mapdrv_make_dl` |

Full list with demangled names: `platform/3ds/reports/missing-symbols.txt`.
