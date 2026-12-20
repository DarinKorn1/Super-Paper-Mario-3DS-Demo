# GalaxyCTR and MKW-3DS study: what to reuse for a Super Paper Mario 3DS port

Written 2026-12-20. Read-only study. Nothing built, nothing cloned, nothing run; the only file written is this one.
Sources read: `CLAUDE.md`, `notes/phase4-feasibility.md`, `notes/remaining-work.md`; in `galaxyctr-beta/`: `README.md`, `LICENSE`,
`LICENSE-Petari`, `licenses/README.md`, `docs/DETAILS.md`, `docs/CREDITS.md`, `platform/3ds/HARDWARE_LIMITS.md`, the top of
`platform/3ds/PENDING_DECOMP_CHANGES.md`, `tools/3ds/configure.py`, `platform/3ds/host/host.h` and the header comments and function lists of
`platform/3ds/rvl/*`, `platform/3ds/gx/*`, `platform/3ds/include/GX*3DS.hpp`; in `MKW-3DS/`: `LICENSE`, `NOTICE`, `README.md` and the
headings and headline lines of `CHANGELOG.md` only (no source file opened). Also `spm3ds-demo/README.md`, `source/gfx.h`, `source/room.c`,
`tools/convert_room.py` (headers and format lines) for the comparison.
"Not verified" below means exactly that: I did not read the code that would answer it. The effort numbers are guesses, as in `phase4-feasibility.md`.
`galaxyctr-beta/` and `MKW-3DS/` were already in the outer `.gitignore`; nothing to add.

## Summary

- GalaxyCTR is the closest thing to our goal: a **source-level port of a Wii decompilation to the New 3DS**, running natively, with the Wii
  SDK replaced by a thin layer. Its structure (a Wii-ABI "game world", a libctru "host world", one C header between them) is sound and we should adopt it.
- Its platform layer **fits SPM well for OS, DVD, NAND, KPAD, VI, SC, AI, MEM and the matrix maths**. It has **no GX API at all** (by design) and
  **no CX/LZ**, and its audio is built around JAudio2, which SPM does not use. Those three are our real work.
- GalaxyCTR avoids the problem that blocks us: **Petari is almost complete and has its data in C or in disc files**. We have 29% of `main.dol`
  exact and the `.data` problem (`phase4-feasibility.md` section 8). A 3DS bring-up does not remove that blocker; it only removes the PC detour.
- Recommendation (section 4): **skip the PC/Aurora build and bring up directly on the 3DS**, using GalaxyCTR's layering as a model and copying
  only what the licence allows, with a small GX-subset layer written by us over Citro3D. Keep Azahar as the day-to-day test target.
- MKW-3DS: ideas only. Its newer code forbids copying even rewritten code. Section 5 lists general techniques and which parts are MIT.

## 1. GalaxyCTR's Wii SDK replacements against what SPM calls

Our library list is `phase4-feasibility.md` section 1. GalaxyCTR's files are in `platform/3ds/rvl/` (line counts from `wc`).
Function lists are the names defined in each file (found by a name pattern, so a miss is possible).

