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
