# Resume (the only status file to read at the start of a session)

Continue: "Read CLAUDE.md and continue the overnight run". Rules and coordinator loop: `CLAUDE.md`.

## Current file
- `npcdrv.c` (#26) **finished 2026-11-28** (all 145 batches). `check_matches.py --unit`: 254 checked, 134 exactly 100%, 120 not
  (24 huge deferred + 96 on `wip/<function>` branches). Master builds, both checksums OK, pushed. Not linkable.
  Two logged "yes" were later moved off master: `func_801adda4` (99.99%, string-pool shift from later code) and
  `func_801cccdc` (0% after `func_801cc8d0` was decompiled; likely inlined now). land.py now re-checks the whole unit.
  Closest retries: `func_801bcc8c` 99.93, `npcTryCatchCard` 99.90, `npcTimerDisp` 99.87, `func_801b19e4` 99.17 (registers only).
  All 7 `npcUpdateSetupFile*` missed (28-98%): retry together. Broken (do not build) wip: `npcDispSub`, `func_801c4afc`,
  `npcDelete-2`, `npcUpdateSetupFile2To3` (fixed source never built), `func_801c99b0`, `func_801c018c`, `func_801c01c0`, `func_801ca198`.
- `itemdrv.c` (#43) **finished 2026-11-28** (33 batches): 40 checked, 17 exactly 100%, 23 not (2 huge + 21 on `wip/`).
  Closest: `func_80079814` 99.92, `func_8007d1f4` 99.93, `itemCollect` 99.63, `func_8007d684` 99.31. Not linkable.
- `hud.c` (#46) **finished 2026-11-28** (9 batches): 23 checked, 17 exactly 100%, 6 not (2 huge + 4 on `wip/`:
  `hudMain-2` 99.83, `hudReInit` 99.49 (r30/r31 swap only), `hudUpdateStats` 94.87, `func_8019af88` 89.36). Not linkable.
- `winmgr.c` **finished 2026-11-28** (9 batches): 20 checked, 13 exactly 100%, 7 not (3 huge + 4 on `wip/`:
  `winMgrSeq` 99.42 (entry branch beq+b vs bne only), `func_8003e5e0` 93.46, `winMgrDisp` 87.72, `func_8003e954` 78.82).
- `charpixlitemwin.c` **finished 2026-11-28** (10 batches): 33 checked, 20 exactly 100%, 13 not (4 huge + 9 on `wip/`).
  Closest: `func_801984f4` 99.55 (pool/labels only), `initItemTab` 98.80, `func_80195e64` 98.70, `func_80198294` 98.33.
- `msgdrv.c` **finished 2026-11-28** (23 batches): 32 checked, 11 exactly 100%, 21 not (3 huge + 18 on `wip/`).
  Many near-misses differ only in string-pool offsets because the file's strings are shared with functions still stubbed
  (`msgWindow_Entry` 99.97, `msgSearchNoFallback` 98.92, `msgGetCommand` 98.75, `msgWindow_Clear_Main` 97.49, `msgLoad`
  97.19, `msgSearch` 97.13, `msgSetStayPose`/`msgSetTalkPose` 95.10, `msgWindow_Continue` 95.92): retry them together
  once more of msgdrv exists. Lowest: `selectWindow_Disp` 56.26.
- Next: `pausewin.c`, then #51 onwards.
- `mario_status.c` (#24) finished 2026-11-26: 156 of 212 exactly 100%; not linkable.

## Script enforcement (since 2026-11-27, user-approved)
- `build.py` (caps, counts in `notes/phase3-queue/attempts.json`, one function at a time), `finish.py` (measures the official %,
  100% to master, else pushed `wip/<function>`), `land.py` (coordinator: re-check with check_matches, `safe_push.py`, log the
  measured % and real count), `to_wip.py`. Subagents never push, log or stop processes.
- 71 non-exact functions taken off master to `wip/<name>` (or `wip/<name>-master`); master now holds only exact matches
  of ours. 8 non-exact functions not from our work (upstream: `_hitEnt`, 7 in relF `dan`) left on master.
- Test on npcdrv batch 1 (10 tiny): caps counted (2-3 builds each), all 10 measured 100%, safe push OK, rows logged. Found:
  the subagent edited all 10 at once and finish.py committed them under one name; land.py refused (guard worked), records
  repaired by hand. Fixed: build.py and finish.py now refuse while another function's stub is removed but unfinished.
  Also finish.py refuses after a failed compile while builds are left (batches 2 and 5 gave up after one).
- Later fixes: finish.py refuses an early finish while builds are left (`--give-up` is logged); to_wip.py now finds a
  function's end by brace counting (it once removed the next function after a one-line one; reverted, fixed).
- Since 2026-11-28 (user-approved): `.claude/settings.local.json` (gitignored) denies bare/`-`/`-I -`/`-c`/`<` Python
  (also python3, py, .exe and full paths), taskkill/kill/pkill/killall/Stop-Process, and direct ninja, for everyone.
  Tested: all 16 blocked forms refused; build.py, check_matches.py, land.py, safe_push.py still work. Rules must start
  with a literal word (a leading `*` did not match). `stop_proc.py` is the only way to stop a process (coordinator only;
  never a shell; run `--mark` at run start); it refused a Claude shell in a test.
- finish.py measures the official % first and refuses a non-100% finish while builds are left (`--give-up` logged).
  It still saves the last edit even if that does not build.
- Known limit: the official % can read 100% with a wrong float constant (pool values compared by label only); batch 7
  caught `npcFinishFlipInstant` 1.0f vs 270.0f itself. Linking (checksums) is the final proof.

## Next files, in plan order
`npcdrv.c` (#26, reuse `origin/wip/npcDelete`), `itemdrv.c` (#43, reuse `origin/wip/itemEntry`), `hud.c` (#46,
reuse `origin/wip/hudMain`), `winmgr.c`, `charpixlitemwin.c`, `msgdrv.c`, `pausewin.c`, then #51 onwards.
Skip rows marked ANTIGRAVITY. **Reserved for Antigravity** (do not work): `evt_sub, evt_paper, evt_ext, evt_ac,
evt_offscreen, evt_seq, evt_bg, evt_fade, evt_case, evt_img, evt_env, evt_eff, evt_frame, evt_item, item_event_data,
evt_shop` (plan #27-42, 260 functions).

## Linked files (2)
`evt_guide.c`, `evt_pouch.c`.

## ANTIGRAVITY READY 2026-11-25 16:38
- Merge #4 done (master 87f0a51, both checksums OK, pushed); `ag/work` = master, pushed; queue refilled with 260 functions
  (266 unticked with the older leftovers). The one-off WIP commit was not needed (user confirmed it had finished).
- 36 new "Decompile" claims: 31 exactly 100%. 5 (99.90-99.99%, string-offset differences) are stubs on master; code on
  `wip/ag-labelonly-20261125`; listed in `deferred.md`. `evt_npc_flip`, `func_80108cc0` stay stubbed (merge #3).
- `evt_npc_get_hp` / `get_max_hp` now show 99.96% (string order shifted by the new code; kept). Same cause expected above.

## Deferred (full list: `notes/deferred.md`)
Huge: `func_80138b38` (mario_hit, WIP 98.97%), `evt_npc_walk_to`, `func_8010ac50`; later huge ones are added by the queue script.
Older near-misses: rows below 100% in `archive/phase3-results.md` and `phase2-results.md`.

## Leftovers (harmless, keep)
- spm-decomp branch `wip/leftover-20261125`: unfinished edits to mario_hit.c / mario_motion.c found uncommitted today.
- `wip/mot_jabara-partial`. Old idle `python -` processes from 11/18-20 cannot be attributed: do not stop them.
- A stuck `cat.exe` (PID 38036, started 2026-11-25 16:46 by a subagent shell) is still open; stopping it was denied to the
  subagent, so it is left for the user. It does not block builds.
- `CLAUDE.md` and `.claude/agents/decomp-matcher.md` (restructured 2026-11-25) are uncommitted until the user has seen them.

## Blockers
- **2026-12-02 16:03 (new run): still blocked, nothing done.** `git ls-remote origin` still fails with the same "could not
  read Username" error (no credential helper), so no push can work and land.py would refuse again. Antigravity idle check
  failed again: last commit `f01ac29` "Log func_800d5acc" at 15:05 today, `ag-results.md` written 15:04, and uncommitted
  edits to `src/evt_sub.c` / `evt_sub.h` in `spm-decomp-ag`. Not touched. Fix GitHub sign-in first, then re-run.
- **2026-12-02 ~14:05 (run start 13:49): pushing to GitHub fails.** `land.py pausewin.c` (batch 1) built OK (main.dol OK,
  relF.rel OK) but `safe_push.py` got `fatal: could not read Username for 'https://github.com': terminal prompts disabled`,
  so land.py REFUSED. No git credential helper is configured (`git config --get credential.helper` is empty), so every push
  (spm-decomp master and notes) will fail. Needs the user: sign in to GitHub again (e.g. Git Credential Manager / `gh auth
  login`), then re-run `python -I notes/tools/land.py pausewin.c` to push and log batch 1.
- State: spm-decomp `master` is 6 commits ahead of origin (pausewin batch 1: all 6 tiny functions measured 100%:
  pausewinAppear, pausewinDisappear, pausewinHide, func_8019345c, pausewinCheckHavePixls, pausewinCheckHaveRecipes).
  Not logged yet (land.py logs only after a push). pausewin queue: 51 batches, batch 1 still shows as next until landed.
- **Antigravity merge #5 skipped:** idle check failed at 13:49. `spm-decomp-ag` last commit `eba5a73` "Decompile
  func_800d8700" at 13:48 today, and `notes/ag-queue.md` / `ag-results.md` are modified (uncommitted, 13:49). Antigravity
  is still working, so its log is not unchanged since 11-28. Not touched; no ANTIGRAVITY READY.