| SPM library (distinct fns called) | GalaxyCTR has | Reuse | What is missing or different for SPM |
|---|---|---|---|
| **GX** (76) | **Nothing, on purpose.** `DETAILS.md` section 5: "neither the GX/GD SDK nor a GX command interpreter is linked". Pieces: `GXImmediate3DS.hpp` (macros turning `GXBegin/GXPosition3f32/GXColor1u32/GXTexCoord2f32/GXNormal3f32/GXLoadPosMtxImm/GXEnd` into its `TDDraw` immediate primitives, "only the forms the converted files use"), `GXToCitro3D.hpp` (116 lines: compare, blend, cull, stencil, write masks), `gx_delta.cpp` (state changes as data) | **Idea and tables: yes. Code: no.** | We call 76 GX functions at 1,134 sites, many of them the state calls (`GXSetTev*`, `GXSetBlendMode`, `GXSetZMode`, `GXSetVtxDesc`, `GXSetVtxAttrFmt`). GalaxyCTR patches each draw site with `#ifdef __3DS__` instead of keeping a GX API. We need a **GX-subset layer** (section 3). Its immediate-geometry macros are a model for the `GXPosition*` family only. |
| **Matrix and vector** (27) | `mtx.cpp`, 499 lines: `PSMTXConcat/Copy/Identity/Inverse/MultVec/MultVecSR/MultVecArraySR/Quat/RotAxisRad/RotTrig/Scale/ScaleApply/Trans/TransApply`, `PSMTX44Copy/Identity`, `PSVECAdd/Subtract/Scale/Normalize/Mag/Distance/DotProduct/CrossProduct` | **High, nearly as it is.** Same API. | Compare with our 27 names (not done: e.g. `MTXOrtho`, `MTXFrustum`, `PSVECSquareMag`, `PSMTXReorder` would need checking). Plain C, so a missing one is minutes of work. |
| **MSL C library** (27) | Does not compile MSL. Uses newlib and a force-included `msl_compat.h`; `printf.cpp` plus linker `--wrap` redirect `printf` and friends; `strstr.c`, `wchar.cpp` | **Technique: yes.** | Our `sprintf` (67 sites) must keep MSL formatting where the game depends on it. `printf.cpp` is 35 lines, so the wrap trick is cheap to copy. |
| **OS** (27) | `os_core.cpp` (345): arena Hi/Lo (MEM1 and MEM2), `OSGetTime/Tick`, `OSReport/VReport/Panic`, interrupts, `OSTicksToCalendarTime`. `os_thread.cpp` (932): threads, alarms, "interrupts delivered at safe points". `compat.cpp` (reboot/shutdown/restart/power callback). Reuses the decompiled `OSMessage.c` and `OSMutex.c` directly. | **High.** Same API. | SPM's `OSYieldThread` and thread use must be checked against its scheduler (SPM uses few threads: not measured). The 932-line thread file could be reduced if SPM is effectively single-threaded. |
| **MEM expanded heap** (9) | **Reuses the decompiled `mem_allocator.c`, `mem_expHeap.c`, `mem_heapCommon.c`, `mem_list.c`** (`SDK_SOURCES` in `configure.py`) | **High.** | These come from Petari's `src/RVL_SDK/mem/`, which is CC0 (`LICENSE-Petari`). We have no matched MEM code (it is in our unsplit tail), so taking Petari's is a real shortcut. Struct layouts must match SPM's `MEM*` use (check `MEMCreateExpHeapEx` flags). |
| **DVD** (12) | `dvd.cpp` (415): an FST-like table built by scanning the SD folder, so "entry numbers and directory iteration behave like on the Wii", case-insensitive; `DVDOpen/FastOpen/ReadPrio/ReadAsyncPrio/ConvertPathToEntrynum/OpenDir/ReadDir/...`; async reads complete "through the I/O interrupt". | **High (needs small changes).** | Covers every DVD call SPM makes by name. `DVDMgr*` is SPM game code on top of it. SPM reads many files through its own archive layer (U8, LZ10): the converter must produce them. |
| **CX / LZ** (3) | **None found** (`grep` for `CX`, `LZ`, `Uncompress` in `rvl/` matched nothing). Its converter has `yaz0.py` (SMG uses Yaz0). | No | Write `CXUncompressLZ` / `CXGetUncompressedSize` (LZ10, about 60 lines), or pre-decompress at conversion time. |
| **TPL** (3) | `tpl.cpp` (56 lines): `TPLBind`, `TPLGet`. `jut_texture.cpp` (1,110) is JUTTexture-specific. | **Partial.** | Tied to its texture path (converted PICA textures, `JUTTexture3DS`). SPM needs `TPLGetGXTexObjFromPalette`, which returns a `GXTexObj`: that needs the GX-subset layer's texture object. |
| **NAND** (11) | `nand.cpp` (175): `NANDOpen/Read/Write/Create/Delete/Move/Check/GetLength/GetHomeDir/InitBanner`, files under `sdmc:/smg/nand` | **High.** | SPM uses the `NAND*Async` family: check each against what exists (only the sync set was found by name). |
| **KPAD / WPAD** (8 / 3) | `kpad.cpp` (443): `KPADInit/Read/Reset`, the `KPADSet*` setters, `WPADControlMotor`, `WPADSetAutoSleepTime`, `WPADProbe`, ... Buttons, Circle Pad, C-Stick and touch screen become Wii Remote and Nunchuk (`host.h`, "HostInput"). | **High.** | Covers our `KPADInit` and `WPADControlMotor`/`SetAutoSleepTime`. SPM-specific mapping is ours: the pointer (Tippi and pixls) from touch or stick, and **sideways Remote** orientation (accelerometer values; the 3DS has a gyro). |
| **VI / DEMO** (3 / 3) | `vi.cpp` (144): `VIInit/Configure/Flush/WaitForRetrace/SetNextFrameBuffer/...`. No `DEMO*`. | **High.** | `DEMOGetRenderModeObj` (10 sites) is a few lines of constants. |
| **AX / DSP / AI** | `ai.cpp` (86, `AIInit/InitDMA/StartDMA/RegisterDMACallback/...`), `dsp.cpp` (547) and the host audio: all **JAudio2-shaped**. | `ai.cpp`: yes. Rest: **no** | SPM uses **AX and NW4R snd**, not JAudio2. GalaxyCTR's sound design (let the game's sound code decide what plays, play the notes with the 3DS's own NW4C engine, mix the overflow voices in software) is the useful idea. See "Sound" below. |
| **SC** (1) | `sc.cpp` (46): `SCGetAspectRatio/Language/SoundMode/ProgressiveMode/EuRgb60Mode` | **Direct.** | Nothing. |
| **NW4R lyt/ut** | Compiles Petari's `src/nw4r` for its layouts; `gx/tev_compile.cpp` (354) turns layout materials' TEV into PICA combiners | **Maybe** | SPM's nw4r is in our unsplit gaps and not decompiled. Petari's `src/nw4r` and `libs/nw4r/include` are CC0 and could stand in if the nw4r **version** is compatible (SMG and SPM are close in date; not checked). A file-by-file struct-layout check is needed before trusting it. |
| Bluetooth stack, Mii, movies | Mii via `rfl.cpp`, movies via `host/movie.c` (H.264) | Not needed for milestone 1 | SPM's `bta_*`/`btm_*` tail is not needed: input comes from `kpad.cpp`, so the whole Bluetooth tail can be dropped. |

