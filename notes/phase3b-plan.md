# Phase 3b plan (written 2026-12-12; nothing here has been started)

Phase 3 reached the end of its plan (`search.c` was the last row). Phase 3b has two tracks that run at the same time:
**A. relF** (priority) and **B. cleanup** (starts with the files the harness flagged). Numbers come from `remaining-work.md` (same date).
Effort figures are rough, from this phase's measured pace: about 2 minutes of unattended run per function (one subagent per batch,
including `land.py`), about 60-70% exact on the first pass, and about 3-5 hours of run per usage window on the Pro plan. Treat them as plus or minus 50%.

## 0. How both tracks run without building in the same folder (recommendation)

**Recommendation: a separate git worktree for the cleanup track, `spm-decomp-cleanup` on branch `cleanup/work`, like `spm-decomp-test`.** Do not alternate in one run.

Why:
1. Cleanup work is mostly hybrid builds and Dolphin runs. One hybrid test takes about 10-20 minutes and rewrites `configure.py` and `build/`.
   In one folder it would block relF matching for that whole time, and a failed hybrid would leave `spm-decomp` dirty (the coordinator's first check).
2. The two tracks rarely touch the same files: relF edits `rel/*.c`, `config/EU0/relF/*`, `configure.py` (new units); cleanup edits `src/*.c` of files that already exist.
   The only shared files are `configure.py`, `notes/` and `attempts.json`, handled by the rules below.
3. A separate folder makes a broken cleanup branch harmless: it never reaches master until the measured checks pass.

Why not alternate: it is simpler (one folder, no merging), but it halves the pace of the priority track and every cleanup test stalls relF behind a 10-20 minute emulator run.
Choose alternating only if the machine or the usage budget cannot carry two sessions at once.

Rules that make two tracks safe:
- **One folder per track.** relF: `spm-decomp` (master). Cleanup: `spm-decomp-cleanup`. Never run `build.py`, `finish.py` or `land.py` for one track in the other's folder.
- **Pushes only from `spm-decomp`**, through `safe_push.py`. Cleanup lands on master by cherry-picking its commits there at a checkpoint, when the relF coordinator is between batches
  (`land.py` accepts only "Decompile <name>" commits ahead of `origin/master`; cleanup commits are named "Cleanup <name>" and go through a small `land_cleanup.py`, to be written).
- **Separate state files.** Cleanup uses its own `notes/phase3b-queue/cleanup-attempts.json` and `cleanup-log.md`, so two writers never touch `attempts.json` or `phase3-log.md`.
  Both tracks commit `notes/` only after `git pull --rebase`; `resume.md` gets one section per track.
- **One emulator at a time.** A lock file `C:\Users\ender\SPM_harness\dolphin.lock` that `dolphin_test.py` creates and removes (to add). relF needs Dolphin rarely
  (every 5 finished files); cleanup uses it most. If the lock is held, the other waits; no one stops an emulator it did not start.
- **Tool setup first (about 1 hour):** `build.py`, `finish.py`, `land.py`, `hybrid.py` take their folder from the current directory or a `--root` option
  (`check_matches.py` already has `--root`). Check each before the first cleanup build.
- **Budget.** Two sessions together use the usage window about twice as fast. Cap cleanup at about a quarter of each window; relF gets the rest.

## 1. Track A: relF (priority)

### 1.1 What relF is
`relF.rel` is the game's single large module: 1,033 functions, `.text` 0x0 to 0x64000 (about 410 KB), `.rodata` of about 290 KB and `.data` of about 1.4 MB. Only `rel/dan.c`
(Pit of 100 Trials, `.text` 0x3C5B4-0x3E6D8) is split; the other 1,006 functions form one unit with 4 names (`_prolog`, `_epilog`, ...) and placeholder `func_80c...` names.
Its data holds the map scripts for many areas: about 480 `mac_*` string labels (Flipside, including `mac_02`, which the 3DS demo already uses),
24 `he1_*`, and `ls1-4`, `sp2/4`, `mi1/2/4`, `he2/4`, `mini*`, `spm*`. So relF is the "areas and minigames" code for the whole game, not one place.

### 1.2 How to find file boundaries (no decompiling needed)
Each source file the original authors compiled left its functions, its constants (`.rodata`), its tables (`.data`) and its variables (`.bss`) in the same order in every section.
So a file boundary is a place where **all sections can be cut at once without any label crossing the cut**. Evidence, strongest first:

1. **Data cuts (done as a probe on 2026-12-12).** Reading the generated asm (`build/EU0/relF/asm`), I linked each function to the data labels it uses (plus data tables that point to it) and looked for cut points no label crosses.
   Labels shared across many functions (common strings, shared floats) must be ignored or no cut exists. With "ignore a label used across more than 60 / 120 / 250 functions" there are
   154 / 78 / 37 candidate cut points. **That count was too optimistic.** The second probe (2026-12-12) also required that each cut can be made in `.rodata`, `.data` and `.bss` at once; only **4 cuts** pass with 0-1 shared labels (`relf-splits-proposal.md`). Applied as level A: 5 units, verified by checksums, pushed (`c83b739`). The middle of relF is two big linked blocks (704 and 219 functions) that data and calls cannot divide.
2. **Names and strings.** `evt_machi_*` (first block, 156 functions, about 29.6 KB at `0x0000-0x7460`) is Flipside's town code. `evt_dan_*` is `dan.c`.
   Map-name strings (`mac_*`, `he1_*`, `dokan_*`, `box_*`, `doa_*`) tie functions and tables to areas.
3. **Call graph.** A function called only from one group belongs to it; the main.dol functions a group calls (`evt`, `map`, `mario`, `hit`, `anim`, `npc`, `cam`) show what kind of code it is.
4. **Neighbour files.** The 24 huge relF functions (over 2,044 B) are probably the large event scripts; they mark a file's centre, not its edges.

Output: a table `notes/relf-splits-proposal.md` (one row per proposed file: name, `.text/.rodata/.data/.bss` range, function count, evidence). Names `relf_NN_<area>.c` until real ones are known.
Group proposal at the level that can be defended now (to be sharpened by step 1.2.1):

| Likely group | Where | Why |
|---|---|---|
| Flipside / `machi` | `.text 0x0000-0x7460` and later `mac_*` data | `evt_machi_set_elv_descs`, `mac_*` strings |
| Area scripts per chapter (`he1`, `he2`, `he4`, `ls1-4`, `sp2/4`, `mi1/2/4`) | middle of `.text` | map-name strings, `evt`/`map` calls |
| Map helpers and objects (`dokan`, `doa`, `box`, `tane`) | between the area blocks | these strings recur 10-60 times |
| `dan.c` (Pit of 100 Trials) | `.text 0x3C5B4-0x3E6D8` (already split) | `evt_dan_*` |
| Minigames (`mini*`, `minigame`, `spm*`) | later `.text` | string prefixes |
| `_prolog`, `_epilog`, `_unresolved` | `.text 0x50`, `0x4264`, last bytes | REL entry points |

### 1.3 Which files Chapter 1-1 and Flipside need (corrected 2026-12-12)
Tracing the `mac_*` and `he1_*` strings showed they are names inside `.data` tables spread over all of relF, not code blocks. The `he1_*` ones are door and pipe
destinations in Flipside's door tables (`doa1_l -> he1_01`). So Flipside's room code is the whole relF body, and Chapter 1-1 touches relF only through the shared
door, pipe and map helpers. There is no `he1` file to find. To know which relF functions the Flipside and Chapter 1-1 replays actually run, use a coverage trace from Dolphin
(needs your OK, because it means a Dolphin run with a profiling setting); until then, match relF in address order.

### 1.4 How to verify a split without changing bytes
1. Add the new units to `config/EU0/relF/splits.txt` only (no sources), regenerate with `configure.py` and build. Pass: `relF.rel: OK` and `main.dol: OK`, `.text`/`.rodata`/`.data` sizes unchanged.
   This is the same check `safe_push.py` already runs, so it can be the push gate.
2. A split is only a promise about contiguity; any contiguous cut passes step 1. The real proof of a boundary is later: when the first real C file in the group is linked
   and the checksum stays OK, the pools and tables of that file line up. So split in small steps (5-10 files), match one file in each group first, and move boundaries if its pools do not line up.
3. Extra checks for each cut: no function is cut in half; section alignment of the unit start (`.rodata`/`.data` align 8/32) is kept; symbols used across the cut are exported (dtk does this).

### 1.5 Work and effort
| Step | What | Effort |
|---|---|---|
| A1 | Sharpen the boundary probe (data cuts + call graph), write the proposal table | 1 window |
| A2 | Add splits in 5-10 file batches, build, check checksums, commit config | 1 window |
| A3 | Trace Flipside and Chapter 1-1 dependencies, mark must-match files | half a window |
| A4 | Match the must-match files first (about 250-350 functions) | about 10-12 hours of run, 2-3 windows |
| A5 | Match the rest: 1,006 functions (148 tiny, 265 small, 471 medium, 98 large; 24 huge deferred) | about 30-35 hours, 8-10 windows |
| A6 | Hybrid and Dolphin replays: one hybrid test for every 5 finished relF files; `check_values.py` does not cover relF yet, so extend it first | about 1 window plus 1 hour of tool work |

relF totals: about **12-15 usage windows**, or about 40-50 hours of unattended run. The tool work to extend `check_values.py` to relF is worth doing before A4 (about 2 hours),
because without it "exact" in relF means only the official percentage.

## 2. Track A2: unsplit main.dol regions (briefer)
| Gap | Functions | Reading | Plan |
|---|---|---|---|
| `0x80096D70-0x800D17C8`, between `eff_map_bubble.c` and `eff_score.c` | 545 | effect code (`eff*` neighbours) | split by the same data-cut method; likely 10-20 `eff_*.c` files |
| `0x801D25F4-0x8023697C`, between `npcdrv.c` and `wpadmgr.c` | 1,219 | no names; probably game code in one long run (NPC, items, UI?) | split with data cuts plus calls; the biggest job |
| `0x8024AD48-0x80255334`, between `evt_search.c` and `eff_cheri_shell.c` | 176 | unknown; next to runtime | check calls: SDK-style (OS, GX, math) means library |
| `0x80255838-0x802566B8` | 27 | **library** (`strlen`, `terminate`, `dthandler`...) | leave as library, name it as a Runtime/MSL unit |
| Tail from `0x80256728` | 3,310 | **library**: OS, GX, VI, MEM, Bluetooth (`bta_`, `btm_`, `GKI_`), USB, MSL; 2,237 already named | exclude; the 3DS port replaces it anyway |

Library tests: names from the SDK/MSL tables, no references to game data, calls only into other library functions, alignment of a 32-byte boundary at the start (MWCC library objects).
Verification is the same checksum build as for relF. Effort: probe and splits for the three game gaps about 2-3 windows; matching the roughly 1,940 functions about 60-70 hours (about 15-20 windows).
Unless the 3DS port needs these ranges earlier, they come after relF and after cleanup.

## 2b. The 16 split files with no source yet (276 functions, 108,676 B)
They are the `NonStarted` units in `configure.py`. They were not in the phase 3 plan for two different reasons (`phase3-plan.md`, "Exclusions"):

| Files | Functions | Reason | State on 2026-12-12 |
|---|---|---|---|
| `item_event_data.c` 60, `evt_shop.c` 54, `evt_frame.c` 16, `evt_img.c` 14, `evt_item.c` 13, `evt_case.c` 7, `evt_eff.c` 7, `evt_env.c` 7, `evt_fade.c` 6, `evt_ac.c` 3, `evt_bg.c` 3, `evt_offscreen.c` 3, `evt_seq.c` 3, `evt_ext.c` 2, `evt_paper.c` 2 (15 files, 200 functions) | 200 | **Antigravity's reserved files** (rows 28-42, marked ANTIGRAVITY on 2026-11-25) | Antigravity works them in `spm-decomp-ag` (branch `ag/work`, 337 commits not merged into master yet, uncommitted edits in `item_event_data.c` right now). Master still shows them as `NonStarted`, so part of the 200 may already be done there |
| `animdrv.c` | 76 | **Upstream conflict**: `upstream/animdrv-test` adds `src/animdrv.c` | untouched; decide whether to take upstream's file (never push to `upstream`) |

The other 77 unattempted functions of the 353 are stubs inside 36 files that were already started (largest: `npcdrv.c` 24 stubs including its huge ones, `evt_npc.c` 14, `pausewin.c` 10, `mario_status.c` 7, `cam_road.c` 5); most were left by the size rules or are huge, not by Antigravity.

Plan: (1) when you say "merge Antigravity's work", run the merge procedure in `CLAUDE.md`, then recount: the 200 will shrink by whatever Antigravity matched;
(2) `animdrv.c` (76 functions, 52 KB, mostly medium and large) is the one real new target; look at `upstream/animdrv-test` first (read-only) and take its stubs if they compile;
(3) these files stay out of the relF and cleanup tracks. Effort for `animdrv.c`: about 2.5 hours of run (1 window); for the 200 Antigravity functions, after merging: whatever is left, at the usual pace.

## 3. Track B: cleanup list
| Item | State and cause | First step | Effort |
|---|---|---|---|
| **Door and object code** (`evt_door`, `evt_mobj`, `mobjdrv`, `cam_road`) | Replay 1 passes only when every `evt_door` and `evt_mobj` near-miss stays original assembly: at least one near-miss changes behaviour (not bisected) | bisect by halves, one hybrid test per step (about 6-8 tests) | 1 window |
| **`spmario_snd.c`** | Its hybrid does not boot (replay 3 passes without it); 12 near-misses on `wip/`; the 71 exact functions are not the suspects | test the file with exact functions only, then add near-misses in halves; check the sound-data pointers | 1 window |
| **Duplicated-variable hybrids** (`offscreen`, `dispdrv`, `fadedrv` in replay 4; `imgdrv`, `icondrv` in replay 5) | The hybrid links the same variable twice (see `hybrid_check.py` DUP lines): an extern/static mismatch between the file's split and the C source | a DUP fix pass: for each DUP name decide which side owns it, fix in the sources or `splits.txt`, and rerun `hybrid_check.py` | 1 window |
| **`seq_load.c` and `seq_gameover.c`** | All functions exact (4 of 4, 3 of 3), but flipping to `Matching` failed both checksums; cause not investigated | build with the flip and compare section sizes and the first differing symbol; likely a data or `.sdata` order issue | 0.5 window |
| **Six files exact but not flipped** (`eff_spm_use`, `eff_map_water`, `mot_crouch`, `mot_slit`, `sptexture`, `eff_cheri_shell`) | All functions exact, still `NonMatching` | try the flip with the usual both-checksums rule; any that fails joins the seq_load investigation | 0.5 window |
| **Seven near-misses that replay 8 flagged** | `framedrv` (`func_800680a4`, `func_80068358`, `func_80068e60`, `func_800691c0`), `eff_sub` (`func_8005bf88`, `func_8005f82c`), `ac_pendulum_crane_timing` (`func_8001e5f0`): exact-only builds pass; the guilty one is unknown | bisect (3 tests); fix or drop | 0.5 window |
| **`shadowEntry`** (88.69%) | Wrong near-miss behaviour (replay 7) | rematch from the original with the harness open; also `shadowCharShadowInit` is inlined into `shadowInit` | 0.5-1 window |
| **Replays 5 and 4 leftovers** | `imgdrv`, `icondrv`, `offscreen`, `dispdrv`, `fadedrv` excluded until the DUP pass is done | part of the DUP pass | included above |
| **Cleanup retries** from `deferred.md` | near-misses at or above 98% with only register or order differences, and the 96 + 24 + 28 huge functions | later, after the harness items; no strongest-model retries during phase 3 | not planned here |

Order inside the cleanup track: (1) tool setup and the worktree, (2) `seq_load`/`seq_gameover` and the six unflipped files (cheap, finishes real files),
(3) bisects (door/object, framedrv/eff_sub/ac_pendulum), (4) `spmario_snd`, (5) DUP pass, (6) `shadowEntry`.
Cleanup totals: about **5-6 windows**, but only a quarter of each window while relF runs, so about 4-5 weeks of calendar time at the same pace as relF.

### 3b. Four stubborn exact files (added 2026-12-12; work through them after `acdrv.c` and `search.c`)
All four are exactly 100% but do not link even with data ranges, because the C defines different data from the original (`cleanup_diffdata.py`).
| File | What the original has that the C does not | What it needs |
|---|---|---|
| `mot_slit.c` | `.rodata` 152 B used only here; the C defines 8 B (a 144 B table is missing); `.sdata2` 88 B vs 84 B | define the 144 B table in the C (its address/values are in the original); then re-find `.data` (ambiguous) |
| `eff_spm_use.c` | `.rodata` 48 B vs 42 B compiled; `.sdata2` 24 B vs 20 B: single-byte variables | add the byte-sized variables the C lacks, or keep them in the gap as asm by splitting the range |
| `sptexture.c` | `.sdata` 8 B variable the C lacks; `.sbss` 16 B compiled vs 8 B | replace the C's `.sbss` variable by the original 8 B one and define the 8 B `.sdata` one |
| `mot_crouch.c` | `.sdata2` 56 B compiled but only 36 B are unique to this file | the other 20 B are constants shared with other units: needs those units' ranges split first, or the shared constants left in the gap |
Order on the cleanup list: `acdrv.c`, `search.c`, then these four.

## 4. Order of work and checkpoints
1. Replay 10 result recorded (see `dolphin-test-plan.md` section 25 once finished).
2. Set up the cleanup worktree and tool changes (1 hour); relF step A1.
3. Alternate by window: relF A1-A3 first, cleanup items 1-2 in the same period.
4. After each 5 finished relF files, one hybrid replay in the harness (relF has no `check_values` yet: extend it before A4).
5. Re-run the counting script once a month; update `remaining-work.md`.

## 5. Decisions needed from the user
- Confirm the separate worktree (recommended) or choose alternating.
- Confirm that the main.dol gaps wait until relF and the cleanup items are done.
- Confirm the usage split (relF about 75%, cleanup about 25%).
