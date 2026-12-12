# Dolphin test plan: play the game with our decompiled C linked in

Written 2026-12-03, investigation only. Nothing on `master` was changed for this; phase 3 was paused after
pausewin batch 43 (batch 44 `pluswinBgDisp` is next in the queue).

**Short answer:** the build has a `--non-matching` switch, but it swaps code **one whole file at a time**, and only for
files marked `Equivalent`. Almost all our files are partly finished (stubs, deferred huge functions), so linking one of
them as C today would leave functions missing and the link would fail. To mix our C with original code **function by
function** we need a small "hybrid unit" script (section 2). That is the main piece of work. Booting in Dolphin is easy
(section 4).

Note: a normal build of `master` gives a `main.dol` that is byte-for-byte the original (that is what the checksum
proves), so playing it in Dolphin shows nothing new. A test is only interesting once non-matching code is linked.

---

## 1. Does the build support a non-matching build?

Yes. `spm-decomp/configure.py` has `--non-matching` (line 126; help text "builds equivalent (but non-matching) or
modded objects"). How it works (from `configure.py` and `tools/project.py`):

- Every source file is one "unit" in `configure.py`, with a status:
  - `Matching` = always linked from our C.
  - `NonMatching` = **never** linked, not even with `--non-matching`. Our C is only compiled for scoring.
  - `Equivalent` = linked from our C **only** when you configure with `--non-matching` (line 305:
    `Equivalent = config.non_matching`). No file uses `Equivalent` today.
- For every unit the linker gets exactly **one** object file (`project.py` lines 1138-1170):
  our compiled C if the unit is linked, otherwise the original object that dtk cut out of the game
  (`build/EU0/obj/<file>.o`).
- With `--non-matching`, an assembly override is also possible: a file `asm/<file>.s` in the project replaces the unit
  (lines 1155-1163). `spm-decomp/asm/` does not exist today.
- With `--non-matching` the default build target is just "link" (line 1536), so it does not fail on the checksum.

So the switch works per file. To link pausewin.c as C you would change its line to `Object(Equivalent, "pausewin.c")`
(on a test branch, never on master) and run `python configure.py --non-matching`.

## 2. What happens to unfinished functions?

Today, if a partly finished file is linked as C:

| Kind of function | What is in our C file | Result if the whole file is linked as C |
|---|---|---|
| Stub (not done yet) | only a comment line `// NOT_DECOMPILED <name>` | function missing: link error (undefined symbol) |
| Deferred huge | same `// NOT_DECOMPILED` comment | same: missing |
| Only on a `wip/` branch | stub comment on master, code only on the branch | missing unless the branch's code is copied in |
| File data (tables, strings) | often not written yet (`// TODO: define here once the file's data is decompiled`) | missing or duplicated |

So **no, there is no automatic per-function fallback.** The whole file must be complete for the per-file switch to
work, and almost none of ours are.

**What it would take: a "hybrid unit" script.** The ingredients already exist:
dtk writes a re-assemblable disassembly of every original file to `build/EU0/asm/<file>.s` (2,116 files are there now,
including `pausewin.s`). For one file the script would:

1. Read our C file and list which functions are really written (not `// NOT_DECOMPILED`).
2. Copy `build/EU0/asm/<file>.s` and **delete** those functions from the copy. Everything else stays in assembly:
   stubs, deferred huge functions, and all of the file's data. That way the game keeps working where our C is missing.
3. Make the assembly copy's local names (file-static functions and data) global, so our C can call and read them.
4. Compile our C as usual. Its calls to unfinished functions and its references to file data then resolve to the
   assembly half.
5. Link **both** objects for that file. This needs a small change to `tools/project.py`, on the test branch only:
   today it links one object per unit.

Known risks: names starting with `@` (compiler-made labels and string pools) cannot be named from C. Code that refers to
them must be in the same half. A function that our C file has inlined or made `static` may clash. Wrong float constants
can hide behind a high score (seen once with `npcFinishFlipInstant`). Each new hybrid file must be play-tested.

A simpler first step that needs no script: for a file where **every** function is written in C (matching or near-miss)
and its data is defined, just mark it `Equivalent`. Few or none of our files qualify yet, so the hybrid script is the
real route.

## 3. Which wip near-misses to include, and how to assemble a test build

**Candidates.** In `notes/phase3-log.md` (latest row per function, branch present on origin) there are 230 non-exact
functions with code on `wip/`:

| Measured score | Count | Advice |
|---|---|---|
| 99.90-99.99% | 17 (10 of them in pausewin.c) | Include first. Usually string-pool/label shifts only: the code is almost certainly the same |
| 99.00-99.89% | 39 | Include after reading the log note. Register numbering or order only is fine; changed logic is not |
| 98.00-98.98% | 29 | Only if the log note says the difference is registers or ordering |
| below 98% | 136 | Leave out (likely wrong logic somewhere) |
| does not build | 9 | Leave out (e.g. `func_80191128`, `pausewinMsgBoxDisp`, and the npcdrv list in `resume.md`) |

A good first target is **pausewin.c** (the pause menu, easy to test by pressing pause). It has 30 exact functions on
master plus 10 at 99.90-99.99% on `wip/`.

**Assembling without touching master:**

1. Make a separate working copy so the phase 3 checkout and its `build/` are not disturbed:
   `git -C spm-decomp worktree add ../spm-decomp-test -b test/dolphin master`. It needs `orig/EU0` copied in locally
   (never committed) and the build tools. Configure downloads them; **ask first**, or copy them from `spm-decomp/build`.
2. Do not use cherry-pick or merge for wip branches. Each one changes the same `src/<file>.c`, so they would conflict.
   Instead, a script (like `to_wip.py`, which already finds a function by brace counting) takes the function body
   from `git show wip/<name>:src/<file>.c` and puts it where the `// NOT_DECOMPILED <name>` line is on
   `test/dolphin`. It also copies any header prototype the branch fixed. One commit per function, so a bad one can be
   reverted alone.
3. On `test/dolphin`: mark the chosen files `Equivalent`, add the hybrid step from section 2,
   `python configure.py --non-matching`, build.
4. `test/dolphin` stays local (or is pushed only if you say so). Master and the phase 3 rules are unaffected.

## 4. Booting in Dolphin without touching the original disc

Dolphin can boot an **extracted** Wii game: open the `sys/main.dol` inside an extracted folder, and Dolphin treats the
folder as the disc. Steps:

1. Make a **copy**: in Dolphin, right-click the game > Properties > Filesystem > right-click the disc > "Extract Entire
   Disc..." to a new folder **outside** the project, e.g. `C:\Users\ender\SPM_dolphin_test\`. (Dolphin's own extraction
   writes the extra files it needs, such as ticket/tmd/header. `spm-decomp/orig/EU0` only has `sys/` and `files/` and
   may not boot as it is.) The `.iso` is only read, never changed.