**Sound.** `DETAILS.md` section 7: the original sound code runs; notes are played by an **NW4C** engine (`platform/3ds/host/nw4c/`: archive, bank, echo, sequence,
waves) through the 3DS audio chip (15 voices), the other voices mixed on a second core; streamed music is `.bcstm` (DSP-ADPCM). SPM's `.brsar`, `.rwsd`,
`.brstm` are the Wii cousins of the 3DS `.bcsar`/`.bcstm` formats. The conversion in GalaxyCTR relies on **pysar-core, which is GPL-3.0-only**
(`licenses/README.md`): do not use it (section 6). `spm3ds-demo/tools/convert_bgm.py` (our own, to raw PCM, 6 MB for one song) is the clean alternative for
streamed music; short sound effects are our own work. SPM's AX layer needs a replacement of its own: not studied.

**Overall.** About 8 of the 14 library rows can be taken as they are or with small changes. The costs that remain are GX, TPL objects, CX and sound.

## 2. Rules and structure: adopt, adapt or skip

| Item | What GalaxyCTR does | Verdict |
|---|---|---|
| **Game / host split** (`DETAILS.md` section 4) | Game world: decomp, SDK replacements, renderer, built with the Wii compiler's conventions. Host world: graphics, audio, files, threads, input through libctru and Citro3D. They talk only through `platform/3ds/host/host.h` (708 lines, about 190 `host*` functions, plain C types, no enums, no libctru types). | **Adopt as is.** It is the right fix for the enum-size and `wchar_t` hazards, and it fits our `-m32`-style thinking: one boundary header. Start with a much smaller `host.h` (log, fatal, main loop, input, file read, time, texture create, draw). |
| **Game-world flags** (`configure.py`) | `-march=armv6k -mtune=mpcore -mfloat-abi=hard -mtp=soft -O3 -fno-short-enums -fshort-wchar -fexec-charset=CP932 -fstack-reuse=none -fcheck-new -fno-strict-aliasing -fno-math-errno -mword-relocations -ffunction-sections -fdata-sections -D__3DS__`, C++14, no RTTI/exceptions, force-included `msl_compat.h`, `-w` | **Adopt the idea, test each flag for C.** SPM is C (`gnu99`). `-fno-short-enums`/`-fshort-wchar` matter when headers have enums in structs. **`-fstack-reuse=none`** is a trap worth copying: Metrowerks never reuses a dead block's stack slot and the game relies on it. `-fno-strict-aliasing` matters for our pointer-casting C. `-fexec-charset=CP932` matters for our Japanese strings only if they appear in C source. Note the `-march=armv6k` target: New 3DS only needs ARM11, so `armv6k` is right for both. |
| **`#ifdef __3DS__` rule** (`DETAILS.md` section 3) | Decompiled sources change only inside `#ifdef __3DS__` with a comment above saying what and why; Wii compiler sees the original. Verified by the Wii `main.dol` SHA-1 and a script that must show zero differences. | **Adopt, and it fits us perfectly.** Our equivalent of the SHA-1 check is `safe_push.py` (`main.dol` and `relF.rel` both OK) plus `check_matches.py`. Add one check: every `#ifdef __3DS__` block is listed, and a build without `__3DS__` still matches 100%. |
| **Change log of decomp edits** | `platform/3ds/PENDING_DECOMP_CHANGES.md` (1,560 lines): each 3DS-only change with its reason, kept on a private `3ds-port` branch | **Adopt, smaller.** A short `notes/3ds-decomp-changes.md`, one entry per `#ifdef`. Beware: we must not put 3DS edits on `master`'s matching path; keep a `3ds-port` branch of `spm-decomp` and never push it to `upstream` (CLAUDE.md rule 9). |
| **Source layout** | `platform/3ds/{rvl,gx,snd,host,include}` beside the unmodified decomp tree | **Adapt:** mirror it as `platform3ds/` in the outer repo (our code, kept apart from the CC0 `spm-decomp`) and add it to the build as extra sources, without editing `config/EU0`. |
| **Build** (`tools/3ds/configure.py`, 321 lines) | Python writes `build.ninja`: compile rules per world (`cxx_game/cc_game/cxx_host/cc_host`), picasso for shaders embedded as C arrays (`embed.py`), link to `.elf`, `.3dsx`, then `check_3dsx.py` verifies the `.3dsx` loads. `SDK_SOURCES` lists the few decompiled SDK files used as they are; `REPLACED_SOURCES` lists decompiled files replaced by a port version. | **Adapt.** The `REPLACED_SOURCES` idea is exactly what we need (replace unmatched stubs with 3DS-side code). The `--wrap` and embedded-shader steps are copyable. We use our own `configure.py` for the matching build and would write a second, separate one: **do not mix them**, so the matching build stays untouched. |
| **Converter** (`tools/3ds/convert_smg_files.py`, 2,839 lines, plus `builder/*.py` and `native/*.py`) | One self-contained PC program (modules packed by `bundle_converter.py`). Converts once: byte order to little-endian, textures to PICA formats (reduced where memory demands), models to `.n3d`, audio to NW4C, movies to H.264. Per-format version numbers (`FILES_VERSION`) so a release re-converts only what changed. | **Adapt the shape, not the code.** Its format modules are for J3D, RARC, Yaz0, JPA, KCL, BMG: SPM uses none of these. Reusable: the version-per-format idea, the "console never converts anything heavy" rule, the `tpl.py` decode logic (check licence and format coverage first), `texreduce.py` ideas. Our `spm3ds-demo/tools/convert_*.py` already follow the same pattern. |
| **Builder app** (Qt, self-update, CIA packaging, `tools/beta/`) | A GUI that reads the user's disc image, converts, builds the CIA, updates itself | **Skip for now.** Large, and **the builder executables are GPL-3.0** because they carry pysar-core. A later "user builds their own CIA from their own disc" step is needed, but write our own small one. |
| **Hardware-limits document** | `HARDWARE_LIMITS.md`: depth as a texture, indirect textures (effect, workaround, what to try later) | **Adopt as a template**: keep our own, listing each GX feature SPM uses that the PICA lacks. |
| **Test discipline** | Every build tested on real hardware; "An emulator never decides that something works"; one GPU hang never showed in an emulator | **Adopt.** Our `azahar_test.py` is for iteration; milestone sign-off needs the real New 3DS XL. |
| **Section boxes in comments, plain-English commit messages** | `DETAILS.md` section 9 | **Adopt lightly.** Good for a beginner who must read the code later. |

