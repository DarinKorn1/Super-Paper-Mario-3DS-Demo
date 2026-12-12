# Remaining work: functions not yet decompiled (EU0)

Counted on 2026-12-12 (after `search.c`, file #116) from `spm-decomp` master, the EU0 config and the `wip/` branches: read-only, nothing built.
The previous count (2026-11-12) is replaced. Scope: `main.dol` and `relF`; library code is shown separately.
Counting script: scratchpad `count10.py` (not kept in the repo); the rules are listed under "How it was counted".

Size classes are the project's matching classes: **tiny** up to 64 B, **small** 65-128, **medium** 129-640, **large** 641-2,044, **huge** over 2,044
(huge are deferred, see `deferred.md`).

## main.dol (9,183 functions in `.text`)

| Category | tiny | small | medium | large | huge | Functions | Bytes |
|---|---|---|---|---|---|---|---|
| Done: file linked as Matching | 120 | 116 | 129 | 27 | 1 | 393 | 80,968 |
| Done: exact function in a NonMatching file | 654 | 537 | 899 | 165 | 4 | 2,259 | 492,424 |
| **Near-miss on a `wip/` branch** (stub on master) | 24 | 42 | 393 | 301 | 24 | 784 | 573,384 |
| **Deferred huge** (stub, no `wip/` branch) | 0 | 0 | 0 | 0 | 96 | 96 | 346,880 |
| **Not attempted yet**, inside a started file | 20 | 18 | 21 | 18 | 0 | 77 | 29,000 |
| **Split file with no source yet** (16 `NonStarted` files) | 32 | 58 | 143 | 35 | 8 | 276 | 108,676 |
| **Unsplit gaps** (no file boundaries yet, inside the game range) | 396 | 298 | 989 | 256 | 28 | 1,967 | 696,908 |
| Tail after the last split (OS, GX, Bluetooth, MSL: library) | 1,046 | 581 | 1,451 | 200 | 32 | 3,310 | 808,900 |
| Library split units (Runtime, DEMOInit) | 3 | 0 | 4 | 0 | 0 | 7 | 1,560 |

Files: 16 `Matching`, 105 `NonMatching`, 16 `NonStarted` (137 game files, not counting library units).

## relF (1,033 functions; one game module, `relF.rel`)

| Category | tiny | small | medium | large | huge | Functions | Bytes |
|---|---|---|---|---|---|---|---|
| Done: exact function (`rel/dan.c`) | 4 | 6 | 8 | 5 | 0 | 23 | 7,948 |
| Not attempted yet in `dan.c` (2 left as stubs) | 0 | 1 | 1 | 0 | 0 | 2 | 536 |
| **Unsplit** (everything except `dan.c`) | 148 | 265 | 471 | 98 | 24 | 1,006 | 401,480 |
| Library split units (Runtime) | 1 | 1 | 0 | 0 | 0 | 2 | 112 |

Of the 23 in `dan.c`, 7 are not exact (upstream code, not ours); they were left as upstream had them.

## What is open, in one place

| Bucket | Functions | Bytes | Note |
|---|---|---|---|
| Near-misses (`wip/`) | 784 | 573,384 | 99% and above are mostly register-number differences; the rest are the cleanup retries in `deferred.md`. 843 `wip/` branches exist in total (some older, for functions since matched). |
| Deferred huge, split files | 96 | 346,880 | 24 more huge ones in relF, 28 in the unsplit main.dol gaps. |
| Not attempted, split files | 353 | 137,676 | 77 inside started files, 276 in the 16 `NonStarted` files (`item_event_data.c` 60, `animdrv.c` 76, `evt_shop.c` 54, `evt_frame.c` 16, ...). |
| relF, unsplit | 1,006 | 401,480 | needs file boundaries first (see `phase3b-plan.md`). |
| main.dol, unsplit gaps | 1,967 | 696,908 | needs file boundaries first; one gap is library (below). |

## main.dol unsplit gaps

| Gap | Between | Functions | Bytes | Named | Reading |
|---|---|---|---|---|---|
| `0x80096D70-0x800D17C8` | `eff_map_bubble.c` and `eff_score.c` | 545 | 240,216 | 2 | game code (effects); two names are `effSpmConfetti`, `effSmallStar` |
| `0x801D25F4-0x8023697C` | `npcdrv.c` and `wpadmgr.c` | 1,219 | 410,504 | 0 | probably game code; the biggest block |
| `0x8024AD48-0x80255334` | `evt_search.c` and `eff_cheri_shell.c` | 176 | 42,476 | 0 | unknown; sits next to the runtime code |
| `0x80255838-0x802566B8` | `eff_cheri_shell.c` and the first Runtime unit | 27 | 3,712 | 27 | **library**: `strlen`, `terminate`, `unexpected`, `dthandler`...; fully named |

The tail after `0x80256728` (3,310 functions, 808,900 B) is library: 2,237 of its functions are already named by the
config (`bta_`, `btm_`, `btsnd_`, `GKI_`, `RFCOMM_`, `ISFS_`...), and only about 1,070 have placeholder names.

## How it was counted

1. Functions are the `type:function` symbols in `.text` of `config/EU0/symbols.txt` and `config/EU0/relF/symbols.txt`, with their sizes.
2. Each function is placed in a split unit by address (`splits.txt`). `Matching` file: done. `NonStarted` (no source): not attempted.
   `NonMatching` file: the source marks stubs with `// NOT_DECOMPILED name`; a function without that mark is done (exact on master).
3. A stub whose name has a `wip/<name>` branch is a near-miss; a stub over 2,044 B with no branch is a deferred huge one;
   any other stub is not attempted yet.
4. relF source lives in `rel/dan.c`; everything outside `dan.c` is unsplit.
5. Library = a unit under `Runtime.PPCEABI.H/` or `DEMOInit.c`, the tail after the last split, and the 27-function gap above.

## Caveats

- "Done" means exact on master (100% and values checked); near-misses are not counted as done.
- Near-misses from before phase 3 are included because their stubs are on master with a `wip/` branch; some branches belong to functions
  that are exact now, so 784 may be a few too high.
- The unsplit totals changed by 0 since 2026-11-12 (1,967 and 1,006): nothing in those ranges has been split yet.
- The game-versus-library reading of the gaps is by symbol names and neighbours only.
