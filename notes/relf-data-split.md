# relF units: data in asm-only objects, code unit `Matching` (pilot relf_00, 2026-12-22)

**Why.** A `Matching` unit is linked from our C object *instead of* the original asm object. If the unit's split also owns
`.rodata`/`.data`, that data disappears from the link (`Failed to find symbol ...`) unless it is written as C. Event scripts
and tables are game data, so that is not allowed (CLAUDE.md rule 10). Fix: the data stays in asm, in objects of its own.

**Steps per unit `relf_NN.c`** (done for `relf_00`; branch from `origin/master`):
1. `config/EU0/relF/splits.txt`: cut the unit's block down to the `.text` line (and `.bss`/`.sdata*` only if the C code defines
   them). Delete its `.rodata` and `.data` lines. dtk makes the uncovered ranges `auto_NN_<addr>_rodata`/`_data` asm objects
   and links them in address order, so the layout does not change.
2. `rel/relf_NN.c`: **no data may be defined in C.** Replace every `static const` table, string pool and `lbl_xxxxxxxx[] = {...}`
   definition by `extern <type> lbl_xxxxxxxx[];` (the names are in `config/EU0/relF/symbols.txt`). Use `extern const f32`
   for float tables: plain `extern f32` changed the load schedule in `func_80c458fc` (91.67%), `const` gave 100% again.
   Format strings and identifiers the code uses are read from the original pool the same way (`lbl_80caa18c + 8`), not
   re-defined.
3. `configure.py`: `Object(NonMatching, "relf_NN.c")` -> `Object(Matching, ...)`, only if every function in the unit is
   exactly 100% (`check_matches.py --unit relf_NN`, `check_values.py --unit relf_NN.c`).
4. `python -I notes/tools/build.py --wii-check --root spm-decomp-nw4r`: both checksums must be OK. Then
   `safe_push.py --root spm-decomp-merge --merge <branch> --unit relf_NN.c` (it also refuses if an exact function on master
   stops being exact).

**Not yet possible** for units with functions below 100% (they stay `NonMatching`); relf_02 and relf_03 are far from it.
A unit's C must also not *create* data: a compiler-made `.rodata`/`.sdata2` (float literals, string literals, jump tables)
is a second copy of data the asm already holds, so such functions have to read the original labels through `extern` too.

## For the 3DS build (session D)
The same layout is what a native build needs: the relF data is never in git, and each piece sits at a known place.
- Source of the bytes: the user's own `relF.rel` from their disc, read at build time (like `convert_room.py` and the other
  `spm3ds-demo/tools` converters do for their files). The data sections are `.rodata` at 0..0x4B68C and `.data` from the splits
  (`config/EU0/relF/splits.txt` gives each unit's range; `symbols.txt` gives every object's name, address, size and
  `type:`/`data:` hint such as `data:string` or `data:float`).
- The rel's relocation table has to be applied when converting: event scripts and tables hold pointers (functions, strings,
  other tables) that are stored as relocations against module offsets, not as final addresses.
- Event scripts: convert by their command layout (the `evt` opcode set in `spm-headers/include/spm/evtmgr_cmd.h`); tables:
  by struct (the `Relf00...`-style structs in `rel/relf_NN.c`, or the symbol size / element size).
- So yes: the extractor can take each unit's data from the user's relF.rel, convert it, and keep it out of git; the per-unit
  asm-only data objects here are the list of what it has to cover, unit by unit, and the checksum of the data objects is the
  check that the converter read the right bytes.

## relf_03 `_prolog` is a table, not logic (2026-12-22, session A)

`_prolog` (symbol size 16,916 B = 4,229 instructions) is all code, but there is no logic in it. Measured from the original assembly:
- a 4-instruction constructor loop over `_ctors` (the standard rel prologue), then
- **468 identical blocks**, 9 instructions each: `p = mapDataPtr(name)` where `name` = `lbl_80cf0600 + 7*i` (a 3,280-byte rodata pool of 468 seven-byte names), `if (p != 0) p->initScript = &<data label>;` (field 0x18 of `MapData`, "In rel, linked by prolog function" in `map_data.h`), and the 4-instruction epilogue. No branches other than the null check, no loops, no other calls, no arithmetic.
- 446 distinct targets (some maps share a script): the init event scripts of the maps, 442 anonymous `.data` labels (`lbl_80e4a688` ... ) and 4 named scripts, the `dan_*_init_evt` ones (`dan_enemy_room_init_evt` x8, `dan_chest_room_init_evt` x8, `dan_30_init_evt`, `dan_70_init_evt`).
So the function is a (map name -> init script) table written as code. The scripts themselves are event data (relf_03 `.data`, 48,432 B), the same kind of game data as in the other relF units.

