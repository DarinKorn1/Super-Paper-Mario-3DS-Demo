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