2. Copy the test build's `build/EU0/main.dol` over `sys\main.dol` **in that copy**.
3. `relF` is only needed if a changed file belongs to relF. On the disc it is `files/rel/relF.bin`, stored
   **compressed** (nlzss, see `config/EU0/config.yml`). The build writes an uncompressed `relF.rel`, so it would have to
   be compressed again first (not yet checked whether dtk v1.8.0 can compress). Start with files from `main.dol` only.
   pausewin is one of them (addresses 0x8018xxxx).
4. In Dolphin: File > Open > choose `SPM_dolphin_test\...\sys\main.dol`.
5. **Back up your save first.** The test build shares the game's save file (Tools > Export Wii Save, or copy Dolphin's
   `Wii\title\00010000\...` folder). A broken function could corrupt it.
6. Sanity check before testing our code: boot the copy with an unchanged `master` `main.dol` (identical to the
   original). If that works, the extract-and-boot path is proven, and any later crash comes from our code.

Never commit or upload anything in that folder, and never upload the built `main.dol`: it is game code.

## Effort estimate

| Step | Work | Estimate |
|---|---|---|
| A. Extract copy, boot unchanged `main.dol` in Dolphin | you, with guidance | 30-60 min |
| B. Test worktree + tools (download needs your OK) | one session, small | ~1 h |
| C. Hybrid-unit script + `project.py` tweak (test branch), working on pausewin.c | the real work; trial and error with symbol names | 1-2 sessions |
| D. Script to copy wip function bodies into the test branch | reuse `to_wip.py` brace logic | ~0.5 session |
| E. Build pausewin hybrid with the 10 best near-misses, play-test the pause menu | you + one session | ~1 session |
| F. Extend to more files / relF (needs nlzss compress) | per file, mostly automatic once C works | later |

Roughly **3-4 sessions** to see our pausewin.c C running in the game. Phase 3 can carry on in parallel, because all of
this lives on `test/dolphin` in a separate worktree.

## 5. First Dolphin result (2026-12-03) and diagnosis

**Reported by the user, hybrid pausewin build (all 63 C functions):** (a) launch warning "Invalid read from 0x00000000,
PC = 0x8018754c", game keeps running; (b) pause menu: cursor, arrows and sounds work, background and item list invisible;
(c) selecting an (invisible) item freezes the game. The sanity build had none of these.