**Way to a correct map table on the 3DS: extractor, not decompile.** Reasons: (1) on the 3DS the pointers must point at the *converted* scripts, not at original-layout PPC data, so a matched `_prolog` (which stores `&lbl_...` of the original data) is not usable as is; (2) the table is mechanical, so an extractor that reads the user's own `relF.rel` at build time gets it exactly: walk `_prolog`'s fixed 9-word blocks, apply the relocations of the `lis`/`addi` pairs (name = rodata offset, script = data offset or named symbol), read the name from the pool, emit `{name, script index}`; (3) nothing from the disc goes into git. A decompile of `_prolog` stays optional (about one generated C file, likely one or two builds, but only worth it for the main.dol/relF link match of relf_03, which is blocked anyway by the 230 functions of that unit, none of them exact yet).

### Exact block layout for the extractor (all offsets are inside the relF `.text` section; `_prolog = .text:0x0003E798`)

Prologue, 13 words (0x3E798 - 0x3E7CB): `stwu r1,-0x10(r1)`, `mflr r0`, `stw r0,0x14(r1)`, `stw r31,0xc(r1)`, then the `_ctors` loop (`lis`/`addi r31,_ctors`, `b`, `mtctr r12`, `bctrl`, `addi r31,r31,4`, `lwz r12,0(r31)`, `cmpwi r12,0`, `bne`). Skip it.

Blocks start at `.text:0x3E7CC`. Block `k` (k = 0..467):

| word | instruction | relocation (self-module) |
|---|---|---|
| 0 | `lis r3, <pool>@ha` | ADDR16_HA, section `.rodata`, addend = pool start (`lbl_80cf0600` = `.rodata:0x46B18`) |
| 1 | `addi r3, r3, <pool>@l` | ADDR16_LO, same section and addend |
| 2 | `addi r3, r3, 7*k` | none; **absent in block 0** (offset 0). The immediate is the name offset, a plain signed 16-bit number (largest is 3,269) |
| 3 | `bl mapDataPtr` | REL24 to main.dol (`mapDataPtr`, `map_data.h`) |
| 4 | `cmpwi r3, 0` | none |
| 5 | `beq` to the next block | none (the null check: the store is skipped when the map name is not in the map table) |
| 6 | `lis r4, <target>@ha` | ADDR16_HA, section `.data`, addend = offset of the init script inside `.data` |
| 7 | `addi r4, r4, <target>@l` | ADDR16_LO, same section and addend |
| 8 | `stw r4, 0x18(r3)` | none (`MapData.initScript = target`) |

Block 0 has 8 words (no word 2) and ends at 0x3E7EC; every other block has 9 words (0x24 bytes). Block `k >= 1` starts at `0x3E7EC + 0x24*(k-1)`; the last (k = 467) starts at 0x42974 and ends at 0x42998, followed by the 5-word epilogue (`lwz r0`, `lwz r31`, `mtlr`, `addi r1`, `blr`).

- **Name:** the pool `.rodata:0x46B18`, 0xCD0 = 3,280 bytes: 468 slots of 7 bytes, each a 6-character identifier plus NUL (the last 4 bytes are padding). Name `k` is at `pool + 7*k`; word 2's immediate is the same number (use it, and check it equals `7*k`).
- **Target:** word 6/7's relocation pair gives (`.data` section, addend); that offset is the start of the init event script (read from the user's `.data` and convert by command layout). 442 targets are anonymous script offsets in `relf_03`'s `.data` range, 4 are the named `dan_*_init_evt` scripts (`dan_enemy_room_init_evt` and `dan_chest_room_init_evt`, 8 maps each; `dan_30_init_evt`, `dan_70_init_evt`, 1 each), which sit in the `dan` unit's part of the same `.data`.
- If the extractor reads the instruction words without applying the relocations, the `lis`/`addi` immediates are 0 in the file; the relocation addend is the only place the target lives.

### Check the extractor can run (and that I run on the dtk assembly)

```
blocks                  468       (word 0 of each block is `lis r3` with the pool relocation)
blocks without word 2   1         (block 0)
distinct targets        446       (442 anonymous + 4 named)
pool                    3,280 B; every name offset is a multiple of 7, offset + 7 <= 3,280,
                        slot byte 6 is NUL and bytes 0-5 are not NUL
every block: word 3 is a call to mapDataPtr, word 4 is cmpwi r3,0, word 5 is beq, word 8 is stw r4,0x18(r3)
```
`python -I notes/tools/check_prolog_table.py` runs exactly this against the dtk assembly of the user's own build (counts only, prints no names): it prints `OK` today. Any other count means the extractor read the wrong section or version.
