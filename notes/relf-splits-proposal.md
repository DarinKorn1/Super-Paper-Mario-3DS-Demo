# relF split proposal (2026-12-12)

Result of the boundary probe on `build/EU0/relF/asm`. Method: for every possible cut between two functions, count the data labels (`.rodata`, `.data`, `.bss`)
that are used on **both** sides (a "violation": a label shared across the cut cannot belong to two files). A real file boundary has 0 violations; each extra
violation is evidence against. Data tables that point to a function were left out, because tables can point across files.

**Level A is applied and verified** (commit `c83b739` on master: `safe_push.py` built it, `main.dol` OK and `relF.rel` OK, pushed). Splitting did not change the built bytes.
Levels B and C are proposals only: they add cuts that have 2-5 violations, so each is a guess that the first matched function in it must confirm.

## What the probe found (read this first)
- Only **4 cuts** in the whole 1,006-function body have 0 or 1 violation. They only peel off small pieces at the start and end.
- The middle is two **big, tightly linked blocks**: `0x3A0C` to `0x3C5B4` (704 functions, 232 KB) and `0x3E748` to `0x63108` (219 functions, 150 KB). 78 data labels are used both before and after `dan.c`, so these two blocks share most of their data;
  that is odd for two separate files and hints that they are one group of files that were linked with `dan.c` in the middle, or that the tables are shared.
  Inside them even cuts with up to 12 violations plus no short-range call crossing give only 21 and 6 candidates.
- So with data and call evidence alone, relF's code is **a few very large files**, or many files that share most of their tables. Finer cuts need evidence from matching (below), not from more probing.
- **Flipside and Chapter 1:** the `mac_*` strings (918 labels, about 480 are room and object names) and the `he1_*` strings (24 labels) are not code blocks:
  they sit in `.data` tables spread over the whole 1.4 MB (the `he1_*` ones are door and pipe destinations inside Flipside's door tables such as `doa1_l -> he1_01`).
  There is **no separate `he1` code block** in relF. Chapter 1-1 uses relF only through the shared door, pipe and map helpers that Flipside also uses.
  The Flipside room code is the whole relF body, not one slice of it.

## How to split further (in order of reliability)
1. **Match one function from each end of a big block**, then try to compile its neighbours with it in one file: if a function needs a constant or table that lives outside the file, move the boundary.
2. **Names:** `evt_machi_*` (Flipside town scripts) near the start; name more groups as functions get matched (`evt_*` names come from the main.dol symbols they call).
3. **Static helper pairs:** a function called by exactly one other function in short range usually sits in the same file; group them first.
4. After each file is matched and linked, re-run the counts.

| Level | Violations allowed per cut | Cuts | Units |
|---|---|---|---|
| A (applied) | 1 | 4 | 5 |
| B | 3 | 15 | 16 |
| C | 5 | 26 | 27 |

### Level A: units (applied 2026-12-12)

| Unit | .text | Functions | Bytes | .rodata | .data | Violations at its start |
|---|---|---|---|---|---|---|
| relf_00 | 0x0-0x2e0 | 5 | 736 | 0x0-0xfd0 | 0x0-0x2de0 | - |
| relf_01 | 0x2e0-0x2ee0 | 53 | 11,264 | 0xfd0-0x35f8 | 0x2de0-0x18ca0 | 0 |
| relf_02 | 0x2ee0-0x3c5b4 | 715 | 235,220 | 0x35f8-0x45e00 | 0x18ca0-0x15ad78 | 1 |
| relf_03 | 0x3e748-0x63f68 | 230 | 153,632 | 0x46b18-0x4b5a8 | 0x1606d8-0x16c408 | 78 |
| relf_04 | 0x63f68-0x641dc | 3 | 628 | 0x4b5a8-0x4b68c | - | 0 |

### Level B: units (proposal, not applied)

| Unit | .text | Functions | Bytes | .rodata | .data | Violations at its start |
|---|---|---|---|---|---|---|
| relf_00 | 0x0-0x2e0 | 5 | 736 | 0x0-0xfd0 | 0x0-0x2de0 | - |
| relf_01 | 0x2e0-0x4d8 | 6 | 504 | - | 0x2de0-0x9080 | 0 |
| relf_02 | 0x4d8-0x1a14 | 23 | 5,436 | 0xfd0-0x27f8 | 0x9080-0x18ca0 | 2 |
| relf_03 | 0x1a14-0x1c34 | 3 | 544 | - | - | 3 |
| relf_04 | 0x1c34-0x1e58 | 3 | 548 | - | - | 3 |
| relf_05 | 0x1e58-0x2a10 | 9 | 3,000 | 0x27f8-0x35f8 | - | 3 |
| relf_06 | 0x2a10-0x2bb8 | 3 | 424 | - | - | 3 |
| relf_07 | 0x2bb8-0x2dc0 | 3 | 520 | - | - | 3 |
| relf_08 | 0x2dc0-0x2ee0 | 3 | 288 | - | - | 3 |
| relf_09 | 0x2ee0-0x36c0 | 6 | 2,016 | 0x35f8-0x42a8 | 0x18ca0-0x1c4e0 | 1 |
| relf_10 | 0x36c0-0x3a0c | 5 | 844 | 0x42a8-0x4480 | - | 3 |
| relf_11 | 0x3a0c-0x3c5b4 | 704 | 232,360 | 0x4480-0x45e00 | 0x1c4e0-0x15ad78 | 3 |
| relf_12 | 0x3e748-0x63108 | 219 | 149,952 | 0x46b18-0x4aff0 | 0x1606d8-0x16b820 | 78 |
| relf_13 | 0x63108-0x6384c | 8 | 1,860 | 0x4aff0-0x4b228 | - | 3 |
| relf_14 | 0x6384c-0x63f68 | 3 | 1,820 | 0x4b228-0x4b5a8 | 0x16b820-0x16c408 | 2 |
| relf_15 | 0x63f68-0x641dc | 3 | 628 | 0x4b5a8-0x4b68c | - | 0 |