**Where the crash is.** The hybrid layout differs from the original: our C functions are linked first, then the
original-assembly ones, so 0x8018754c is not `pluswinStatsDisp` here. `main.elf`'s symbols (`powerpc-eabi-nm`; the
build writes no .MAP) put it in **`pausewinDisp` + 0x674** (original assembly, not decompiled). The instructions are
`lwz r4, lbl_805ae930@sda21(r13)` then `lwz r0, 0(r4)`: the loop end `i < wp->num`, with `wp` read from the
**original** variable `lbl_805ae930`, which is NULL.

**Why it is NULL: the hybrid had two copies of pausewin's variables.** pausewin's data is not in its own split (it lives in
dtk's auto units). Our C defines its own `static PausewinWork * wp;` etc., so the C half and the assembly half each had a
variable. Boot order: the original `spmario` code calls `pausewinInit` (C) -> allocates **C's** `wp`; every frame
`pausewinMain` (C) registers `pausewinDisp` (assembly) with `dispEntry` -> it reads the **original** `wp` = NULL ->
warning on the first frame. `notes/tools/hybrid_check.py` found five such pairs:

| C variable | original (used by the assembly half) | effect |
|---|---|---|
| `wp` | `lbl_805ae930` (.sbss) | assembly Disp/Main functions see NULL: launch warning, nothing drawn by `pausewinDisp` |
| `pluswinWp` | `lbl_805ae0f0` (.sdata, **starts as `&lbl_805137b8`**) | C's copy is never assigned and stays NULL; the file also uses the original directly as `extern CardWork * lbl_805ae0f0` |
| `lbl_805ae934`, `lbl_805ae938` | same names (.sbss) | counters split between the halves |
| `cardMsgBuf` | `lbl_80513970` (.bss, 0x200) | card text written to one buffer, read from the other |

**This explains (b) as well:** the background and item list are pausewin entries drawn by the loop in `pausewinDisp`
(assembly). With `wp` NULL, Dolphin returns 0 for `wp->num`, so the loop draws nothing. The cursor, arrows and sounds come
from C functions (`pluswinCursorDisp`, `pausewinEntryDisp`, `pausewinUpdate`) that use C's `wp`, so they work.

**Two candidates for (c), the freeze on selecting an item:**
1. The same split: C functions such as `pluswinClose` work through C's NULL `pluswinWp`, the assembly menu
   functions through the real one.
2. A wrong constant in our C. In `pausewinUpdate`'s item-use path (case 0x28/0x29: save `gp->gameSpeed`, start the
   item's script, wait for it to end), C has `0.0f` where the original has **`1.0f`** (both loads of that constant). If
   the item script never ends at game speed 0, the menu waits forever. Builds 3 and 4 below tell the two apart.

**Wrong constants found (VALUE lines; the official % compares pool labels, not values, so it missed them):**
- `pausewinUpdate` (**exact 100% on master**): `0.0f` where the original has `1.0f`.
- `pluswinCursorDisp` (**exact 100% on master**): `static const Vec3 zero = {0, 0, 0}` is `{0, 0, 1.0f}` in the original.
- `pluswinCloseChapters` (near-miss): `22.0f, 24.0f` where the original has `25.0f, 30.0f`.

Master was not changed. Fix these when phase 3 resumes: two of them are on master as "exact".

**Data line-up (item 3).** The C object brings its own `.rodata` 0x127, `.data` 0x7c (switch table), `.bss` 0x200,
`.sbss` 0x10 and `.sdata2` 0x48 bytes. The original copies all stay in the auto units, so nothing is missing. Every
access goes through a relocation, so moving later data (e.g. `.sbss` +0x380) is harmless, and the link checks that small
data stays within reach. No ALIGN findings. The only harmful duplicates are the five writable variables above; duplicated
constants (strings, floats, pointer tables) match the original's values except the three VALUE lines.

**Fix in the tools.** `hybrid.py --share-data` turns each duplicated C variable into a reference to the original
(`extern` plus a `#define`, with a cast where the file already knows the original under another type). In these builds
`hybrid_check.py` then reports no DUP lines. Side effect: `pausewinEntry` is generated slightly differently
(extern vs static access: LAYOUT line), but has the same references.

**Builds to test** (all in `C:\Users\ender\SPM_N3DS_XL\spm-decomp-test\build\dolphin\<name>\main.dol`; each from its own
local branch `test/dolphin-...`):

| Build | C functions | Shared variables | Expected | What to check |
|---|---|---|---|---|
| `1-exact-only` | 53 exact (near-misses as asm) | no | same (a)(b)(c) as before | proves the near-misses are not the cause |
| `2-shared-data` | all 63 | yes | (a)(b) gone | launch warning, background, item list, item use; contains the 3 wrong constants |
| `3-shared-data-exact-only` | 53 exact | yes | (a)(b) gone | as 2; if using an item still freezes here, the `pausewinUpdate` 0.0/1.0 constant is the likely cause |
| `4-shared-data-exact-no-bad-consts` | 51 (also `pausewinUpdate`, `pluswinCursorDisp` as asm) | yes | like the sanity build | everything; `hybrid_check.py` finds no differences at all |

Halving builds (item 4) were not needed: the variable split explains (a) and (b) directly, and builds 3 and 4 separate the
two causes of (c). If 4 still misbehaves, halve its 51 C functions next with `hybrid.py --asm`.

Tools: `notes/tools/hybrid_check.py <file.c>` (DUP/VALUE/CALL/EXTERN/ALIGN/LAYOUT per C function; writes
`hybrid/<stem>.check.txt` and `.dups.txt`), `hybrid.py <file.c> [--asm f1,f2] [--share-data]`,
`test_build.py nonmatching --out <name>`. Lesson for every future hybrid file: **run hybrid_check, and build with
--share-data**.

## 6. Second Dolphin result (2026-12-03): every hybrid broke once the game proper started

**Reported:** 1 launch warning, then black screen when loading a save. 2 no warning, but when the start menu opened, a large
white box with purple bars at left and right, a humming sound, frozen. 3 and 4 no warning, but after choosing the save:
"GFX FIFO: Unknown Opcode (0x0a ...)", black screen. Build 4's C functions show no differences at all in the check,
so the cause had to be outside pausewin's C.

**Cause: the disc still had the original `relF.bin`.** `relF.rel` (most of the game, loaded from `files/rel/relF.bin`)
refers to main.dol's functions and data by **fixed address**. The hybrid main.dol keeps code addresses (pausewin's .text
is the same total size), but its **data moves**. Our C object brings its own constants, strings and tables, so every
later item in .rodata/.data/.sdata2/.sbss shifts (e.g. .sbss +0x380). The `relF.rel` built with each hybrid differs from
the original (sha1 `8a39...` vs `9b9b...`): the build re-links it against the new addresses, but only the main.dol had
been copied to the disc. The original relF then read the wrong variables, and drew from garbage (GX FIFO errors, white
box) as soon as it ran.

