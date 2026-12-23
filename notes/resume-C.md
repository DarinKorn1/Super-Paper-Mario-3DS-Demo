# Session C progress notes (own file; shared claims stay in resume.md)

## 2026-12-22 status
- Landed on master: _unload (seq_mapchange.c), makeDisplayList, func_8002e4c8, func_8016a198, func_801581a4, func_8014a2bc, func_80135708.
- Near-misses (wip branches on origin, rows in boot-path 15.8):
  - seq_mapChangeMain `wip/seq_mapChangeMain` 99.11% LOGIC (not hand-reviewed): locals' registers, case 14/15 tail, one lfs.
  - seq_gameInit `wip/seq_gameInit-2` 99.39% REG_ONLY. Take this version, not the helper branches' copy.
  - seqGamePreloadScriptsSpawnedNpcs `-2` 99.46%, seqGameReadConnectedMapNames `-2` 98.14%, seqGamePreloadConnectedMaps `-2` 99.05% (REG_ONLY).
  - mapSetFog, mapSearchAnmObj, mapSearchDmdMaterial, mapReset, mapSetTextureMatrix, mapSetMaterialFogMapObj (`-2` branches).
- Techniques: pool-order helper (CLAUDE.md), explicit `__assert2` text, `(s32) ptr == -1` for file results, function-pointer cast to avoid bool masking or struct-by-value copy.
- func_8018385c (nameent, 1,876 B): `wip/func_8018385c-3` 98.17%, LOGIC by classifier. Fixed: pool offsets (helper nameent_c_string_order, remove with func_80182cc8), loop step. Remaining: the two 4-byte colours (top/bot) sit in swapped stack slots (declaration order and hoisting both tried), one extra add/li pair, commuted fmuls (accepted by classifier). Not usable yet.
- Next: func_80182cc8 (2,964 B, no wip), then priority-1 functions not in 15.8 or claimed, smallest first.
