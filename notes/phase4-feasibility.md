# Phase 4 feasibility: a native PC build of the decompiled game

Written 2026-12-12. Read-only investigation: nothing built, edited, committed or stopped; nothing cloned.
Sources: `spm-decomp/` (master, EU0), `spm-decomp/spm-headers/`, `NewSuperPaperBros/` (NSPB, commit `1f961e7`), its bundled
`wiicompiled/aurora-main/`, and a web read of the `spm-nx` README and LICENSE (no clone).
Counting script (not kept in the repo): scratchpad `libcount.py`. "Called" means a name followed by `(` in `spm-decomp/src/*.c` and
`rel/dan.c`, comments removed. It counts calls written in our C, not what the whole game calls.

## Summary

- NSPB is **not a decompilation port**. It translates the original PowerPC code (the whole `main.dol` and `relF.rel`, library code included) to C++
  and runs it on a **flat 4 GiB big-endian guest memory** with byte swaps on every access. It replaces only the hardware-facing library layer
  (about 396 functions, found by `PPC_NATIVE_OVERRIDE*` in `NewSuperPaperBros/wiicompiled/runtime/src/hle/`).
- Aurora (MIT) is the one piece we can reuse as it is: it exports **ordinary C GX/PAD/DVD/CARD functions** with native pointers.
- The real blockers for our own C on PC are not the library layer. They are (1) **only 29% of `main.dol` is exact C** and `relF` is almost not started,
  (2) **game data (scripts, tables, strings) is not C**: it is split out of the original binary, and (3) 64-bit pointers break the game's own data design
  (`PTR(addr) ((s32)(addr))`). A **32-bit PC build** removes (3) almost entirely and is recommended.

## 1. Library calls made by our decompiled C

Per group: distinct functions called / total call sites. The 1,595 distinct `func_8xxxxxxx` callees (4,040 sites) are mostly game code, but some are
library code with placeholder names; they cannot be split without address ranges (see section 9).