**Fix:** `test_build.py` now also writes `relF.bin` beside each `main.dol`. It is the rebuilt `relF.rel`, compressed by
`notes/tools/nlzss_compress.py` (new: LZ10, header 0x10 like the disc's file; dtk can only decompress). Each one is
checked by decompressing it with dtk and comparing it to `relF.rel` byte for byte. It is 952,800 bytes, against the disc's
927,026. Rule for every hybrid test: **always copy main.dol and relF.bin together.**

The sanity folder has a `relF.bin` too: same content as the original, just compressed by our tool. Booting sanity with it
first tests the compressor alone.

## 7. Third Dolphin result (2026-12-03): build 4 plays

Build 4 (main.dol + rebuilt relF.bin): one "GFX FIFO: Unknown Opcode" warning (0x17d04e56241) after loading the save.
After ignoring it the game runs, and the pause menus look correct and respond. Open question: does the same warning
appear with the unmodified extracted files (`main.dol.orig` + `relF.bin.orig`) and with `sanity` + its relF.bin? If so,
it is Dolphin/the game itself, not our build.

## 8. Baseline runs (2026-12-06)

**Reported:**
- Run 1, "original" files: startup warning, invisible menus, item use froze.
- Run 2, sanity + our relF.bin: GFX FIFO warning, menus visible, item use froze.
- Build 4: same as run 2.

**Reading:**
- **Run 1 was not the original game.** Its symptoms are exactly those of the first hybrid build. Most likely
  `main.dol.orig` was overwritten when the rename step was repeated on a later test, while the first hybrid was in place.
- **Sanity and build 4 behave identically.** Sanity's main.dol is byte-identical to the disc's (sha1 check), so build 4's C
  adds no new fault. The only thing the two share that the real game lacks is our compressed relF.bin, then 952,800 bytes
  against the disc's 927,026. A larger file means more of the game's tight memory used while relF loads: a likely cause
  of both the FIFO warning and the item freeze.

**Done:**
- `nlzss_compress.py` now uses optimal parsing: 922,210 bytes for the original relF, smaller than the disc's; round trip
  checked.
- Sanity and build 4 rebuilt with it.
- New folder `build/dolphin/original/`: the disc's exact `relF.bin` (copied from the user's ISO with `dtk vfs cp`) and
  `main.dol` = sanity (sha1 equal to the disc's). This is the true baseline.

Next test: original, then sanity, then 4.

## 9. Pause menu result (2026-12-07, with the data-value check)

All 63 C functions of the hybrid pausewin were compared by VALUE, not just labels.

| Symptom | Cause | Fix | Status |
|---|---|---|---|
| Launch warning, invisible background and item list | C and assembly halves each had their own copy of 5 variables (section 5) | `hybrid.py --share-data` | fixed, seen in build 4 |
| Black screen / GX FIFO errors after loading a save | disc kept the original `relF.bin` while main.dol's data moved (section 6) | `test_build.py` writes `relF.bin`; copy both | fixed, seen in build 4 |
| Wrong values in our C | `pausewinUpdate` 0.0f for 1.0f; `pluswinCursorDisp` {0,0,0} for {0,0,1}; `pluswinCloseChapters` 22, 24 for 25, 30 | write the original values (not done: master unchanged) | found; no other wrong value in pausewin |
| Item use freezes (sanity + our relF.bin, and build 4) | **not yet known.** Not our C: sanity has the original main.dol. The only difference then was our compressed relF.bin (952,800 bytes, since reduced to 922,210) | replay `original` against `sanity` with the harness | **open** |

## 10. Automated test harness (2026-12-07)

`notes/tools/dolphin_test.py` (usage at its top). Files are in `C:\Users\ender\SPM_harness\` (disc copy, test user folder,
runs): game data, never commit or upload. It samples map, game speed, Mario's position and the pause menu's fields every
300 game frames, saves a screenshot at each, collects warnings from Dolphin's log and reports a stuck frame counter.
Smoke-booted 2026-12-07: `original` and `sanity` (no input). Not yet tried: replaying a recording.

Replays start **from boot** with the save in the test folder. A save state would put the old build's code back in memory.

### Recording the input (you, once)
1. In PowerShell, in the project folder: `python -I notes/tools/dolphin_test.py record original`.
   A second Dolphin opens that uses only the test folder.
2. Controllers: set Wii Remote 1 to "Emulated Wii Remote", Configure, map the buttons, tick "Sideways Wii Remote".
3. Get a save into the test folder. It must be a **Europe** save (a USA save will not load), in Flipside with Chapter 1-1
   open and at least one usable item. From your normal Dolphin: right-click the game > Export Wii Save. In the test
   Dolphin: Tools > Import Wii Save. If you have no Europe save, play to that point in the test Dolphin and save in game.
4. Check the settings the script set, and leave them: Config > General "Enable Dual Core" off; Audio: DSP HLE;
   Advanced: custom clock (RTC) on, CPU clock override off.
5. **Press Stop so that no game is running** (recording while a game runs makes a save-state recording, which cannot
   be used). Then Movie > Start Recording Input, and only then File > Open the `main.dol` path the script printed.
6. Play 3-5 minutes, starting by loading the save: walk around Flipside, flip to 3D and back, talk to an NPC, open the
   pause menu and visit every tab, use an item, then enter Chapter 1-1. No save states while recording.
7. Movie > Stop Playing/Recording Input, then Movie > Export Recording, and save as
   `C:\Users\ender\SPM_harness\input\spm_test.dtm`. Close that Dolphin.
   Correct recording: no new `spm_test.dtm.sav` file beside it.
8. Do not save over the test folder's game save afterwards: the replay starts from it.

### Running it (Claude or you)
- Noise check first: `python -I notes/tools/dolphin_test.py run original original` (should report no differences).
- Then `... run original sanity`, then `... run original <test build>`.
- A test build needs `main.dol`, `relF.bin` and `main.elf` in one folder. Folders built before 2026-12-07 have no
  `main.elf`: rebuild them with `test_build.py` first.

## 11. First recording (2026-12-07): unusable, re-record
It was made from a save state (`.dtm.sav` beside it). Replayed on `original`, Dolphin did not load the state and the game
stuck at the wrist-strap screen (frame 196), twice. No replay comparison was possible, so whether the item freeze happens
in original, sanity or build 4 is still **unknown**. The harness refuses such recordings and calls a run with no samples
INVALID. Build 4 was rebuilt (identical files, now with `main.elf`) and boots.

The three wrong pausewin values are fixed: `pausewinUpdate`, `pluswinCursorDisp` on master (still 100%);
`pluswinCloseChapters` on `wip/pluswinCloseChapters-2` (99.99%, names only).

## 12. Second recording (2026-12-08): replays work, noise check not clean yet
Recorded from boot. First noise run: the harness timed samples by `gp->frameCounter`, which is restored from the save and
jumps (about 900 to 58,718), so samples bunched up and the replay was cut short. Fixed: the clock is now the SDK's
screen-refresh count (`lbl_805aed8c`). Second noise run: all memory values identical at all 27 samples; 6 screenshots
differ (same scene, grabbed a few refreshes apart: window capture is not tied to an exact frame). Per the user's rule,
sanity and build 4 were **not** run. In `original`, both item uses in the recording complete (no freeze).
Next: make screenshots frame-exact, or count them as advisory only; then run sanity and build 4.

## 13. Replays of sanity and build 4 (2026-12-08)
Judged by memory values, log and freeze detection; screenshots for viewing only.

| Run | Memory values | Freeze | Log |
|---|---|---|---|
| sanity | one difference: Mario x at refresh 2400, 1068.218 (original) vs 1065.966. Four other original runs also read 1065.966, so it is read timing | none, both item uses finish | same as original |
| build 4 | no differences at 27 samples | none, both item uses finish | **GFX FIFO Unknown Opcode errors** (about 724,000 lines, from 24 s to the end); original and sanity have none. Pause menu screenshot looks right |

- The old freeze may have come from the old 952,800-byte `relF.bin` (now 922,210, disc 927,026): sanity differs from the
  original only in that file and no longer freezes. Not proven: the old tests were also played by hand in another Dolphin
  setup. Proof would be a replay of sanity with a `relF.bin` made by the old compressor.
- Open: cause of build 4's graphics errors. Guess (untested): data that moved in the hybrid and is referred to by a fixed
  address somewhere.
- Later: frame dumping for frame-exact screenshots.

## 14. Harness in phase 3 (agreed 2026-12-08)
Exact functions compile to the original bytes, so a replay proves nothing extra about them. Replays test only the
non-matching C in hybrid builds, and only code the recording reaches.
- Every finished file (as now): `check_matches.py` (includes values). No replay.
- Every 5 finished files: add their near-misses to one hybrid build, replay it against `original`. Pass = same memory
  values (rerun once on a difference), no freeze, no new log errors. On failure, remove files by halves.
- Labels: "matched" (byte proof), "replayed" (ran and was reached by the recording), otherwise "untested".
- First fix build 4's errors: until then no hybrid build passes.
- Cost (replay time measured, the rest guessed): a replay pair is about 5 minutes and uses no allowance while running.
  A clean batch: 15-30 minutes, a few small steps. A batch whose hybrid fails to build or fails the replay: an hour or
  more and as much allowance as several matching batches (pausewin alone took several sessions).

## 15. Build 4's graphics errors fixed (2026-12-08)
Cause: the C object's data was not a multiple of 32 bytes, so later data moved by 0x78/0xF8 and about 2,200 items lost
their 32-byte alignment (needed by graphics data). Fix: `pad_object.py`, run by `test_build.py nonmatching` (pads each
section and its last symbol; the linker places data symbol by symbol). Replay `original` vs `4b-padded`: no differences
in memory values, log or freeze detection. Use `4b-padded`; the other old hybrid folders are unpadded.

## 16. Replay 1 (2026-12-08): evt_door, cam_road, evt_mobj, seq_game, seq_mapchange
- All 38 near-misses in C: **freeze** (screen refresh about 1355, invalid accesses inside file decompression).
  Control with no hybrid files: no differences, so the harness is not the cause.
- **Pass** (only the known mario.x/y jitter): all five files together with every evt_door and evt_mobj near-miss as
  original assembly. The cam_road (3), seq_game (4) and seq_mapchange (1) near-misses ran as C in that build.
- Cause the freeze: `func_800e1e38` (evt_door) and `mobj_blk_decideItem` (evt_mobj), each on its own; and, only
  together, `evt_door_get_map_door_desc`, `func_800e45c8`, `evt_door_add_map_door_desc_to_unk_mask`,
  `evt_door_enable_disable_map_door_desc`.
- Leaving only those six as assembly still freezes, so at least one more evt_door or evt_mobj near-miss is bad. Not
  searched further: treat all evt_door and evt_mobj near-misses as **suspect**.
- Labels: no near-miss is claimed "replayed", because whether the recording reaches each one was not checked.
- `func_800e4014` (evt_door) stayed assembly throughout: `hybrid_check` reports that the C calls `lbl_80415db0` where
  the original calls `evtSetValue`.
- The test branch is `test/dolphin-r1` (local only). A hybrid failure can come from the test import (hand-merged types
  and declarations) as well as from the wip code itself.
- Script lesson: a renamed-aside `hybrid/*.s.off` file must not overwrite a newly generated `.s`.

## 17. Replay 2 (2026-12-08): seq_logo, spmario, evt_nand, seq_load, seq_gameover
- Only `spmario.c` has near-misses (`wiiDvdCheckThread` 99.96, `spmarioInit` 98.69); both ran as C. **Pass** (rerun once;
  only the changing mario.x/y jitter, no freeze, no new log lines). Whether the recording reaches
  `wiiDvdCheckThread` was not checked, so it is not claimed "replayed"; `spmarioInit` runs at every boot.
- Test branch `test/dolphin-r2b` (local only), made by cherry-picking the two wip commits: simpler and more faithful
  than `wip_import.py`, which drops declarations. Use cherry-pick first next time.
- `hybrid.py` now drops the original jump tables of functions that are C.
- By hand in the test copy: `spmario`, `gp`, `_spmarioSystemLevel` declared extern (all functions are C, so
  `hybrid_check` could not map them and the link had them twice).

## 18. Replay 3 (2026-12-08): homebuttondrv, evt_snd, gxsub, seq_load_sub, spmario_snd
- All five: **crash at boot** (ISI exception, no samples).
- Without `spmario_snd.c`: **pass** (only the mario.x/y jitter). Near-misses that ran as C in that build:
  `homebuttonDumpEfb`, `evt_snd_get_bgm_wait_time`, `gxsubDrawQuadGradient`, `func_8017e320`. Reach not checked, so
  none is claimed "replayed".
- `spmario_snd.c` still crashes with its six imported near-misses as assembly, so the cause is in the rest of that
  hybrid: either the test setup (the file has its own static objects and a static constructor, which a hybrid can easily
  duplicate or lose) or something in its exact C that the byte check does not cover. **Not found**; its near-misses are
  **untested**. Linking this file later is the real proof.
- Six of its twelve near-misses were not imported (their wip commits declare the same things differently).
- Test branch `test/dolphin-r3b` (local only).

## 19. Replay 4 (2026-12-08): lightdrv, offscreen, dispdrv, envdrv, fadedrv
- All five together: **fail** (game state blank from frame 1500).
- One at a time: `offscreen` and `dispdrv` **freeze**, `fadedrv` goes blank from frame 1500; `lightdrv` and `envdrv`
  **pass**, also together (only the mario.x/y jitter).
- Likely cause (not proven by a further run): `hybrid_check.py` reports `DUP` variables in exactly the three failing
  files (2, 8 and 3 lines) and in neither passing one: our C makes its own copy of a variable the original assembly
  also uses (e.g. `offscreen` `wp`, `dispdrv` `pDispWork`/`dispScissors`, `fadedrv` `wp`). So these three are
  **untested**, not shown to be wrong.
- Near-misses that ran as C in the passing build: `lightGetNearObj`, `envMain`, `func_80064a68`. Reach not checked, so
  none is claimed "replayed".
- Not imported (declarations conflict, or no build): `lightInit`, `lightEntry`, `offscreenNameToId`, `func_8005bf08`,
  `func_800646d8`, `func_80063aa4`, `func_80064014`.
- Test branches `test/dolphin-r4*` (local only).

## 20. Replay 5 (2026-12-08): imgdrv, icondrv, eff_zunbaba, eff_spm_use, eff_cheri_shell
- All five: **freeze**, with invalid memory read/write warnings.
- One at a time: `imgdrv` and `icondrv` **freeze**; `eff_zunbaba`, `eff_spm_use`, `eff_cheri_shell` **pass**, also
  together (no differences).
- Same pattern as replay 4: `hybrid_check.py` shows `DUP` lines (2 each) in exactly the two failing files. So `imgdrv`
  and `icondrv` are **untested**.
- The three passing files held only exact functions as C. Reach not checked, so nothing is claimed "replayed".
- Near-misses left out (conflict or no build): `iconGetTexObj`, `iconEntry`, `iconEntry2D`, `func_800930d4`,
  `func_80075554`.
- Test branches `test/dolphin-r5*` (local only).

## 21. Replay 6 (2026-12-08): pass

Files: `eff_map_bubble`, `eff_map_water`, `eff_score`, `eff_spm_get`, `extdrv` (branch `test/dolphin-r62`, build `r6`).
Two runs: no freeze, no new log lines; only `mario.x`/`mario.y` jitter, at different frames each run.

- Near-misses in the build: `func_80094020`, `extLoadTexture`.
- Untested (cherry-pick conflict): `func_80096714`, `func_80096948`, `func_800d17c8`, `func_80093c34`.
- Untested (does not build in the hybrid): `func_80094274`.
- Whether the recording reaches these functions was not checked, so none is labelled "replayed".

## 22. Replay 7 (2026-12-09): one wrong near-miss found

Files: `bgdrv`, `eff_pure_heart`, `eff_spm_recovery`, `effdrv`, `shadowdrv`.
First run (branch `test/dolphin-r72`, all 5 files): FROZEN at frame counter 58851, plus "Invalid write/read" log lines. Run per file:

- `bgdrv` (with near-misses `bgMain`, `func_8004e608`), `eff_pure_heart`, `eff_spm_recovery` (with `func_8009192c`, `func_80092674`),
  `effdrv` (with `func_80061eb8`): each alone pass, and the four together pass (only `mario.x`/`mario.y` jitter).
- `shadowdrv`: exact functions only pass with no differences; with `shadowGetDepthShadowColor` alone pass; with `depthShadowEnd`
  alone pass (jitter only); with **`shadowEntry` (88.69%) alone: FROZEN + invalid memory access**. So that near-miss is wrong
  in a way the % hides; it stays on `wip/shadowEntry` and must be fixed before it can go anywhere.
- Not tested (cherry-pick conflict or no build): 16 other near-misses of these files.
- Not tested together: the four passing files plus the two passing `shadowdrv` near-misses.
- Whether the recording reaches these functions was not checked, so none is labelled "replayed".

## 23. Replay 8 (2026-12-12): framedrv, eff_sub, ac_pendulum_crane_timing, ac_timing_hold, ac_crane_timing
- Build `test/dolphin-r86` with 10 of 28 near-misses (the rest: cherry-pick conflict or no build): **failed**
  (mario and pause values 0 from frame 1500 = game stopped).
- Alone with near-misses: `ac_timing_hold` and `ac_crane_timing` pass (also together); `framedrv` FROZEN,
  `eff_sub` values 0, `ac_pendulum_crane_timing` shifted mario x/z at frame 7200.
- The same three files with exact functions only (no near-misses), together: pass (mario x/y jitter only). `framedrv`
  alone showed an x/z difference at frame 7200; the rerun showed other jitter only, so pass.
- So the exact functions of all five files pass. The failing builds contained these near-misses, which are
  **suspect, not isolated**: framedrv `func_800680a4`, `func_80068358`, `func_80068e60`, `func_800691c0`; eff_sub `func_8005bf88`,
  `func_8005f82c`; ac_pendulum_crane_timing `func_8001e5f0`. Passing together: `func_80024e00`, `func_80022590`, `func_80022994`.
- Not tested: the 18 near-misses left out. Nothing is labelled "replayed".

## 24. Replay 9 (2026-12-12): evt_search, ac_shake_timing, ac_timing_button, ac_signal_timing, ac_shake
- Build `test/dolphin-r91` (first attempt) with 6 near-misses: evt_search `func_8024a7c4`; ac_timing_button `func_800244e8`,
  `func_80024b10`; ac_signal_timing `func_80022b34`; ac_shake `func_80240884`, `func_802412d0`.
  (`ac_shake_timing` has no near-miss of 85% or more.)
- **Pass: NO DIFFERENCES** in memory values, log or freeze detection. hybrid_check clean (0 DUP lines).
- Not tested: near-misses below 85% and any left out. Whether the recording reaches these functions was not checked,
  so none is labelled "replayed".

## 25. Replay 10 (2026-12-12): ac_target_row, acdrv, ac_scissor, search, FAILED

Files finished since replay 9: `ac_target_row.c`, `acdrv.c`, `ac_scissor.c`, `search.c` (#113-#116).
- `search.c` cannot be hybridised even without near-misses: `mwldeppc` linker error ("Errors caused tool to abort"). Left out; goes on the cleanup list.
- The other three built (`hybrid_check` 0 DUP lines each). The replay showed new log lines (10 invalid writes, 43,806 invalid reads in `MMU.cpp`); a rerun gave the same.
- Isolation (each file alone, same near-misses): `ac_target_row` passes, `ac_scissor` passes, together they pass with 0 differences. **`acdrv` alone FAILS** with the same invalid reads/writes,
  and its hybrid contains **no near-misses**, so one of its exact functions, or the hybrid's data handling for that file, is wrong.
- Labels: matched = byte proof only; `ac_target_row`, `ac_scissor` and their near-misses `func_800237b0`, `func_8001e69c`, `func_80021570` = ran in a replay without differences, not checked that the recording reached them (untested for reach).
- Cleanup list: bisect `acdrv` (exact functions by halves; also check whether the file's data is defined twice), and find the `search.c` hybrid link error.