GalaxyCTR states its port code is "written by an AI assistant" and that its author tests every build on hardware; the project's checks
(identical Wii hash, change list, hardware tests) are what make that safe. We already have the same kind of checks for the matching build.

## 3. Graphics: GalaxyCTR against our Flipside demo

### What each does

| | GalaxyCTR | Our Flipside demo (`spm3ds-demo`) |
|---|---|---|
| Models | Converter compiles J3D materials and vertices into `.n3d` (`native/mat.py`, `n3d.py`); the game's matrices and animated values are applied at draw time (`native.cpp` 4,112 lines, `native_submit.cpp`). No GX at run time. | `convert_room.py` bakes the map into 16-byte vertices (`s16 x,y,z, s16 u,v, u8 rgba`) and batches; `convert_mario*.py` for Mario. |
| Materials | TEV compiled to the PICA's 6 combiners, multi-pass beyond 6 stages or 3 textures, stencil for destination alpha, approximations for indirect textures | One shader; `TexEnv` is "tex times colour" or "colour only"; alpha test; cull from the game's cull byte; wrap modes |
| Textures | Converted to PICA formats on the PC, reduced where memory needs it | TPL decoded in Python (formats CMPR, IA4, IA8, RGB565/5A3 handled in `convert_room.py`), then devkitPro `tex3ds` to ETC1 (ETC1A4 with alpha) |
| Hand-written draws | `GXImmediate3DS.hpp` macros onto `TDDraw` immediate primitives, plus `GXToCitro3D` for state | Not applicable yet (the demo has no immediate-mode draws) |
| Clipping | CPU clip of huge triangles that cross the near plane, CPU subdivision of large projected-texture triangles (`native_clip.cpp`, `clip.c`) | None (maps are baked, and the camera is the game's) |
| Safety rules | A vertex shader must write every output component on every path or the real GPU hangs (emulators do not show it) | Not recorded in our notes: check our shader for it |

### How they compare for SPM

SPM is not SMG. The game draws a large part of its scene **directly with GX calls each frame** (`dispdrv` draw lists, window and effect code
in `gxsub`, `windowdrv`, `fontmgr`), not from a J3D model. That means:

1. GalaxyCTR's **offline model pipeline is only partly relevant.** J3D (`j3d.py`), RARC, JPA and its `.n3d` format do not apply. The idea
   (compile materials and vertices once on the PC) does apply to SPM **maps and character models**, which our demo already does in its own format.
2. GalaxyCTR's **per-call-site patching does not scale to 1,134 sites** unless we want to edit most of our files. We would instead implement a **GX-subset API on top of
   Citro3D**: record state (`GXSetZMode`, `GXSetBlendMode`, `GXSetCullMode`, `GXSetTev*`, `GXSetVtxDesc`/`AttrFmt`, texture objects), and on `GXBegin` pick a cached
   PICA state and shader variant. This is what Aurora does for the PC (`phase4-feasibility.md` section 2). GalaxyCTR says its early GX-interpreting
   version was "far too slow", but that interpreted SMG's FIFO and display lists every frame for big 3D models. SPM's per-frame geometry is much lighter
   (paper-style scenes); this is my inference, not a measurement, and the milestone should measure it before we rely on it.
3. Reuse list, in order of value:
   - **`GXToCitro3D.hpp` table, as knowledge**: the 3DS depth buffer holds 1 at the near plane so every depth comparison is reversed; the alpha-compare map; blend equation and factors; `GX_CULL_BACK` is `GPU_CULL_FRONT_CCW`; stencil used where the Wii counts in destination alpha. These are exactly the values our demo had to discover (our `room.c` uses `C3D_AlphaTest` and a cull mapping). Short, MIT, easy to credit.
   - **`tev_terms.h` / `tev_compile.cpp`** (header comments only read): a TEV-to-combiner compiler, the model for our GX TEV state.
   - **The PICA traps list** (near-plane-only clipping, projective texture warping, the vertex-shader output rule) and **`native_clip.cpp`**'s solution if SPM geometry crosses the near plane (the 2D/3D flip and camera work may do so: not checked).
   - **Texture reduction ideas** (`texreduce.py`): memory is tight on any 3DS port.
   - **`HARDWARE_LIMITS.md`** as the template for our own limits list.
4. Not reusable: `native.cpp`, `native_submit.cpp`, `particle.cpp` (JPA), `NativeFur3DS`, `WaterRender3DS` (SMG-specific), and its shaders as shipped (SPM's vertex formats differ), though `gx.v.pica` is a good reference for the "one program, several entry points" layout.

## 4. Recommendation: skip the PC build, bring up on the 3DS directly?

**Yes, with two conditions** (a 32-bit headless host build for logic tests, and keeping the boundary header clean).

### Why the 3DS is the better first target

| Pro | Detail |
|---|---|
| It *is* the 32-bit little-endian target we wanted anyway | `phase4-feasibility.md` section 4 recommends a 32-bit build so `PTR()` (`(s32)(addr)`) and struct layouts work. The 3DS is 32-bit ARM, so the pointer problem does not need a workaround, and **no Aurora/Dawn 32-bit question** (unanswered in section 9 of that note) remains. |
| No second graphics back end | A PC build needs Aurora (WebGPU, Dawn, SDL3) *and* later a 3DS back end. Bringing up on the 3DS means one GX-subset layer, written once. |
| A working template exists | GalaxyCTR proves the layering, flags, file layer, input mapping, saves and interrupt delivery on the target. The PC path has none for our case. |
| The data work is shared | Byte-swapped, relocated data (`phase4-feasibility.md` section 8) is needed for both targets. Our demo converters already prove it for the 3DS. |
| Memory fits better than SMG's | SPM is a 2007 Wii game; GalaxyCTR reports its SMG build only just fits. (SPM's real working set was not measured: check `OSGetMEM1ArenaLo/Hi` use.) |
| Real performance numbers early | The 804 MHz New 3DS CPU is the real constraint, and a PC build would not show it. |

### Cons and risks

| Con | Detail |
|---|---|
| Slower debug loop | No debugger on hardware; Azahar helps but does not reproduce GPU hangs. Mitigation: a **headless 32-bit host build on the PC** (same game world, `host.h` implemented with stubs and file reads, no graphics) to run game logic under a debugger and in tests. This is *not* the Aurora path and costs a few days because `host.h` is small. |
| GPU is much weaker than the Wii's in some ways | 6 combiners (Wii 16 TEV stages), no indirect textures, near-plane-only clipping: see `HARDWARE_LIMITS.md`. SPM's effects and window overlays may need approximations (not studied). |
| GalaxyCTR's real blocker is ours too | It works because Petari covers the game. We cover 29% of `main.dol`; the title screen touches stubs, unsplit gaps and deferred huge functions (`phase4-feasibility.md` section 6.1). **A 3DS target does not make the stub problem smaller.** |
| `.data` / script data (section 8 of the feasibility note) | GalaxyCTR does not face it. We still need option B (typed, build-time conversion). |
| Sound | SPM's AX/NW4R snd is not decompiled; GalaxyCTR's replacement is JAudio2-shaped. Keep audio silent for milestone 1. |
| Old 3DS | GalaxyCTR could not fit the original 3DS and is New 3DS only. Our target is the New 3DS XL, so this is a non-issue for us. |
| Project effort is mostly *not* platform | Even with reuse, matching-time work on stubs dominates. |

### Rough effort (guesses, one person with AI help, working days)

| Part | `phase4-feasibility.md` (PC) | Revised (3DS direct) | Note |
|---|---|---|---|
| 4.0 Decisions | 1-2 | 1-2 | Licence of our platform layer, who owns data |
| 4.1 Aurora spike | 3-5 | **0** | Dropped |
| 4.2 Platform layer | 10-15 | **6-10** | Adapt `os_*`, `dvd`, `nand`, `kpad`, `vi`, `sc`, `ai`, `mtx`, MEM from GalaxyCTR/Petari; write `CX`, `TPL`, `DEMO`, MSL wrap |
| 4.2b GX-subset layer over Citro3D | included in "Aurora" | **15-30** | New cost: state tracking, TEV to combiner, texture objects, immediate geometry, shaders |
| 4.3 Data path | 15-40 | 15-40 | Unchanged; the 3DS demo converters are the precedent |
| 4.4 Frame loop and main | 5-10 | 5-10 | |
| 4.5 Fill the gaps | 30+ | 30+ | The dominant, open-ended part |
| 4.6 Audio, saves, pointer | 15-30 | 15-30 | Saves and pointer are cheap now (`nand`, `kpad` exist); audio is not |
| Headless 32-bit logic host (optional) | n/a | 3-5 | The mitigation above |

Net: about **-10 to +5 days** against the PC plan, with a better final product, but the open-ended items are unchanged.

### First milestone: the title screen on the 3DS

Needs (on top of the list in `phase4-feasibility.md` section 6.1):

1. **A 3DS build of the code the title path runs** (`seq_logo`, `seq_title`, `seqdrv`, `dispdrv`, `framedrv`, `fadedrv`, `camdrv`, `mapdrv`, `fontmgr`, `msgdrv`, `evtmgr*`, `filemgr`, `dvdmgr`, `relmgr`, `main`, `spmario`), with `REPLACED_SOURCES`-style 3DS versions for stubs. Which module holds the title screen is still **unverified**.
2. **Platform layer**: copy-adapt `os_core/os_thread`, `dvd`, `nand` (stub is fine), `kpad` (buttons only), `vi`, `sc`, `ai` (silent), `mtx`, MEM; add `CX`, `TPL`, `DEMO`, MSL wrap.
3. **GX-subset layer**, limited to what the title uses: textured quads and text (`romfont`, `fontmgr`, window), vertex descriptors, blend/Z/alpha, one or two TEV configurations, TPL texture objects, CPU-side matrices; frame start and end (`VI`/`DEMO`).
4. **Data**: the title screen's scripts, tables and strings converted from the user's own `main.dol` (converter, never committed), and the TPL and font files converted to PICA formats, reading from an SD folder.
5. **Frame loop on the host**: `hostMainLoop`, vsync, input read, a log screen on the bottom (the way `host/main.c` does it) so crashes are readable on the console.
6. **Test**: Azahar via `azahar_test.py` for iteration, then the New 3DS XL. Pass = title logo and menu text draw, button press advances, no crash for N minutes.
7. **Gate before starting**: a one-day paper check listing, for each function the title path reaches, whether it is exact, a near-miss, a stub or in an unsplit gap. If there are more than a handful of unsplit-gap functions on the path, finish the file split first.

## 5. MKW-3DS: ideas only

**Not copied, not closely paraphrased.** The notes below come from the public README, `NOTICE`, and the changelog headlines. I opened no source file.

### Licence scope (from `LICENSE`, `NOTICE`, `licenses/`)

| Part | Licence | Can we copy it? |
|---|---|---|
| MiniBandit's work **from 0.8.0 onward**, and any file marked `SPDX-License-Identifier: LicenseRef-MKW3DS` | **MKW 3DS Licence 2.0**: read, build for yourself, contribute back; **no publishing, no code taken from it, "code rewritten from it line by line", or translated into another project/port** | **No.** Not even rewritten. |
| MiniBandit's work **up to 0.7.0** | MIT (`licenses/MIT-MiniBandit-up-to-0.7.0.txt`) | Yes, but **only from the 0.7.0 tag/release**. This snapshot "does not carry the original repositories' commit history", so the files here cannot be told apart from later ones. |
| The inherited base (dudewhat's original port) | `NOTICE`: "did not include an explicit license; this snapshot does not expand that grant" | **No clear permission.** Treat as not copyable. |
| ethanseagull's merged changes (ordered LZ4 packs `tools/pakpack.c`, race-load RAM cache, settings page, pipelined menus and races, surround mix, Old 3DS work) | MIT (`licenses/MIT-ethanseagull.txt`), copyright 2026 ethanseagull | Yes, **from his own repository** at the named commit, with his notice. Check each file's header first. |
| Kinoko (kart physics), noclip.website, gclib | MIT | Yes, with notices (Kinoko is Mario Kart specific; not useful for SPM) |
| Citro3D copy in `vendor/` | zlib | Yes; we already use libctru/citro3d from devkitPro |
| `ogws` and `mkw` decompilation references | CC0 | Yes, not relevant to SPM |
| CFL Mii source, CFL-tool, pycgfx | **No explicit licence found** | No |
| Mario Kart Wii artwork and media | Nintendo / not MIT | No |

### General techniques worth knowing (all common practice, not code)

- **Asset packing.** Fold the many small files into a few big ones, ordered by the order the game reads them, compressed with a fast lossless codec
  (LZ4), so the SD card is read in a few large sequential reads and first-time install copies a handful of files (the changelog reports about 1,900
  small files becoming three packs). *For us:* an optional pack step after our converter; our `DVD*` layer already works from a table, so a pack index fits it.
- **Memory caches and reuse.** Keep resources of the next level in memory when it reuses them (the changelog describes reusing already loaded
  racers, items and effects between races, and a "race-load RAM cache"); budget VRAM, ordinary heap and the LINEAR heap separately; fall back to a
  lower-detail model when an allocation fails instead of failing the load; do not allocate once the heap is locked for play. *For us:* map to map
  transitions that reload the same Mario and pixl assets.
- **GPU-side housekeeping.** Reorder triangles for the GPU's vertex cache, weld duplicate vertices, avoid re-sending identical vertex layout, buffer and
  combiner register state (the changelog lists cached vertex layouts and combiner state). *For us:* a redundant-state filter inside the GX-subset layer.
- **Frame pipelining.** Build the next frame's draw data while the current one is drawing (two threads or two cores); pace frames to the screen refresh
  to avoid microstutter. GalaxyCTR does a similar split (logic on core 0, render worker on core 2).
- **Stereo 3D.** Render the scene twice with the left and right eye projections when the 3D slider is up, and once at the sharper 800-pixel width
  when it is down; share resources between the two eyes and keep depth and render state consistent between them; the changelog records bugs from not doing so.
  *For us:* the demo already has stereo 3D, so the decision is made; SPM's 2D/3D camera flip is a separate question.
- **Original (old) 3DS optimisations.** Lower detail sooner by distance, fewer particles, smaller textures, a larger main stack, and avoiding heap
  fragmentation from big reads. GalaxyCTR chose New 3DS only instead, and so should we.
- **Build and packaging conveniences** (builder that fetches or checks devkitPro, a Docker build): optional, and pointless before the port runs.

## 6. Licence obligations for reusing GalaxyCTR

This is a practical reading, not legal advice.

| What | Licence (evidence) | What we must do |
|---|---|---|
| GalaxyCTR's own code (`platform/3ds/`, `tools/3ds/`, docs) | **MIT**, "Copyright (c) 2026 Im-Monee" (`galaxyctr-beta/LICENSE`) | In every copy or "substantial portion", keep the copyright line and the permission notice. Practically: a `THIRD_PARTY/galaxyctr-LICENSE.txt` in our repo, and a header comment in each copied or adapted file saying where it came from (file name, GalaxyCTR commit) and that it is MIT. Keep adapted files in a separate folder so the boundary stays visible. |
| Petari's decompiled sources (`src/`, `libs/`, `include/`) | **CC0 1.0** (`LICENSE-Petari`) | No obligation. We may still credit it. We would take pieces (e.g. `mem_*.c`) from Petari, not from GalaxyCTR, where possible. |
| The builder executables and their packed programs | **GPL-3.0** as a whole, because they carry **pysar-core (GPL-3.0-only)** and FAAD2 (GPL-2.0-or-later) (`licenses/README.md`) | **Do not copy** the builder, launcher or `tools/3ds/nw4c_audio.py`, and do not link pysar-core. Their source files may be MIT individually (not verified per file), but a copy that calls pysar-core is GPL. |
| Qt / FFmpeg / Mesa inside the builder | LGPL / LGPL-2.1+ / MIT | Not relevant unless we copy the builder. |
| libctru, citro3d | zlib (devkitPro) | We already use them: keep the notice if redistributed. |
| Game data | Nintendo's | Never copied (CLAUDE.md rule 4), as GalaxyCTR states. |
| The README's note that the code is AI-written | Not a licence term | No effect on the notice requirement. Whether AI-written code carries copyright is not something this study decides. |

**Effects on our repository.** `spm-decomp` is CC0 and stays so: put GalaxyCTR-derived files only in the outer repo's platform folder, not in `spm-decomp`.
MIT is compatible with our CC0 code and with Aurora (MIT) if we ever use it; it is not compatible with copying GPL code (NSPB, spm-nx, pysar-core).
Per-file headers inside GalaxyCTR were not checked: before copying a file, open it and check for its own licence line or a third-party origin
(for example code derived from Dolphin, which is GPL, or from the Wii SDK), because the top-level MIT file does not guarantee every file in the tree.

**Practical rule.** Copy only: `GXToCitro3D.hpp`-style tables (small), the OS/DVD/NAND/KPAD/VI/SC/AI/matrix files after a per-file check, and the build pattern.
Everything else: read for ideas, write our own.

## 7. What I could not determine

- Whether any file in GalaxyCTR's `platform/3ds/` carries its own, non-MIT licence line (headers not scanned).
- The exact overlap between our 27 matrix/vector names and `mtx.cpp`, and whether the thread file is more than SPM needs.
- Whether Petari's `src/nw4r` and `src/RVL_SDK` match the library **versions** SPM links (they are the same era, not the same build).
- SPM's real memory use and how GalaxyCTR's memory modes would map onto it.
- Whether SPM geometry needs CPU clipping at the near plane or projective-texture subdivision.
- The cost of a GX-subset layer on the New 3DS: needs the title-screen measurement.
- Whether `tev_compile.cpp` and `tev_terms.h` cover enough TEV forms for SPM's windows and fonts (headers read, not the logic).
- For MKW-3DS: which files are the MIT 0.7.0 versions; I did not look at any source.