| Library | Distinct | Sites | Most-used (sites) | Weight for a first PC build |
|---|---|---|---|---|
| GX (graphics) | 76 | 1,134 | `GXPosition3f32` 139, `GXTexCoord2f32` 95, `GXSetZMode` 46, `GXSetBlendMode` 43, `GXSetVtxDesc` 43, `GXSetVtxAttrFmt` 43, `GXSetAlphaCompare` 41 | **Highest** |
| Matrix and vector (`PSMTX*`, `PSVEC*`, `MTX*`) | 27 | 950 | `PSMTXConcat` 170, `PSVECScale` 159, `PSVECAdd` 145, `PSMTXTrans` 70 | High, but trivial (plain maths) |
| MSL C library | 27 | 698 | `strcmp` 273, `memset` 107, `fabsf` 71, `sprintf` 67, `memcpy` 25 | High, trivial (use the host libc, see section 4 for `sizeof`/format traps) |
| OS | 27 | 57 | `OSTicksToMilliseconds` 13, `OSGetTime` 10, `OSPanic`, `OSYieldThread`, `OSGetMEM1ArenaLo/Lo` | Medium (time, arena, report) |
| MEM (expanded heap) | 9 | 19 | `MEMCreateExpHeapEx` 6, `MEMAllocFromExpHeapEx` 3 | Medium (the game's allocator sits on it) |
| DVD | 12 | 34 | `DVDMgr*` 8 (these are game code in `dvdmgr.c`), `DVDConvertPathToEntrynum`, `DVDReadAsyncPrio` | Medium |
| CX/LZ decompression | 3 | 16 | `CXUncompressLZ` 7, `CXGetUncompressedSize` 7 | Needed for maps (small, we already have `nlzss_compress.py`/LZ10 knowledge) |
| TPL (textures) | 3 | 16 | `TPLGetGXTexObjFromPalette` 10, `TPLBind` 4 | Needed, small |
| NAND (saves) | 11 | 16 | `NANDInitBanner` 6, the `NAND*Async` family 1 each | Low for milestone 1 |
| KPAD | 8 | 8 | `KPADInit` and parameter setters | Low (stub them) |
| WPAD | 3 | 3 | `WPADControlMotor`, `WPADSetAutoSleepTime` | Low |
| DEMO / VI | 3 / 3 | 12 / 6 | `DEMOGetRenderModeObj` 10, `VIWaitForRetrace` 4 | Low (frame loop) |
| AX / DSP / AI | 2 | 4 | `AIRegisterDMACallback`, `AXQuit` | Low now, **large later** (see below) |
| SC (settings) | 1 | 2 | `SCGetAspectRatio` | Trivial |
| NW4R (lyt, snd, ut) | about 0 named | 3 | only assert macros | **Unknown**: nw4r code is C++ and sits in the unsplit gaps (section 9) |

Not visible in the numbers: audio (AX/NW4R snd) and the layout system (NW4R lyt, used for menus and fonts) are called mostly by code that is
not yet decompiled, so the real demand will grow as files are matched. The headers `spm-headers/include/nw4r/{snd.hpp,lyt/*,ut/*}` show the game
does use nw4r layout types.

## 2. How NSPB replaces each library

NSPB's override macro (`runtime/include/hle_stubs.h:65`) defines `func_<address>` and registers a "native" function **at a PowerPC address**. The
guest arguments reach it through a generated ABI bridge, and pointers are guest addresses that must be converted (`GuestToHostPtr`). The result is two
layers: a thin one that is reusable, and a wrapper that is tied to the emulated memory.

| Area | Where | Overrides (approx.) | Reusable as plain native functions? |
|---|---|---|---|
| GX | `runtime/src/hle/gx/*.cpp` (6,432 lines) | 149 | **Partly.** The back end is Aurora. The wrappers keep their own shadow state keyed by guest addresses (e.g. `gx_texture.cpp` builds host `GXTexObj`s keyed by the guest object address, `CreateHostTexObj(oa)`) and also decode display lists and the FIFO, which our C does not need. Reusable idea, not reusable code. |
| OS | `hle/os/*` | 101 | Threads, alarms, message queues, contexts are written for the **recompiled** code (fibers: `fiber_manager.h`). Our decompiled C calls the same API but we could use plain host threads or, simpler, run single-threaded. Needs rewriting, small. |
| DVD, NAND | `hle/storage/*` | 59 | Tied to guest memory and a disc image, `nand_isfs`. The disc side uses Aurora/`nod` (disc image reader). Adaptable. |
| Input | `hle/input/{pad,wpad,kpad}.cpp` | 24 | Tied to the guest structs (`KPADStatus` filled into guest memory). The **input mapping** (`input_bindings.cpp`, `virtual_remote.h`, mouse or right stick as the pointer) is host-side and reusable ideas; GPL, see section 7. |
| Audio | `hle/audio/*` (ax_dsp, ax_mix, ax_effects) | 18 | **Emulates the AX DSP**: the original AX/NW4R sound code keeps running and the DSP mixing is reimplemented. Very tied to guest memory and to running the original sound library. |
| Layout, fonts, MSL, matrix | not replaced | 0 | These run as recompiled original code (section 3). |

### Aurora in detail (`wiicompiled/aurora-main`, MIT)

- Yes: it takes **ordinary GX calls from native C**. Its headers `include/dolphin/gx/*.h` declare `GXBegin`, `GXSetVtxDesc`, `GXInitTexObj(GXTexObj*, const void* data, ...)`,
  `GXPosition3f32(f32,f32,f32)` and so on, with native pointers (`GXVert.h:31`, under `TARGET_PC`). It was written for source-level decompilation ports (its README
  lists several). It also has `PAD`, `DVD` (`aurora_dvd_open`), `CARD` (Dolphin `.gci`), SDL3 window and ImGui. Backends: WebGPU through Dawn (D3D12, Vulkan, Metal).
- Differences to handle with the game's headers (`include/dolphin/types.h`, `GXStruct.h`):
  - `GXTexObj` is **96 bytes on PC** (`u32 dummy[24]`) but 32 bytes on Wii; `GXTlutObj` 48 vs 12. Game structures that embed these (`TPL` descriptors, `gxsub`, window and effect objects) change size. Our `SIZE_ASSERT`s (224 in `spm-headers/include`) would fail, so the PC build either keeps the Wii-sized opaque struct in the game's headers and converts, or accepts different layouts. This is a design decision, not a blocker.
  - `GXSetArray` on PC takes `size` and an `le` flag; vertex arrays from the disc are big-endian, which Aurora handles with `le = false` (`lib/gx/shader.cpp`: "Vertex buffer is always big endian (for now)"). Texture data stays in Wii format (GX decodes it), which is what we want.
  - `types.h` uses `u32` = `uint32_t` on PC. Decompiled C compiled with our MWCC headers uses `unsigned long`; fine under GCC/Clang if the PC build includes its own types header.
- Aurora is built in C++ with Dawn; on a 32-bit PC target Dawn/WebGPU may not be available (see section 4 and 9).

## 3. What NSPB does not replace (the original code runs)

Everything outside the ~396 overrides is the original binary translated: all game code, **MSL libc, matrix code (`PS*`), MEM heaps, CX/LZ, TPL, NW4R lyt/snd/ut,
the OS thread scheduler glue not overridden, the Bluetooth stack (`bta_`, `btm_`, `GKI_`...)** and the AX library on top of the emulated DSP. A decomp port
must provide all of these itself, either from our decompiled C (only if matched, which is not so for the library tail: 3,310 functions, 808,900 B) or by
host replacements. This is the biggest scope difference.

## 4. Compatibility for native decompiled C

**Big-endian data.** The original reads maps, textures, models and messages as big-endian words straight from memory. Our C does the same. On a little-endian PC,
every field read from disc data needs a swap or the loader must swap in place once. Where the swap goes decides the effort:
- Header fields of containers (U8 archive, LZ10, TPL, map files `*.bin`) are few: swap at load.
- Game structs that are cast from raw buffers (e.g. `ac*`, `mapdrv` data, `msgdrv`, `animdrv`, `hitdrv`) are many: each needs a byte-order pass. NSPB avoids this entirely by swapping on every access.
- Our own `spm3ds-demo` (3DS is little-endian ARM) already does this for map, Mario and BGM in `spm3ds-demo/tools/convert_*.py`: converting to a native-endian format ahead of time is the working precedent.

**Pointers and 32-bit assumptions in the game design** (evidence):
- `spm-headers/decomp/evt_cmd.h`: `#define PTR(addr) ((s32)(addr))`. Event scripts (`EvtScriptCode` is `s32`) store addresses of data, user functions and other scripts as 32-bit integers. With 64-bit pointers this does not compile as a static initializer and truncates addresses at run time.
- `spm-headers/include/spm/evtmgr.h`: structures mix `s32 *` pointers and fixed offsets (`/* 0x150 */ s32 * uw`). 224 `SIZE_ASSERT`s fix the Wii layout.
- Code that reads `*(u32*)` where a pointer is stored, offsets such as `+ 0x150` and `memcpy` of whole structs. These are consistent only with 4-byte pointers.
- Only 5 `asm` occurrences and 15 files with PowerPC intrinsics/asm patterns in `src/` and `rel/` (counted with a loose pattern, so treat as an upper bound): small.

**32-bit PC build.** Recommended: compile with `-m32` (or build as a 32-bit target) so `sizeof(void*) == 4`, `s32` pointer casts work, struct layouts match the headers, and
we share a build with the 3DS (also 32-bit ARM, little-endian). Costs: Windows 32-bit toolchain and 32-bit GPU stack; Aurora/Dawn/SDL3 are normally built 64-bit and
may not exist for 32-bit Windows or Linux (not verified, see section 9). A pragmatic split is to keep **game code in a 32-bit process or module** and use a thin
platform layer, or to **build Aurora-compatible GX calls only on 64-bit** with a translation table (a "handle" layer: 32-bit game pointers in, host pointers out). If 32-bit
Aurora is not possible, the fallback is 64-bit with `PTR()` replaced by a handle table; much more invasive for the scripts (every `EvtScriptCode` array becomes
`intptr_t`, which changes script sizes and the interpreter).

Also note: ordering of stack-local struct copies and uninitialised variables matters on PC, and we compile with GCC/Clang rather than MWCC: floating-point behaviour
(paired singles in `PSMTX*`/`PSVEC*`, `f32` vs `f64` intermediate precision) can differ from the console. Behaviour parity cannot be assumed from byte-exact matches.

## 5. spm-nx (reference only)

Read as web pages only (no clone). Licence **GPL-3.0**; the README says the repository contains no game code or data, and credits "Switch port (spm-nx): Elad (Eladerino)" and "Original project
and PC port: JosiahG". It is a Switch homebrew (deko3d) port of **NSPB's recompilation**, so it separates platform code under a top-level `switch/` folder and a Linux launcher,
and it has **no decompiled game source**. Top-level: `Play`, `launcher`, `screenshots`, `switch`, `tests/self_updater`, `tools`, `wiicompiled`. The page did not show how input, Tippi's touch pointer, saves and files are
split; that would be in `switch/README.md` and its sources, not read. **Ask before cloning** it; I have not. Because it is GPL-3.0 and derived from NSPB/WiiCompiled, copying its code into our
project would make our code GPL-3.0 (section 7); reading it for ideas is fine.

## 6. Proposed phase 4 plan (rough effort, one person with AI help)

Effort figures are my guesses, not measured, in working days of focused work.

| Part | What | Effort |
|---|---|---|
| 4.0 Decisions | 32-bit vs 64-bit (spike below), who owns data (section 8), licence of the PC code (section 7). | 1-2 d |
| 4.1 Spike: Aurora in a tiny native app | Build Aurora, draw a textured triangle with `GXBegin/GXPosition3f32/GXTexCoord2f32`, 32-bit and 64-bit. Answers the 32-bit question. | 3-5 d |
| 4.2 Platform layer | A `platform/` folder: time (`OS*`), arena and `MEM*` heaps, MSL on the host libc, `PS*` maths (plain C), CX/LZ, TPL, file reading from an extracted disc folder (`DVD*` as host files), config, input to KPAD structs. | 10-15 d |
| 4.3 Data path | Get game data into C-visible form: loader plus byte-swap for disc files (U8, LZ10, TPL, maps); **and** a solution for the `.data/.rodata/.sdata` content (section 8). The latter is the biggest unknown. | 15-40 d |
| 4.4 Frame loop and main | `main`, `spmario`, `seqdrv`, `seq_logo`, `seq_title`; replace VI/DEMO; one frame on screen. | 5-10 d |
| 4.5 Fill the gaps | Every function still a stub in the files that milestone 1 runs through (section 6.1). Unmatched near-misses can be used as they are on PC (matching is not needed for a PC build: wip code that is functionally right will do), which is a major shortcut: **a PC build does not need exact matches, only correct behaviour.** | open-ended, 30+ d |
| 4.6 Audio, saves, Tippi pointer | AX/NW4R sound is not decompiled; replace with a host mixer or a streaming player. NAND saves to a host folder; pointer from mouse/stick (the NSPB pattern). | 15-30 d |

### 6.1 First milestone: title screen on PC

Needs (all from `notes/phase3-plan.md` and `remaining-work.md`; status on 2026-12-12):

- Decompiled files in play (exact status of each was not rechecked for this report): `seqdrv.c` (Matching), `evtmgr.c`, `evtmgr_cmd.c`, `filemgr.c`, `hitdrv.c` (Matching); `seq_logo.c` (NonMatching, huge `seq_logoDisp` 3,136 B deferred), `seq_title` (**no source row in the plan found**), `seq_game.c`, `spmario.c` (NonMatching, 5 fns), `dispdrv.c`, `framedrv.c`, `fadedrv.c`, `camdrv.c`, `mapdrv.c`, `fontmgr.c`, `msgdrv.c` (huge `msgAnalize` 6,800 B deferred), `romfont.c`, `windowdrv.c` (Antigravity), `dvdmgr.c`, `relmgr.c`, `main.c`, `memory`, `imgdrv.c`, `icondrv.c`, `wpadmgr.c` (huge `wpadMain` stub).
- **Too incomplete today:** `seq_load.c`, `seq_gameover.c`, `gxsub.c`, `fontmgr.c`, `framedrv.c` (NonStarted or mostly wip), `animdrv.c` (76 functions, NonStarted), `npcdrv.c` (NonStarted, not needed for the title), and every huge deferred function (96 in main.dol: 346,880 B), including those in the files above. 1,967 functions (696,908 B) in unsplit gaps and 3,310 library functions have no source. `relF` has 23 of 1,033 functions exact (the module is not needed for the title screen itself, but the title is a `seq`, and the `dan` module is a dungeon, so it should not be). *Which module holds the title screen was not verified.*
- Library replacements for milestone 1: GX (76 functions), `PS*` maths, MSL, `OS` time/arena, `MEM` heaps, `DVD` (read from folder), `CX`, `TPL`, `VI/DEMO` frame loop, `KPAD/WPAD` stubs, fonts (`romfont`, which uses GX directly). Audio can be silent. Saves can be skipped.
- Honest estimate: milestone 1 is blocked mainly by 4.3 (data) and 4.5 (stubs). With only matched or near-matched code, many calls land in stubs; they would need the **original** behaviour from somewhere. Two options: write the missing functions by hand (m2c drafts help), or run a **hybrid on PC**: translate the unmatched functions with NSPB's translator and link them next to our C (a very large integration: guest memory model vs native pointers).

## 7. Licences that would apply

| Component | Licence | Effect on us |
|---|---|---|
| `spm-decomp` (this repo) | CC0 1.0 (`spm-decomp/LICENSE`); `spm-headers/include` has its own `LICENSE.md` (not read) | No restriction on our code. Upstream headers: check before copying. |
| Aurora (`aurora-main/LICENSE`) | MIT (Copyright 2022 Luke Street) | Can be linked and shipped; keep the notice. Its dependencies (SDL3, Dawn, Dear ImGui, nod, ...) have their own licences. |
| NSPB / WiiCompiled `runtime/`, `translator/` | GPL-3.0 (`wiicompiled/LICENSE`) | Copying or linking any of its code makes the result GPL-3.0. Reading it for ideas does not. Our "do not copy" line should be kept unless we choose GPL. |
| spm-nx | GPL-3.0 (from its LICENSE) | Same as above; also derived from NSPB. |
| Game data, disc files, original binary | Nintendo's | Never committed or shipped (`CLAUDE.md` rule 4). A PC build must read the user's own dump. |
| Our own PC platform layer | Our choice | MIT/CC0 compatible with Aurora; the project stays clean of GPL if we write it ourselves. |

Not checked: Dawn, SDL3, ImGui, `nod` licences (all permissive as far as I recall, not verified here).

## 8. The data problem (not in the question, but it decides the plan)

`spm-decomp/config/EU0/splits.txt` splits `.rodata`, `.data`, `.sdata`, `.sdata2` as **data from the original binary** (70 section entries), and decompiled C
refers to it with externs such as `extern EvtScriptCode lbl_804e5280[]` (`spm-decomp/src/seq_logo.c:35`). Only 25 event scripts are written as `EVT_BEGIN` in C. So a
PC build from our C alone has **no data**: tables, strings, event scripts and TPLs must come from the user's own `main.dol` (or an `.o` produced from it). That is
allowed as a local, uncommitted step, but it fixes pointers at 32 bits and big-endian words (relocations in `.data` are 4-byte big-endian addresses), which again points to a
**32-bit build plus a one-time byte swap of the data image**, or to a converter that rewrites the data into native C arrays.

### 8.1 Big-endian data read straight from the original binary

Kinds of data our C reads without owning it (seen as `extern ... lbl_xxxxxxxx` in `src/*.c`, e.g. `seq_logo.c:35-37`; the list is from
the headers and a few sources, not from a full audit):

| Kind | Example | Why endianness matters | Pointers inside? |
|---|---|---|---|
| Event scripts (`EvtScriptCode[]`, `s32`) | `lbl_804e5280` | Every word is big-endian: opcodes, argument counts, variable IDs, floats stored as scaled ints. | **Yes**: `PTR()` words (data, user functions, other scripts) |
| Pointer tables | `const void * lbl_804285d0[][2]` | Each entry is a 4-byte big-endian address. | Yes, all of it |
| Struct arrays in `.data` | item, NPC, map and effect tables (`item_data`, `npcdrv`, `map_data` headers) | Mixed `s32/s16/f32/u8` fields; `u8`/`char` need no swap, wider fields do. Layout is fixed by the Wii ABI (padding, 4-byte alignment). | Often (name strings, callbacks) |
| Strings and message tables | names, file paths | Bytes need no swap, but the table of string addresses does. | Yes |
| Raw blobs | `holdSidewaysTpl` (TPL texture file) | Header words are big-endian; texel data must stay as is (GX decodes it). | No (offsets only) |
| Float constants (`.sdata2`) and jump tables (`.rodata`) | compiler pool, `switch` tables | Floats need a swap; jump tables are code addresses and are meaningless on PC (the compiler builds its own). | The jump tables, yes |

Disc files (maps, models, messages) are a separate case: they enter at run time, so they use the load-time option below.

### 8.2 Options

| Option | Idea | Pros | Cons | Rough effort (guess) |
|---|---|---|---|---|
| A. Convert at load time | Keep the image as is and swap in place once at start-up, using a table of (address, type, count) for each region. Run as a 32-bit build, so the `s32` pointers stay valid if the image is mapped at its original addresses. | Smallest code change; works for scripts and pointer tables; no data in our repository. | Needs a **type description per region** anyway (a word could be an int, float or pointer); wrong descriptions fail silently at run time. 32-bit mapping at fixed addresses is awkward on Windows. Struct arrays read as `u8`/`char` must be skipped. | 10-15 days for the tool and regions covering the title screen; then about 0.5-1 day per further system. |
| B. Convert at build time with typed descriptions | Describe each data symbol with a type (a small description language or the C struct itself), and a script writes native-endian arrays and relocated pointers from the user's own `main.dol`, producing a `.c`/`.o` that is never committed. | Pointers can be rewritten to real symbols, so 64-bit also works; mistakes appear at build time; the type descriptions are shared with option C. | The descriptions are the hard part **for struct tables** (padding and per-field widths must be reproduced). Event scripts do not need an opcode-aware walker (checked, see 8.3). | Revised 2026-12-12: about 12-25 days for the generator, scripts (about 3-5 days, mechanical) and the pointer and struct tables. The previous guess was 20-35 days and assumed a script walker. |
| C. Write the data as C | Extract each table into source (as upstream does for some scripts; we have 25 `EVT_BEGIN` scripts). | Cleanest end result, fully portable (also for the 3DS), data is reviewable. | The data comes from the user's disc, so **the C source would contain original game data and could not be committed** (`CLAUDE.md` rule 4); it would have to be generated locally anyway, which makes C a sub-case of B. Writing by hand is thousands of scripts. | Hand-written: not realistic (several hundred days). Generated: same as B. |

### 8.3 Event scripts can be converted mechanically (checked 2026-12-12)

Evidence:
- `spm-headers/decomp/evt_cmd.h`: `EVT_CMD(opcode, ...)` is `(argCount << 16) | opcode` followed by the arguments, and the argument count is computed as
  `sizeof((EvtScriptCode[]){...}) / sizeof(EvtScriptCode)`. `EVT_CMD_(opcode)` is a command with no arguments. `EvtScriptCode` is `s32` (`spm/evtmgr.h:45`).
  Every instruction macro I read in the header is built from `EVT_CMD`/`EVT_CMD_`, so **every argument is one 32-bit word**: variables (`UW`, `GSW`, `LW`, ...), integers,
  `FLOAT(x)` (a scaled integer, not an IEEE float), `PTR(x)`, labels and counts.
- `src/evtmgr.c:96-99` (`make_jump_table`): `cmd = *p & 0xffff; cmdn = *p >> 16; p++; ... p += cmdn;`. The interpreter itself steps through a script by the count in
  the first word, so a converter can do the same without knowing any opcode.
- Strings are not inline: `IF_STR_*` take pointers (`evtmgr_cmd.c:211-212`, `(char *) evtGetValue(...)`), and `evt_debug_name` takes a `char *` (`:2297`).
- Which words are pointers: the interpreter returns any value at or below `EVTDAT_ADDR_MAX` (-290,000,000, i.e. unsigned `0x80000000`-`0xEECB2D00`) unchanged as a raw
  address (`evtGetValue`, `evtmgr_cmd.c:2731`). In our own build output dtk already writes the pointer words it found as **symbols**: `build/EU0/asm/auto_07_804E5280_data.s`
  has 2,084 symbolic `.4byte <symbol>` words and 3 numeric `.4byte 0x8...` words in 6,794 lines (the 3 need a look). So relocations exist; they need not be guessed.
  (That file is one script data block, not all of them.)

So for scripts: **swap each 32-bit word, and replace each symbolic word by the address of that symbol in the new image.** No opcode table is needed. A converter only needs
to know where each script starts (the list of `EvtScriptCode` data symbols); `END_SCRIPT` ends it.

Commands whose argument is not a plain value (each is still one word, but what it refers to needs its own conversion or mapping):
- `evt_set_readf` (`evtmgr_cmd.c:1348`): the word is a pointer to an `f32` table (`readfAddr`); the table's floats are big-endian and must be swapped.
- `evt_set_ramf` and `evt_get_ramf` (`:1638`, `:1665`), and `evt_set_ram` and `evt_get_ram` (`s32 *`): the second word is a raw pointer to a game variable. Fine natively, but one that points at a global living in the data image must be relocated, and the target must be swapped like any other data.
- User-function commands (`USER_FUNC`): the first argument is a **function pointer**, which must map to the PC function. A function that is still a stub has no PC counterpart.
- Script-running commands (run child, exec and similar): the word points to another script: relocation only.
- The 3 numeric `0x8...` words, and any integer constant that falls in `0x80000000`-`0xEECB2D00` (a mask such as `0x80000000`): the interpreter treats these as addresses too, so a converter cannot tell them apart by value alone. Check each against the symbol list.
- Not read in full: `evtmgr_cmd.c` is about 2,900 lines and I looked only at the decode loop, `evtGetValue`, `check_float` and the handlers found by grep. A grep for `u8`/`u16`/`s16` casts found no handler that reads the script stream by bytes or halfwords, but I did not read every handler.

Hazard for a **32-bit PC build**: words from -290,000,000 up to about -20,000,000 (unsigned `0xEECB2D00`-`0xFECE0B00`) are decoded as variables or floats, so a host pointer in that range would be misread. Windows 32-bit user space stays below `0xC0000000`, so host pointers are outside it. A 64-bit build cannot store pointers in these words at all.

Recommendation (to be confirmed): start with **B restricted to a few tables plus the title-screen scripts**, using typed descriptions that also
serve as documentation, and use **A** for disc files. Treat C as the output format of B, never as a committed source.
Test by comparing converted output against the original bytes after a swap and against `dolphin_test.py` memory values where a hybrid
exists. Effort numbers are guesses for one person with AI help and have not been measured.

## 9. What I could not determine

- Whether Aurora (Dawn/WebGPU, SDL3) builds and runs as a **32-bit** target on Windows or Linux. Not tested; this is the first question the 4.1 spike answers.
- Which of the 1,595 unnamed `func_` callees are library code (OS/GX/MSL/nw4r) rather than game code; the true per-library counts are higher than in section 1. Needs the address ranges from the config (library units start at `0x80256728`).
- How many library functions NW4R lyt/snd will need: no named calls found, but the headers show use.
- Which file or module holds the title screen and whether `seq_title` has a source file: not found in `phase3-plan.md`; not checked against `splits.txt`.
- Whether the NSPB texture, vertex-array and FIFO paths work with plain native pointers at scale: I read the Aurora API and part of NSPB's wrapper, not the whole 6,432 lines.
- How spm-nx splits input, Tippi's pointer, saves and files: its `switch/` folder was not read, and I did not clone.
- Whether `-m32` toolchains and 32-bit gamepad/GPU stacks are practical on this Windows 11 machine; the effort numbers in section 6 are guesses without that.
- Behavioural parity: whether exact-at-100% functions that call into host replacements behave as on console (floating point, uninitialised locals). Only a test run on PC can show it.
