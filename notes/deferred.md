# Deferred work

Not worked during phase 3. Older near-misses from before 2026-11-25 are the rows below 100% in `archive/phase3-results.md` and `phase2-results.md`.

## Huge functions (over 2,044 bytes): stub left in place

| Function | File | Bytes | Why / state |
|---|---|---|---|
| func_80138b38 | mario_hit.c | 4764 | huge: stub on master, WIP branch has 98.97% (committed 2026-11-20, logged 2026-11-25) |
| evt_npc_walk_to | evt_npc.c | 2280 | huge (over 2,044 B): stub left |
| func_8010ac50 | evt_npc.c | 2304 | huge (over 2,044 B): stub left |
| func_80154f3c | mario_status.c | 4320 | huge (over 2,044 B): stub left |
| func_8015c43c | mario_status.c | 2068 | huge (over 2,044 B): stub left |
| func_8015f104 | mario_status.c | 3440 | huge (over 2,044 B): stub left |
| func_801624b8 | mario_status.c | 4636 | huge (over 2,044 B): stub left |
| func_8016571c | mario_status.c | 3560 | huge (over 2,044 B): stub left |
| func_80168378 | mario_status.c | 7712 | huge (over 2,044 B): stub left |
| func_800d6674 | evt_sub.c | 3628 | huge, left out of the Antigravity queue 2026-11-25 |
| evt_eff | evt_eff.c | 2444 | huge, left out of the Antigravity queue 2026-11-25 |
| func_800e9178 | evt_frame.c | 2620 | huge, left out of the Antigravity queue 2026-11-25 |
| npcMain | npcdrv.c | 4972 | huge (over 2,044 B): stub left |
| npcHitMain | npcdrv.c | 8628 | huge (over 2,044 B): stub left |
| func_801ad058 | npcdrv.c | 3404 | huge (over 2,044 B): stub left |
| npcDispMain | npcdrv.c | 4128 | huge (over 2,044 B): stub left |
| func_801af4fc | npcdrv.c | 2560 | huge (over 2,044 B): stub left |
| func_801b0480 | npcdrv.c | 2192 | huge (over 2,044 B): stub left |
| func_801b0ed4 | npcdrv.c | 2832 | huge (over 2,044 B): stub left |
| func_801b2928 | npcdrv.c | 2680 | huge (over 2,044 B): stub left |
| mtx_setup | npcdrv.c | 3172 | huge (over 2,044 B): stub left |
| func_801b4514 | npcdrv.c | 2744 | huge (over 2,044 B): stub left |
| npcHitboxDisp | npcdrv.c | 2876 | huge (over 2,044 B): stub left |
| npcEntry | npcdrv.c | 2740 | huge (over 2,044 B): stub left |
| func_801b84d4 | npcdrv.c | 7248 | huge (over 2,044 B): stub left |
| func_801ba124 | npcdrv.c | 5592 | huge (over 2,044 B): stub left |
| func_801bba3c | npcdrv.c | 2964 | huge (over 2,044 B): stub left |
| func_801c25d8 | npcdrv.c | 2680 | huge (over 2,044 B): stub left |
| func_801c3d94 | npcdrv.c | 2064 | huge (over 2,044 B): stub left |
| func_801c5140 | npcdrv.c | 5288 | huge (over 2,044 B): stub left |
| func_801c65e8 | npcdrv.c | 6528 | huge (over 2,044 B): stub left |
| func_801c8d70 | npcdrv.c | 2724 | huge (over 2,044 B): stub left |
| func_801cb754 | npcdrv.c | 2096 | huge (over 2,044 B): stub left |
| func_801cdb84 | npcdrv.c | 3972 | huge (over 2,044 B): stub left |
| func_801cf16c | npcdrv.c | 4364 | huge (over 2,044 B): stub left |
| func_801d0640 | npcdrv.c | 2584 | huge (over 2,044 B): stub left |
| itemMain | itemdrv.c | 3684 | huge (over 2,044 B): stub left |
| func_8007a758 | itemdrv.c | 3700 | huge (over 2,044 B): stub left |
| hudDisp | hud.c | 3612 | huge (over 2,044 B): stub left |
| func_8019b0dc | hud.c | 3496 | huge (over 2,044 B): stub left |
| func_8003bc78 | winmgr.c | 3120 | huge (over 2,044 B): stub left |
| func_8003c9d8 | winmgr.c | 2260 | huge (over 2,044 B): stub left |
| func_8003d2ac | winmgr.c | 4916 | huge (over 2,044 B): stub left |
| charPixlItemWinOpen | charpixlitemwin.c | 3392 | huge (over 2,044 B): stub left |
| func_80196174 | charpixlitemwin.c | 2152 | huge (over 2,044 B): stub left |
| func_80196c8c | charpixlitemwin.c | 2232 | huge (over 2,044 B): stub left |
| func_801976e8 | charpixlitemwin.c | 2896 | huge (over 2,044 B): stub left |
| msgDisp | msgdrv.c | 3276 | huge (over 2,044 B): stub left |
| msgAnalize | msgdrv.c | 6800 | huge (over 2,044 B): stub left |
| msgWindow_Main | msgdrv.c | 2060 | huge (over 2,044 B): stub left |
| pluswinStatsDisp | pausewin.c | 2460 | huge (over 2,044 B): stub left |
| pluswinKeyItemMain | pausewin.c | 2944 | huge (over 2,044 B): stub left |
| pluswinChapterWinOpen | pausewin.c | 2244 | huge (over 2,044 B): stub left |
| pluswinChapterCtrlMain | pausewin.c | 5856 | huge (over 2,044 B): stub left |
| pluswinCardBgMain | pausewin.c | 3140 | huge (over 2,044 B): stub left |
| pluswinCardBgDisp | pausewin.c | 2960 | huge (over 2,044 B): stub left |
| func_8018f200 | pausewin.c | 2176 | huge (over 2,044 B): stub left |
| func_80190444 | pausewin.c | 2676 | huge (over 2,044 B): stub left |
| func_80191d54 | pausewin.c | 3396 | huge (over 2,044 B): stub left |
| minuswinDisp | pausewin.c | 4192 | huge (over 2,044 B): stub left |
| func_80182cc8 | nameent.c | 2964 | huge (over 2,044 B): stub left |
| evtMsgFmtStr | evt_msg.c | 3920 | huge (over 2,044 B): stub left |
| evtMsgFmtInt | evt_msg.c | 2648 | huge (over 2,044 B): stub left |
| FontDrawMessage | fontmgr.c | 2100 | huge (over 2,044 B): stub left |
| caseMain | casedrv.c | 5640 | huge (over 2,044 B): stub left |
| mobjHitEntry | mobjdrv.c | 3800 | huge (over 2,044 B): stub left |
| mobjMain | mobjdrv.c | 4104 | huge (over 2,044 B): stub left |
| func_800e47a8 | evt_door.c | 3852 | huge (over 2,044 B): stub left |
| func_8004fa9c | cam_road.c | 3048 | huge (over 2,044 B): stub left |
| func_80050684 | cam_road.c | 3172 | huge (over 2,044 B): stub left |
| func_800513d0 | cam_road.c | 3464 | huge (over 2,044 B): stub left |
| func_80052734 | cam_road.c | 2660 | huge (over 2,044 B): stub left |
| func_800533cc | cam_road.c | 2300 | huge (over 2,044 B): stub left |
| mobj_blk | evt_mobj.c | 2384 | huge (over 2,044 B): stub left |
| evt_mobj_blk | evt_mobj.c | 2072 | huge (over 2,044 B): stub left |
| wpadMain | wpadmgr.c | 2848 | huge (over 2,044 B): stub left |
| seq_mapChangeMain | seq_mapchange.c | 2868 | huge (over 2,044 B): stub left |
| seq_logoDisp | seq_logo.c | 3136 | huge (over 2,044 B): stub left |
| homebuttonMain | homebuttondrv.c | 2180 | huge (over 2,044 B): stub left |
| loadMain | seq_load_sub.c | 4468 | huge (over 2,044 B): stub left |
| func_8017e880 | seq_load_sub.c | 9296 | huge (over 2,044 B): stub left |
| spsndSFXMain | spmario_snd.c | 5960 | huge (over 2,044 B): stub left |
| __spsndSFXOn | spmario_snd.c | 2264 | huge (over 2,044 B): stub left |
| spsndBGMMain | spmario_snd.c | 2052 | huge (over 2,044 B): stub left |
| fadeMain | fadedrv.c | 2272 | huge (over 2,044 B): stub left |
| func_80075b40 | imgdrv.c | 2060 | huge (over 2,044 B): stub left |
| iconGX | icondrv.c | 3344 | huge (over 2,044 B): stub left |
| func_8004ec64 | bgdrv.c | 2264 | huge (over 2,044 B): stub left |
| func_80095cf0 | eff_pure_heart.c | 2596 | huge (over 2,044 B): stub left |
| func_800623f8 | effdrv.c | 2316 | huge (over 2,044 B): stub left |
| func_8006a3ac | framedrv.c | 2544 | huge (over 2,044 B): stub left |
| func_8005c47c | eff_sub.c | 11564 | huge (over 2,044 B): stub left |
| func_800603b0 | eff_sub.c | 2072 | huge (over 2,044 B): stub left |
| func_8003f934 | acdrv.c | 3656 | huge (over 2,044 B): stub left |
| func_8001e7cc | ac_scissor.c | 2060 | huge (over 2,044 B): stub left |
| func_8001f344 | ac_scissor.c | 5468 | huge (over 2,044 B): stub left |
| func_80244740 | search.c | 5212 | huge (over 2,044 B): stub left |
| func_802473a8 | search.c | 8880 | huge (over 2,044 B): stub left |
| func_80249b28 | search.c | 2752 | huge (over 2,044 B): stub left |
| animPoseRefresh | animdrv.c | 2216 | huge (over 2,044 B): stub left |
| animPoseEntry | animdrv.c | 2380 | huge (over 2,044 B): stub left |
| animPoseMain | animdrv.c | 5180 | huge (over 2,044 B): stub left |
| renderProc | animdrv.c | 3420 | huge (over 2,044 B): stub left |
| animPaperPoseDispSub | animdrv.c | 2336 | huge (over 2,044 B): stub left |
| animPoseDisp_MakeExtTexture | animdrv.c | 4372 | huge (over 2,044 B): stub left |
| func_800533cc | cam_road.c | 2300 | huge, left out of the Antigravity queue 2026-12-15 |
| func_80052734 | cam_road.c | 2660 | huge, left out of the Antigravity queue 2026-12-15 |
| func_8004fa9c | cam_road.c | 3048 | huge, left out of the Antigravity queue 2026-12-15 |
| func_80050684 | cam_road.c | 3172 | huge, left out of the Antigravity queue 2026-12-15 |
| func_800513d0 | cam_road.c | 3464 | huge, left out of the Antigravity queue 2026-12-15 |
| evt_mobj_blk | evt_mobj.c | 2072 | huge, left out of the Antigravity queue 2026-12-15 |
| mobj_blk | evt_mobj.c | 2384 | huge, left out of the Antigravity queue 2026-12-15 |
| wpadMain | wpadmgr.c | 2848 | huge, left out of the Antigravity queue 2026-12-15 |
| seq_mapChangeMain | seq_mapchange.c | 2868 | huge, left out of the Antigravity queue 2026-12-15 |
| seq_logoDisp | seq_logo.c | 3136 | huge, left out of the Antigravity queue 2026-12-15 |
| homebuttonMain | homebuttondrv.c | 2180 | huge, left out of the Antigravity queue 2026-12-15 |
| loadMain | seq_load_sub.c | 4468 | huge, left out of the Antigravity queue 2026-12-15 |
| func_8017e880 | seq_load_sub.c | 9296 | huge, left out of the Antigravity queue 2026-12-15 |
| spsndBGMMain | spmario_snd.c | 2052 | huge, left out of the Antigravity queue 2026-12-15 |
| __spsndSFXOn | spmario_snd.c | 2264 | huge, left out of the Antigravity queue 2026-12-15 |
| spsndSFXMain | spmario_snd.c | 5960 | huge, left out of the Antigravity queue 2026-12-15 |
| _prolog | relf_03.c | 16916 | huge (over 2,044 B): stub left |
| func_80c89074 | relf_03.c | 8856 | huge (over 2,044 B): stub left |
| func_80c8fae8 | relf_03.c | 6588 | huge (over 2,044 B): stub left |
| func_80c91964 | relf_03.c | 4564 | huge (over 2,044 B): stub left |
| func_80c94268 | relf_03.c | 3144 | huge (over 2,044 B): stub left |
| func_80c965a4 | relf_03.c | 20476 | huge (over 2,044 B): stub left |
| func_80c9b8b8 | relf_03.c | 3356 | huge (over 2,044 B): stub left |
| func_80c9e0a0 | relf_03.c | 2420 | huge (over 2,044 B): stub left |
| func_80c9f470 | relf_03.c | 2952 | huge (over 2,044 B): stub left |
| func_80ca151c | relf_03.c | 3196 | huge (over 2,044 B): stub left |
| func_80ca4720 | relf_03.c | 2740 | huge (over 2,044 B): stub left |
| func_80ca53a0 | relf_03.c | 2508 | huge (over 2,044 B): stub left |
| func_80ca70ac | relf_03.c | 3988 | huge (over 2,044 B): stub left |
| func_80c4e900 | relf_02.c | 2304 | huge (over 2,044 B): stub left |
| func_80c57980 | relf_02.c | 2396 | huge (over 2,044 B): stub left |
| func_80c5f7fc | relf_02.c | 2428 | huge (over 2,044 B): stub left |
| func_80c61614 | relf_02.c | 6148 | huge (over 2,044 B): stub left |
| func_80c64400 | relf_02.c | 5488 | huge (over 2,044 B): stub left |
| func_80c68240 | relf_02.c | 6160 | huge (over 2,044 B): stub left |
| func_80c6d894 | relf_02.c | 6472 | huge (over 2,044 B): stub left |
| func_80c6f2a8 | relf_02.c | 12528 | huge (over 2,044 B): stub left |
| func_80c78fe8 | relf_02.c | 3152 | huge (over 2,044 B): stub left |
| func_80c7caec | relf_02.c | 3632 | huge (over 2,044 B): stub left |
| func_80c7ed74 | relf_02.c | 3136 | huge (over 2,044 B): stub left |
<!-- huge-end -->

## Cleanup retries (candidates for a strongest-model retry later)


| Function | File | Bytes | State |
|---|---|---|---|
| pausewinUpdate | pausewin.c | - | measured 100% but WRONG: a float is 0.0f, original 1.0f (item-use path; found by `hybrid_check.py`) |
| pluswinCursorDisp | pausewin.c | - | measured 100% but WRONG: `static const Vec3 zero` is {0,0,0}, original {0,0,1.0f} |
| pluswinCloseChapters | pausewin.c | - | 99.9x on wip: floats 22/24 where the original has 25/30 |
| evt_read_setup_file | evt_npc.c | 916 | 99.90% (string/label offsets only); stub on master, code on wip/ag-labelonly-20261125 |
| evt_npc_teleport_effect | evt_npc.c | 460 | 99.98% (string/label offsets only); stub on master, code on wip/ag-labelonly-20261125 |
| func_8010a5ec | evt_npc.c | 412 | 99.98% (string/label offsets only); stub on master, code on wip/ag-labelonly-20261125 |
| func_800fe92c | evt_npc.c | 324 | 99.98% (string/label offsets only); stub on master, code on wip/ag-labelonly-20261125 |
| evt_npc_check_3d | evt_npc.c | 312 | 99.99% (string/label offsets only); stub on master, code on wip/ag-labelonly-20261125 |
| func_8016af90 | mario_status.c | 356 | 96.08%, wip/func_8016af90 |
| func_8015801c | mario_status.c | 392 | 49.9%, wip/func_8015801c |
| func_80162328 | mario_status.c | 400 | 94%, wip/func_80162328 |
| func_8015ce30 | mario_status.c | 452 | 98%, wip/func_8015ce30 |
| func_8016456c | mario_status.c | 452 | 98%, wip/func_8016456c |
| func_80167ca0 | mario_status.c | 512 | 88%, wip/func_80167ca0 |
| func_80159a14 | mario_status.c | 560 | 98%, wip/func_80159a14 |
| func_801620f8 | mario_status.c | 560 | 89.7%, wip/func_801620f8 |
| func_80157cdc | mario_status.c | 592 | 98.55%, wip/func_80157cdc |
| func_80154ce8 | mario_status.c | 596 | 80%, wip/func_80154ce8 |
| func_8016c944 | mario_status.c | 616 | 88%, wip/func_8016c944 |
| func_8015778c | mario_status.c | 676 | 99.85%, wip/func_8015778c |
| func_80160350 | mario_status.c | 700 | 98%, wip/func_80160350 |
| func_80166618 | mario_status.c | 748 | 95%, wip/func_80166618 |
| func_80160048 | mario_status.c | 776 | 85%, wip/func_80160048 |
| func_80163a74 | mario_status.c | 864 | 94%, wip/func_80163a74 |
| func_8016bbf4 | mario_status.c | 1012 | 98.7%, wip/func_8016bbf4 |
| func_8016ccec | mario_status.c | 1452 | 99%, wip/func_8016ccec |
| func_8015d424 | mario_status.c | 1532 | 99.74%, wip/func_8015d424 |
| func_8015b264 | mario_status.c | 1556 | 90%, wip/func_8015b264 |
| func_80160944 | mario_status.c | 1580 | 0%, wip/func_80160944 |
| func_80164a74 | mario_status.c | 1740 | 85%, wip/func_80164a74 |
| func_8015a2f4 | mario_status.c | 1964 | 86.26%, wip/func_8015a2f4 9c78f18 |
| (71 functions) | many | - | moved off master 2026-11-27 (not exactly 100%): `git -C spm-decomp log --grep "to wip/"`, branches `wip/<name>` or `wip/<name>-master` |
| func_801ca198 | npcdrv.c | 12 | -%, wip/func_801ca198 d66d467 |
| npcSetAnim | npcdrv.c | 20 | 76.00%, wip/npcSetAnim 1d70030 |
| func_801c018c | npcdrv.c | 28 | -%, wip/func_801c018c ff41d6a |
| func_801c01c0 | npcdrv.c | 28 | -%, wip/func_801c01c0 7948787 |
| func_801c8d54 | npcdrv.c | 28 | 70.43%, wip/func_801c8d54 2d8596d |
| npcDisp | npcdrv.c | 28 | 34.29%, wip/npcDisp 3b3118f |
| npcDisp_xlu | npcdrv.c | 28 | 34.29%, wip/npcDisp_xlu 601b425 |
| func_801d25b8 | npcdrv.c | 60 | 92.67%, wip/func_801d25b8 3a80850 |
| func_801cc0cc | npcdrv.c | 76 | 87.58%, wip/func_801cc0cc a90e05d |
| func_801a96a4 | npcdrv.c | 88 | 81.36%, wip/func_801a96a4 f3e22c1 |
| func_801b2460 | npcdrv.c | 96 | 99.38%, wip/func_801b2460 9a3baac |
| func_801c99b0 | npcdrv.c | 116 | -%, wip/func_801c99b0 fc58a1e |
| npcGetDefense | npcdrv.c | 120 | 31.07%, wip/npcGetDefense 4fcc8f1 |
| func_801c360c | npcdrv.c | 136 | 95.97%, wip/func_801c360c 4e7450d |
| func_801c9a24 | npcdrv.c | 164 | 85.00%, wip/func_801c9a24 deeea99 |
| npcDisp_general | npcdrv.c | 164 | 89.76%, wip/npcDisp_general 85e1669 |
| func_801ca310 | npcdrv.c | 168 | 64.14%, wip/func_801ca310 518fe45 |
| npcNameToPtr | npcdrv.c | 168 | 94.00%, wip/npcNameToPtr 81eaf82 |
| npcUpdateSetupFile | npcdrv.c | 176 | 97.50%, wip/npcUpdateSetupFile c927965 |
| func_801aabe4 | npcdrv.c | 192 | 97.92%, wip/func_801aabe4 e3794d7 |
| func_801c3720 | npcdrv.c | 196 | 94.96%, wip/func_801c3720 6cf1a18 |
| func_801c0284 | npcdrv.c | 204 | 83.41%, wip/func_801c0284 6278f35 |
| func_801c3a84 | npcdrv.c | 232 | 97.64%, wip/func_801c3a84 2ad19be |
| func_801cd124 | npcdrv.c | 236 | 79.19%, wip/func_801cd124 8ba0695 |
| func_801cd5e8 | npcdrv.c | 236 | 96.86%, wip/func_801cd5e8 4fddd86 |
| func_801c3bc4 | npcdrv.c | 240 | 94.25%, wip/func_801c3bc4 a4c166d |
| func_801aada8 | npcdrv.c | 252 | 97.62%, wip/func_801aada8 8224840 |
| func_801c3968 | npcdrv.c | 268 | 97.96%, wip/func_801c3968 bd3ab44 |
| func_801afefc | npcdrv.c | 272 | 96.60%, wip/func_801afefc cec00bf |
| func_801ccce0 | npcdrv.c | 304 | 81.50%, wip/func_801ccce0 4057d0b |
| func_801cd6d4 | npcdrv.c | 304 | 96.11%, wip/func_801cd6d4 7ce0660 |
| func_801cce10 | npcdrv.c | 316 | 98.72%, wip/func_801cce10 35368fb |
| func_801b000c | npcdrv.c | 328 | 97.74%, wip/func_801b000c 2e8bb57 |
| func_801d1424 | npcdrv.c | 348 | 97.99%, wip/func_801d1424 d2fef37 |
| func_801ccb68 | npcdrv.c | 372 | 90.97%, wip/func_801ccb68 4233528 |
| func_801d10cc | npcdrv.c | 372 | 94.52%, wip/func_801d10cc 86b7a44 |
| func_801cd210 | npcdrv.c | 388 | 93.75%, wip/func_801cd210 7d9831f |
| func_801bcc8c | npcdrv.c | 416 | 99.93%, wip/func_801bcc8c 786d9ee |
| func_801c8b98 | npcdrv.c | 432 | 96.12%, wip/func_801c8b98 f344388 |
| func_801b33a0 | npcdrv.c | 476 | 86.78%, wip/func_801b33a0 f066fb4 |
| npcTimerMain | npcdrv.c | 476 | 98.45%, wip/npcTimerMain ae012bb |
| func_801cd404 | npcdrv.c | 484 | 80.53%, wip/func_801cd404 5e02d2f |
| func_801d1240 | npcdrv.c | 484 | 97.73%, wip/func_801d1240 6f72a0c |
| func_801ceeac | npcdrv.c | 500 | 89.24%, wip/func_801ceeac ad3998e |
| func_801be7c8 | npcdrv.c | 508 | 92.40%, wip/func_801be7c8 7a1067f |
| func_801b2640 | npcdrv.c | 540 | 92.13%, wip/func_801b2640 49b2faa |
| _npcSetAnim | npcdrv.c | 564 | 90.48%, wip/_npcSetAnim ad47794 |
| func_801bd584 | npcdrv.c | 600 | 72.30%, wip/func_801bd584 3169589 |
| npcAddPart | npcdrv.c | 616 | 79.75%, wip/npcAddPart 0a52a80 |
| npcUpdateSetupFile1To2 | npcdrv.c | 640 | 49.21%, wip/npcUpdateSetupFile1To2 8507dc2 |
| func_801cc644 | npcdrv.c | 652 | 97.29%, wip/func_801cc644 41c1c7d |
| npcDispSub | npcdrv.c | 740 | -%, wip/npcDispSub 44c07bb |
| npcUpdateSetupFile0To1 | npcdrv.c | 788 | 69.75%, wip/npcUpdateSetupFile0To1 a37fdd9 |
| npcReadSetupFile | npcdrv.c | 800 | 95.97%, wip/npcReadSetupFile f88a328 |
| func_801bde20 | npcdrv.c | 812 | 74.82%, wip/func_801bde20 8428ca3 |
| func_801bb6fc | npcdrv.c | 832 | 92.65%, wip/func_801bb6fc f98be2e |
| npcDelete | npcdrv.c | 872 | -%, wip/npcDelete-2 2c22e48 |
| func_801b20dc | npcdrv.c | 900 | 94.69%, wip/func_801b20dc 8b7ab0c |
| func_801ceb08 | npcdrv.c | 932 | 75.23%, wip/func_801ceb08 c1c76ea |
| func_801c8760 | npcdrv.c | 996 | 96.02%, wip/func_801c8760 d8657f0 |
| func_801c45a4 | npcdrv.c | 1000 | 96.12%, wip/func_801c45a4 db46028 |
| func_801b5214 | npcdrv.c | 1120 | 87.53%, wip/func_801b5214 f75fc5f |
| npcEntryFromSetupEnemy | npcdrv.c | 1128 | 72.60%, wip/npcEntryFromSetupEnemy 2350b07 |
| func_801b8064 | npcdrv.c | 1136 | 92.99%, wip/func_801b8064 11850b7 |
| npcUpdateSetupFile2To3 | npcdrv.c | 1180 | 28.26%, wip/npcUpdateSetupFile2To3 c9b6be2 |
| npcEntryFromTemplate | npcdrv.c | 1184 | 97.81%, wip/npcEntryFromTemplate 85f53a8 |
| npcUpdateSetupFile4To5 | npcdrv.c | 1196 | 73.68%, wip/npcUpdateSetupFile4To5 0eb23ec |
| func_801cb274 | npcdrv.c | 1248 | 79.31%, wip/func_801cb274 b6128dc |
| func_801cc150 | npcdrv.c | 1268 | 92.59%, wip/func_801cc150 d5b29d4 |
| npcUpdateSetupFile3To4 | npcdrv.c | 1284 | 78.82%, wip/npcUpdateSetupFile3To4 24b0ef2 |
| func_801be9c4 | npcdrv.c | 1296 | 97.04%, wip/func_801be9c4 53eabb8 |
| npcUpdateSetupFile5To6 | npcdrv.c | 1304 | 76.49%, wip/npcUpdateSetupFile5To6 c497b71 |
| func_801c3050 | npcdrv.c | 1452 | 91.35%, wip/func_801c3050 cf7b8fc |
| func_801bd86c | npcdrv.c | 1460 | 77.39%, wip/func_801bd86c 760876b |
| func_801d1580 | npcdrv.c | 1564 | 90.07%, wip/func_801d1580 363bd2e |
| func_801b7a20 | npcdrv.c | 1604 | 91.58%, wip/func_801b7a20 6cdc63f |
| func_801c4afc | npcdrv.c | 1604 | -%, wip/func_801c4afc d2abafd |
| func_801b73cc | npcdrv.c | 1620 | 87.94%, wip/func_801b73cc 52f0c1f |
| func_801c9ae4 | npcdrv.c | 1644 | 88.71%, wip/func_801c9ae4 b8baafa |
| func_801bce2c | npcdrv.c | 1664 | 74.85%, wip/func_801bce2c 76156fd |
| func_801beed4 | npcdrv.c | 1664 | 60.22%, wip/func_801beed4 99e0dc3 |
| func_801b19e4 | npcdrv.c | 1784 | 99.17%, wip/func_801b19e4 26de28b |
| func_801cab2c | npcdrv.c | 1852 | 95.11%, wip/func_801cab2c 3675592 |
| func_8007bc2c | itemdrv.c | 160 | 97.62%, wip/func_8007bc2c a541a42 |
| itemSetAnim | itemdrv.c | 164 | 97.68%, wip/itemSetAnim b6c56ed |
| func_8007d454 | itemdrv.c | 276 | 93.49%, wip/func_8007d454 a760634 |
| func_80079468 | itemdrv.c | 336 | 98.76%, wip/func_80079468 eea03a8 |
| itemTypeNameToId | itemdrv.c | 344 | 98.81%, wip/itemTypeNameToId 08d07a3 |
| func_8007a598 | itemdrv.c | 448 | 97.37%, wip/func_8007a598 87bf0f8 |
| func_800795b8 | itemdrv.c | 604 | 97.25%, wip/func_800795b8 b2dcdcc |
| func_8007de50 | itemdrv.c | 660 | 98.15%, wip/func_8007de50 e40a4d8 |
| func_8007a2e0 | itemdrv.c | 696 | 98.32%, wip/func_8007a2e0 93d44ad |
| func_8007d8fc | itemdrv.c | 808 | 96.62%, wip/func_8007d8fc fe798ee |
| func_8007bee4 | itemdrv.c | 1236 | 91.98%, wip/func_8007bee4 5c54ca3 |
| func_80079df4 | itemdrv.c | 1260 | 93.89%, wip/func_80079df4 d5d96c1 |
| func_8007c3b8 | itemdrv.c | 1332 | 81.46%, wip/func_8007c3b8 54c16ca |
| func_8007c8ec | itemdrv.c | 1352 | 78.03%, wip/func_8007c8ec 4d3be2a |
| func_80079814 | itemdrv.c | 1504 | 99.92%, wip/func_80079814 56a6831 |
| itemCollect | itemdrv.c | 1632 | 99.63%, wip/itemCollect d6a952a |
| itemEntry | itemdrv.c | 2044 | 92.13%, wip/itemEntry-2 3d6ad6f |
| func_8019af88 | hud.c | 300 | 89.36%, wip/func_8019af88 4a02280 |
| hudUpdateStats | hud.c | 980 | 94.87%, wip/hudUpdateStats cf2eebc |
| func_8003e954 | winmgr.c | 504 | 78.82%, wip/func_8003e954 0df809a |
| winMgrSeq | winmgr.c | 764 | 99.42%, wip/winMgrSeq 9aed11a |
| func_8003e5e0 | winmgr.c | 884 | 93.46%, wip/func_8003e5e0 dd7167f |
| winMgrDisp | winmgr.c | 1004 | 87.72%, wip/winMgrDisp 6825891 |
| func_80196004 | charpixlitemwin.c | 88 | 97.95%, wip/func_80196004 93b8a0d |
| func_80195e64 | charpixlitemwin.c | 308 | 98.70%, wip/func_80195e64 c50434b |
| func_801982c4 | charpixlitemwin.c | 556 | 93.27%, wip/func_801982c4 381b98d |
| initPixlTab | charpixlitemwin.c | 600 | 78.37%, wip/initPixlTab 51481a1 |
| func_801984f4 | charpixlitemwin.c | 896 | 99.55%, wip/func_801984f4 1ed39c9 |
| dispTab | charpixlitemwin.c | 948 | 85.90%, wip/dispTab d57ad08 |
| func_80198874 | charpixlitemwin.c | 1484 | 74.54%, wip/func_80198874 d4f21de |
| msgPreLoad | msgdrv.c | 120 | 88.00%, wip/msgPreLoad 5642298 |
| msg_compare | msgdrv.c | 72 | 82.22%, wip/msg_compare 101c05d |
| msgWindow_Continue | msgdrv.c | 144 | 95.92%, wip/msgWindow_Continue f294912 |
| msgSearch | msgdrv.c | 216 | 97.13%, wip/msgSearch dcbc194 |
| msgSetStayPose | msgdrv.c | 272 | 95.10%, wip/msgSetStayPose f4bcfe9 |
| msgSetTalkPose | msgdrv.c | 272 | 95.10%, wip/msgSetTalkPose c1af45b |
| msgInit | msgdrv.c | 376 | 88.66%, wip/msgInit c843233 |
| msgdrvMain | msgdrv.c | 488 | 96.64%, wip/msgdrvMain 36532cb |
| msgDispKeyWait | msgdrv.c | 540 | 92.44%, wip/msgDispKeyWait 24f2294 |
| msgLoad | msgdrv.c | 556 | 97.19%, wip/msgLoad e923191 |
| selectWindow_Disp | msgdrv.c | 568 | 56.26%, wip/selectWindow_Disp aa8e09c |
| msgWindow_Clear_Main | msgdrv.c | 768 | 97.49%, wip/msgWindow_Clear_Main eaca260 |
| msgWindow_Entry | msgdrv.c | 768 | 99.97%, wip/msgWindow_Entry 9cd4cd2 |
| selectWindow_Main | msgdrv.c | 996 | 89.07%, wip/selectWindow_Main f7eb4f0 |
| msgMain | msgdrv.c | 1968 | 93.86%, wip/msgMain ae39eb1 |
| msgWindow_disp | msgdrv.c | 2024 | 81.73%, wip/msgWindow_disp 569a0aa |
| func_8018c7dc | pausewin.c | 128 | 86.25%, wip/func_8018c7dc f308d89 |
| func_8018c85c | pausewin.c | 128 | 86.25%, wip/func_8018c85c a5fee44 |
| func_8018c8dc | pausewin.c | 128 | 86.25%, wip/func_8018c8dc 53806b6 |
| func_8018c95c | pausewin.c | 128 | 86.25%, wip/func_8018c95c 586daa7 |
| pluswinChapterLevelPreviewDisp | pausewin.c | 184 | 70.59%, wip/pluswinChapterLevelPreviewDisp 7942bc6 |
| pluswinChapterLevelDisp | pausewin.c | 300 | 99.72%, wip/pluswinChapterLevelDisp c2bab42 |
| func_801936b8 | pausewin.c | 424 | 99.54%, wip/func_801936b8 f44358d |
| pluswinChapterButtonDisp | pausewin.c | 488 | 77.26%, wip/pluswinChapterButtonDisp bf6d364 |
| func_80193498 | pausewin.c | 544 | 64.61%, wip/func_80193498 4d6f161 |
| func_80191128 | pausewin.c | 552 | -%, wip/func_80191128 04f7a30 |
| func_80190eb8 | pausewin.c | 624 | 96.32%, wip/func_80190eb8 d63f18b |
| pluswinChapterTitleDisp | pausewin.c | 680 | 77.11%, wip/pluswinChapterTitleDisp 10041bf |
| pausewinMsgBoxDisp | pausewin.c | 696 | -%, wip/pausewinMsgBoxDisp b9a1c81 |
| func_80192a98 | pausewin.c | 736 | 88.98%, wip/func_80192a98 59b3766 |
| minuswinMain | pausewin.c | 836 | 98.96%, wip/minuswinMain a70f39a |
| pluswinKeyItemWinOpen | pausewin.c | 856 | 97.47%, wip/pluswinKeyItemWinOpen a3e8274 |
| pluswinKeyItemDisp | pausewin.c | 1276 | 95.92%, wip/pluswinKeyItemDisp 57b606f |
| pluswinCardsWinOpen | pausewin.c | 1340 | 97.38%, wip/pluswinCardsWinOpen 0c38ba7 |
| func_8018ea4c | pausewin.c | 1380 | 94.10%, wip/func_8018ea4c 4aefa5e |
| pluswinBgDisp | pausewin.c | 1488 | 58.62%, wip/pluswinBgDisp 17c63dd |
| pluswinMapsWinOpen | pausewin.c | 1520 | 80.82%, wip/pluswinMapsWinOpen d4d1bcb |
| pluswinOpen | pausewin.c | 1560 | 93.21%, wip/pluswinOpen 32a39bc |
| pausewinDisp | pausewin.c | 1744 | 86.85%, wip/pausewinDisp c552766 |
| func_80192d78 | pausewin.c | 1764 | 96.23%, wip/func_80192d78 22d50c8 |
| pluswinRecipesWinOpen | pausewin.c | 1840 | 95.30%, wip/pluswinRecipesWinOpen 58c6bd8 |
| pluswinMain | pausewin.c | 2016 | 98.11%, wip/pluswinMain 02dc9f3 |
| func_8019c234 | treasuremap.c | 264 | 94.23%, wip/func_8019c234 ff44a0b |
| func_8019c01c | treasuremap.c | 536 | 95.85%, wip/func_8019c01c c467864 |
| func_801817b8 | levelupwindow.c | 304 | 97.37%, wip/func_801817b8 f2fd2e1 |
| func_80180e2c | levelupwindow.c | 320 | 98.62%, wip/func_80180e2c 4984105 |
| func_80180f6c | levelupwindow.c | 732 | 96.11%, wip/func_80180f6c 3f26488 |
| func_8018261c | charmwindow.c | 40 | 97.00%, wip/func_8018261c e667872 |
| func_80181934 | charmwindow.c | 716 | 92.12%, wip/func_80181934 f37b522 |
| func_801822c8 | charmwindow.c | 852 | 98.76%, wip/func_801822c8 8feb6c9 |
| func_80181d28 | charmwindow.c | 1440 | 95.22%, wip/func_80181d28 f33fbd7 |
| func_8018385c | nameent.c | 1876 | 97.48%, wip/func_8018385c 4e69e33 |
| evt_msg_print_add_insert | evt_msg.c | 372 | 85.62%, wip/evt_msg_print_add_insert d9079ed |
| evt_msg_print_insert | evt_msg.c | 396 | 95.68%, wip/evt_msg_print_insert 2fc869e |
| _evt_msg_print | evt_msg.c | 2004 | 97.41%, wip/_evt_msg_print efbc0d9 |
| func_801a2ec4 | fontmgr.c | 48 | -%, wip/func_801a2ec4 ea58669 |
| kanjiGetWidth | fontmgr.c | 120 | 75.83%, wip/kanjiGetWidth d2fb001 |
| FontDrawColor_ | fontmgr.c | 136 | 79.29%, wip/FontDrawColor_ a070ed6 |
| FontDrawColor | fontmgr.c | 156 | 38.15%, wip/FontDrawColor e119d0f |
| FontDrawStart_alpha | fontmgr.c | 216 | 57.83%, wip/FontDrawStart_alpha 3008e64 |
| FontDrawStart | fontmgr.c | 224 | 72.55%, wip/FontDrawStart 4c29cd1 |
| JUTFont_CodeToGlyph | fontmgr.c | 368 | 96.01%, wip/JUTFont_CodeToGlyph 29f1d6b |
| FontDrawCodeMtx | fontmgr.c | 448 | 79.55%, wip/FontDrawCodeMtx 72a1156 |
| HSV2RGB | fontmgr.c | 496 | 65.36%, wip/HSV2RGB 468ab99 |
| FontDrawCode | fontmgr.c | 536 | 84.70%, wip/FontDrawCode c37fee6 |
| FontDrawStringCenterMtx | fontmgr.c | 828 | 81.91%, wip/FontDrawStringCenterMtx 2aaa708 |
| FontGetMessageWidthLine | fontmgr.c | 848 | 93.29%, wip/FontGetMessageWidthLine 1adebeb |
| FontDrawStringVecPitch | fontmgr.c | 968 | 84.12%, wip/FontDrawStringVecPitch d6fd154 |
| FontDrawStringMtx | fontmgr.c | 1024 | 92.30%, wip/FontDrawStringMtx 9caa5c0 |
| _JUTFont_DrawPos | fontmgr.c | 1192 | 51.50%, wip/_JUTFont_DrawPos 86501a7 |
| FontDrawMessageMtx | fontmgr.c | 1928 | 79.92%, wip/FontDrawMessageMtx c2523bc |
| func_8002a03c | mobjdrv.c | 128 | 63.28%, wip/func_8002a03c 93344c2 |
| func_8002a0bc | mobjdrv.c | 148 | 95.54%, wip/func_8002a0bc 7d8cc46 |
| func_8002d914 | mobjdrv.c | 168 | 84.98%, wip/func_8002d914 0b6edd7 |
| mobjNameToPtr | mobjdrv.c | 180 | 96.96%, wip/mobjNameToPtr c766d11 |
| func_8002ea54 | mobjdrv.c | 184 | 93.04%, wip/func_8002ea54 d25654e |
| func_8002a258 | mobjdrv.c | 196 | 76.06%, wip/func_8002a258 45696a5 |
| func_8002a31c | mobjdrv.c | 216 | 84.83%, wip/func_8002a31c 8ef6db6 |
| mobjSetPosition | mobjdrv.c | 256 | 97.86%, wip/mobjSetPosition b115921 |
| func_80029e50 | mobjdrv.c | 492 | 90.15%, wip/func_80029e50 de523d7 |
| func_8002eb60 | mobjdrv.c | 544 | 98.59%, wip/func_8002eb60 ffe6c52 |
| func_8002e278 | mobjdrv.c | 592 | 80.94%, wip/func_8002e278 8af3eb2 |
| func_8002d2c0 | mobjdrv.c | 672 | 96.85%, wip/func_8002d2c0 889f1a6 |
| func_8002dfc4 | mobjdrv.c | 692 | 94.90%, wip/func_8002dfc4 b02af28 |
| mobjEntry | mobjdrv.c | 724 | 84.39%, wip/mobjEntry 835135e |
| func_8002cfcc | mobjdrv.c | 756 | 84.14%, wip/func_8002cfcc 0b75e04 |
| mobjCalcMtx | mobjdrv.c | 1008 | 99.97%, wip/mobjCalcMtx 27f5d3e |
| func_8002d9bc | mobjdrv.c | 1240 | 92.97%, wip/func_8002d9bc bec709d |
| func_80054784 | cam_shift.c | 28 | 92.86%, wip/func_80054784 f108925 |
| func_80054080 | cam_shift.c | 1796 | 84.23%, wip/func_80054080 c4d0217 |
| func_801a5418 | himo.c | 1052 | 85.49%, wip/func_801a5418 a6c8c54 |
| func_801a5834 | himo.c | 1432 | 94.06%, wip/func_801a5834 8eb4ff1 |
| func_800e07bc | evt_cam.c | 212 | 82.55%, wip/func_800e07bc 0518e3d |
| func_800e0a84 | evt_cam.c | 212 | 97.42%, wip/func_800e0a84 61bc79d |
| func_800eb15c | evt_hit.c | 764 | 91.75%, wip/func_800eb15c f51729a |
| evt_door_flag_onoff | evt_door.c | 128 | 97.03%, wip/evt_door_flag_onoff 646fb8e |
| func_800e32a0 | evt_door.c | 156 | 97.18%, wip/func_800e32a0 43b6118 |
| func_800e3f74 | evt_door.c | 160 | 79.75%, wip/func_800e3f74 5dffc1a |
| func_800e45c8 | evt_door.c | 196 | 93.73%, wip/func_800e45c8 84524c3 |
| func_800e4014 | evt_door.c | 204 | 34.67%, wip/func_800e4014 4767534 |
| evt_door_add_map_door_desc_to_unk_mask | evt_door.c | 212 | 97.92%, wip/evt_door_add_map_door_desc_to_unk_mask d507c0b |
| func_800e1e38 | evt_door.c | 252 | 82.52%, wip/func_800e1e38 23ffbe7 |
| func_800e2500 | evt_door.c | 268 | 93.54%, wip/func_800e2500 ea865f5 |
| evt_door_enable_disable_map_door_desc | evt_door.c | 492 | 94.42%, wip/evt_door_enable_disable_map_door_desc eb1bd80 |
| evt_door_set_map_door_descs | evt_door.c | 496 | 96.77%, wip/evt_door_set_map_door_descs 347743d |
| evt_door_enable_disable_door_desc | evt_door.c | 624 | 97.85%, wip/evt_door_enable_disable_door_desc 70fe94e |
| evt_door_set_dokan_descs | evt_door.c | 636 | 99.96%, wip/evt_door_set_dokan_descs 8c43b5b |
| evt_door_enable_disable_dokan_desc | evt_door.c | 720 | 96.67%, wip/evt_door_enable_disable_dokan_desc c01adfb |
| func_800e3b60 | evt_door.c | 916 | 96.72%, wip/func_800e3b60 1ef4f07 |
| func_800524d0 | cam_road.c | 612 | 98.80%, wip/func_800524d0 324d390 |
| mobj_blk_decideItem | evt_mobj.c | 308 | 84.34%, wip/mobj_blk_decideItem de9d148 |
| evt_mobj_thako | evt_mobj.c | 484 | 96.24%, wip/evt_mobj_thako edaa2b3 |
| evt_mobj_kaze | evt_mobj.c | 720 | 98.89%, wip/evt_mobj_kaze 2e3e033 |
| func_800f9b14 | evt_mobj.c | 732 | 99.96%, wip/func_800f9b14 581b320 |
| mobj_sui_15 | evt_mobj.c | 788 | 99.57%, wip/mobj_sui_15 4c2bad9 |
| seqGameReadConnectedMapNames | seq_game.c | 516 | 97.83%, wip/seqGameReadConnectedMapNames a017289 |
| seqGamePreloadConnectedMaps | seq_game.c | 972 | 97.74%, wip/seqGamePreloadConnectedMaps bb5ed87 |
| wiiDvdCheckThread | spmario.c | 1064 | 99.96%, wip/wiiDvdCheckThread 2609847 |
| spmarioInit | spmario.c | 1788 | 98.69%, wip/spmarioInit 1d023fe |
| gxsubDrawQuadGradient | gxsub.c | 536 | 89.03%, wip/gxsubDrawQuadGradient 31cc864 |
| func_80237a10 | spmario_snd.c | 56 | 85.71%, wip/func_80237a10 6100d01 |
| spsndUnpause | spmario_snd.c | 144 | 86.67%, wip/spsndUnpause f3e73db |
| func_802380b8 | spmario_snd.c | 404 | 97.57%, wip/func_802380b8 1344b58 |
| spsndInit | spmario_snd.c | 664 | 99.85%, wip/spsndInit a577658 |
| spsndENVMain | spmario_snd.c | 836 | 94.26%, wip/spsndENVMain da8794d |
| spsndENVOn_f_d | spmario_snd.c | 1072 | 97.17%, wip/spsndENVOn_f_d e59b2a1 |
| spsndBGMOn_f_d | spmario_snd.c | 1124 | 95.96%, wip/spsndBGMOn_f_d 16eb2e2 |
| func_80237bd0 | spmario_snd.c | 1256 | 97.72%, wip/func_80237bd0 2938148 |
| func_80238b04 | spmario_snd.c | 1484 | 95.83%, wip/func_80238b04 9d8bb8e |
| lightInit | lightdrv.c | 436 | 97.94%, wip/lightInit 2f2f4a8 |
| lightEntry | lightdrv.c | 816 | 90.45%, wip/lightEntry d6afeeb |
| func_8005bf08 | dispdrv.c | 84 | 89.29%, wip/func_8005bf08 c92715a |
| func_8005bd04 | dispdrv.c | 468 | 89.87%, wip/func_8005bd04 296b698 |
| func_8005b60c | dispdrv.c | 1784 | 99.22%, wip/func_8005b60c b2d1a1d |
| func_80063aa4 | envdrv.c | 1148 | 99.98%, wip/func_80063aa4 b6a5c39 |
| func_80064014 | envdrv.c | 1700 | 98.24%, wip/func_80064014 b670850 |
| fadeEntry | fadedrv.c | 2040 | 99.58%, wip/fadeEntry 6c33d01 |
| func_80077240 | imgdrv.c | 1056 | 99.95%, wip/func_80077240 7088803 |
| func_80075554 | imgdrv.c | 1516 | 99.88%, wip/func_80075554 eea0966 |
| iconGetTexObj | icondrv.c | 400 | 88.23%, wip/iconGetTexObj 8f2567c |
| iconEntry | icondrv.c | 668 | 99.58%, wip/iconEntry f01db2e |
| iconEntry2D | icondrv.c | 668 | 99.82%, wip/iconEntry2D 00ce4f8 |
| iconNumberDispGx | icondrv.c | 1324 | 92.48%, wip/iconNumberDispGx c0690d5 |
| func_800930d4 | eff_zunbaba.c | 300 | 94.40%, wip/func_800930d4 66d4832 |
| func_80094020 | eff_spm_get.c | 388 | 97.16%, wip/func_80094020 ec7c420 |
| func_80094274 | eff_spm_get.c | 936 | 92.45%, wip/func_80094274 eb9fcc3 |
| func_80093c34 | eff_spm_get.c | 1004 | 84.60%, wip/func_80093c34 72c1ed3 |
| extLoadTexture | extdrv.c | 296 | 93.22%, wip/extLoadTexture 2042906 |
| func_8004f5f0 | bgdrv.c | 100 | 94.52%, wip/func_8004f5f0 408d668 |
| func_8004e4b0 | bgdrv.c | 344 | 96.16%, wip/func_8004e4b0 9df894e |
| func_8004e10c | bgdrv.c | 932 | 97.34%, wip/func_8004e10c c5d485c |
| bgMain | bgdrv.c | 1160 | 99.19%, wip/bgMain c916243 |
| func_80092674 | eff_spm_recovery.c | 644 | 99.08%, wip/func_80092674 d47b4b8 |
| func_80091dc4 | eff_spm_recovery.c | 1032 | 94.95%, wip/func_80091dc4 4c15c1f |
| func_80061a34 | effdrv.c | 16 | 97.50%, wip/func_80061a34 fedac2d |
| func_80061eb8 | effdrv.c | 1344 | 94.68%, wip/func_80061eb8 3786ae1 |
| shadowGetDepthShadowColor | shadowdrv.c | 148 | 94.32%, wip/shadowGetDepthShadowColor 4c401b4 |
| shadowEntry | shadowdrv.c | 364 | 88.69%, wip/shadowEntry b6a30c3 |
| shadowEntryMode | shadowdrv.c | 368 | 85.18%, wip/shadowEntryMode 8caff71 |
| cylinder | shadowdrv.c | 424 | 99.98%, wip/cylinder 4eba399 |
| depthShadowEnd | shadowdrv.c | 492 | 94.60%, wip/depthShadowEnd 34c4b38 |
| projShadowEnd | shadowdrv.c | 564 | 93.56%, wip/projShadowEnd 86e69b2 |
| shadowCharShadowDisp_Collision | shadowdrv.c | 628 | 88.99%, wip/shadowCharShadowDisp_Collision 01250b4 |
| cylinderShadowDraw | shadowdrv.c | 860 | 95.47%, wip/cylinderShadowDraw 76b66d4 |
| shadowDisp | shadowdrv.c | 1688 | 96.00%, wip/shadowDisp 6d08af5 |
| func_80069284 | framedrv.c | 176 | 95.34%, wip/func_80069284 f2d5756 |
| func_8006966c | framedrv.c | 192 | 81.23%, wip/func_8006966c d90b2f2 |
| func_8006972c | framedrv.c | 192 | 85.21%, wip/func_8006972c 7e4ec61 |
| func_800691c0 | framedrv.c | 196 | 95.92%, wip/func_800691c0 dacc438 |
| func_8006958c | framedrv.c | 224 | 93.00%, wip/func_8006958c 56ce554 |
| func_80069334 | framedrv.c | 236 | 89.66%, wip/func_80069334 ffa81c6 |
| func_80069a48 | framedrv.c | 324 | 79.48%, wip/func_80069a48 854860f |
| func_80069420 | framedrv.c | 364 | 46.42%, wip/func_80069420 572aa96 |
| func_800698ac | framedrv.c | 412 | 96.85%, wip/func_800698ac c8349dc |
| func_80068e60 | framedrv.c | 496 | 87.40%, wip/func_80068e60 f1b2e10 |
| func_8006a1b0 | framedrv.c | 508 | 83.13%, wip/func_8006a1b0 ba8b523 |
| func_80068b84 | framedrv.c | 688 | 97.93%, wip/func_80068b84 6d19b64 |
| func_80068358 | framedrv.c | 944 | 97.64%, wip/func_80068358 8760929 |
| func_80067c94 | framedrv.c | 1040 | 83.83%, wip/func_80067c94 3708191 |
| func_80068708 | framedrv.c | 1148 | 89.78%, wip/func_80068708 30313e5 |
| func_80069b8c | framedrv.c | 1572 | 81.69%, wip/func_80069b8c 03b6c6b |
| func_8005fab0 | eff_sub.c | 40 | 76.30%, wip/func_8005fab0 4319521 |
| func_8005fad8 | eff_sub.c | 40 | 76.30%, wip/func_8005fad8 75b82dc |
| func_8005f9e8 | eff_sub.c | 92 | 69.35%, wip/func_8005f9e8 f6ad709 |
| func_8005fb00 | eff_sub.c | 92 | 78.70%, wip/func_8005fb00 2c913e2 |
| func_80060bc8 | eff_sub.c | 144 | 90.00%, wip/func_80060bc8 5476f2a |
| func_8005ff78 | eff_sub.c | 180 | 94.11%, wip/func_8005ff78 47beef2 |
| func_8005fe84 | eff_sub.c | 244 | 95.41%, wip/func_8005fe84 9fae37a |
| func_8005f82c | eff_sub.c | 432 | 89.58%, wip/func_8005f82c 1354038 |
| func_8005fc64 | eff_sub.c | 544 | 97.42%, wip/func_8005fc64 d55beee |
| func_80060cf4 | eff_sub.c | 1240 | 92.58%, wip/func_80060cf4 90812eb |
| func_8005f1a8 | eff_sub.c | 1668 | 62.41%, wip/func_8005f1a8 148d4d9 |
| func_8001e308 | ac_pendulum_crane_timing.c | 100 | 82.60%, wip/func_8001e308 111ff90 |
| func_8001e5f0 | ac_pendulum_crane_timing.c | 172 | 96.98%, wip/func_8001e5f0 5487bc0 |
| func_80024da4 | ac_timing_hold.c | 92 | 81.30%, wip/func_80024da4 4ac0352 |
| func_8002507c | ac_timing_hold.c | 232 | 94.31%, wip/func_8002507c 4df54ae |
| func_80024e00 | ac_timing_hold.c | 620 | 98.03%, wip/func_80024e00 7dac019 |
| func_80022510 | ac_crane_timing.c | 128 | 70.62%, wip/func_80022510 1918291 |
| func_80022994 | ac_crane_timing.c | 416 | 88.38%, wip/func_80022994 97c48e8 |
| func_80022590 | ac_crane_timing.c | 1012 | 98.77%, wip/func_80022590 cfc1fa6 |
| func_8024a6a8 | evt_search.c | 52 | 78.08%, wip/func_8024a6a8 f403141 |
| func_8024a7c4 | evt_search.c | 1312 | 86.12%, wip/func_8024a7c4 9ff5757 |
| func_8001da88 | ac_shake_timing.c | 152 | 68.26%, wip/func_8001da88 93a7937 |
| func_8001df38 | ac_shake_timing.c | 976 | 82.15%, wip/func_8001df38 4b4835c |
| func_8001db20 | ac_shake_timing.c | 1032 | 69.16%, wip/func_8001db20 c5460bb |
| func_80024b10 | ac_timing_button.c | 660 | 92.18%, wip/func_80024b10 322f1b2 |
| func_800244e8 | ac_timing_button.c | 1560 | 97.76%, wip/func_800244e8 3730a3a |
| func_80022b34 | ac_signal_timing.c | 824 | 85.61%, wip/func_80022b34 f06226d |
| func_800230ac | ac_signal_timing.c | 1536 | 82.72%, wip/func_800230ac 8794624 |
| func_802412d0 | ac_shake.c | 300 | 92.19%, wip/func_802412d0 5c130f5 |
| func_80240f3c | ac_shake.c | 916 | 79.46%, wip/func_80240f3c 4a95221 |
| func_80240884 | ac_shake.c | 1648 | 99.28%, wip/func_80240884 82ffc4d |
| func_8002412c | ac_target_row.c | 168 | 55.57%, wip/func_8002412c 68b2b03 |
| func_800236ac | ac_target_row.c | 260 | 84.15%, wip/func_800236ac 57e43ab |
| func_800241d4 | ac_target_row.c | 616 | 98.67%, wip/func_800241d4 5419bba |
| func_80023d04 | ac_target_row.c | 1048 | 99.96%, wip/func_80023d04 c502184 |
| func_8003ec24 | acdrv.c | 544 | 99.64%, wip/func_8003ec24 b5912dd |
| acEntry | acdrv.c | 592 | 86.41%, wip/acEntry 20c8fda |
| acMain | acdrv.c | 1348 | 98.00%, wip/acMain 6f4a51b |
| func_8004077c | acdrv.c | 1584 | 92.59%, wip/func_8004077c 3490a83 |
| func_80040eb4 | acdrv.c | 1752 | 97.32%, wip/func_80040eb4 94795e9 |
| func_8001f238 | ac_scissor.c | 268 | 95.54%, wip/func_8001f238 c2eb17f |
| func_8001e69c | ac_scissor.c | 304 | 95.42%, wip/func_8001e69c e346a50 |
| func_800221f8 | ac_scissor.c | 528 | 86.34%, wip/func_800221f8 d432f2f |
| func_8001f014 | ac_scissor.c | 548 | 90.39%, wip/func_8001f014 cead51f |
| func_800209e0 | ac_scissor.c | 604 | 98.74%, wip/func_800209e0 ccf1e4c |
| func_80021570 | ac_scissor.c | 1216 | 98.05%, wip/func_80021570 ec34dc5 |
| func_80020c3c | ac_scissor.c | 1860 | 95.78%, wip/func_80020c3c 6e1815f |
| func_80242d7c | search.c | 72 | 75.00%, wip/func_80242d7c 2e0a583 |
| func_80242f3c | search.c | 100 | 73.20%, wip/func_80242f3c f8949f4 |
| func_802497e8 | search.c | 200 | 97.26%, wip/func_802497e8 b5523c0 |
| func_80243ae4 | search.c | 456 | 90.82%, wip/func_80243ae4 68d82f8 |
| func_802498f4 | search.c | 456 | 90.70%, wip/func_802498f4 b3ab211 |
| func_80243cac | search.c | 696 | 79.22%, wip/func_80243cac 7a820ef |
| func_8024602c | search.c | 1200 | 95.15%, wip/func_8024602c 23b627a |
| func_80243f64 | search.c | 2012 | 94.35%, wip/func_80243f64 9293788 |
| func_80c486bc | relf_01.c | 60 | 93.33%, wip/func_80c486bc 4378d06 |
| func_80c486f8 | relf_01.c | 60 | 93.33%, wip/func_80c486f8 3902ffa |
| func_80c46554 | relf_01.c | 92 | 99.87%, wip/func_80c46554 b2ec26a |
| func_80c474dc | relf_01.c | 84 | 97.10%, wip/func_80c474dc 59db36d |
| func_80c47808 | relf_01.c | 104 | 92.12%, wip/func_80c47808 00a744a |
| func_80c48390 | relf_01.c | 104 | 99.99%, wip/func_80c48390 ea670b3 |
| func_80c48654 | relf_01.c | 104 | 99.99%, wip/func_80c48654 bf25e1b |
| textureGroupEntry | animdrv.c | 320 | 99.62%, wip/textureGroupEntry e8919be |
| animSetMaterial_ChangeTexture | animdrv.c | 324 | 95.99%, wip/animSetMaterial_ChangeTexture 6585dcc |
| animPoseSetEffect | animdrv.c | 1412 | 99.58%, wip/animPoseSetEffect de4ea6c |
| animSetMaterial_Texture | animdrv.c | 1644 | 98.80%, wip/animSetMaterial_Texture 40f8768 |
| func_80c45c78 | relf_01.c | 116 | 96.38%, wip/func_80c45c78 a41aa7a |
| func_80c45dd4 | relf_01.c | 128 | 98.12%, wip/func_80c45dd4 d103e9a |
| func_80c46d94 | relf_01.c | 128 | 81.66%, wip/func_80c46d94 5e15aa8 |
| func_80c47530 | relf_01.c | 132 | 90.55%, wip/func_80c47530 f2372ee |
| func_80c45bdc | relf_01.c | 144 | 99.99%, wip/func_80c45bdc 8c0024a |
| func_80c46148 | relf_01.c | 164 | 89.88%, wip/func_80c46148 1523c7b |
| func_80c461ec | relf_01.c | 172 | 87.67%, wip/func_80c461ec 8481699 |
| func_80c475b4 | relf_01.c | 208 | 88.00%, wip/func_80c475b4 cc9807f |
| func_80c47f50 | relf_01.c | 484 | 98.35%, wip/func_80c47f50 d18aa34 |
| func_80c48188 | relf_01.c | 388 | 98.97%, wip/func_80c48188 9f6f8e0 |
| func_80c487dc | relf_02.c | 356 | 86.57%, wip/func_80c487dc c4891ec |
| func_80c49308 | relf_02.c | 104 | 84.62%, wip/func_80c49308 e250727 |
| func_80c495fc | relf_02.c | 140 | 89.83%, wip/func_80c495fc fc0ac7c |
| func_80075554 | imgdrv.c | 1516 | 99.91%, wip/func_80075554-2 fa1f09f |
| cam3dMain | camdrv.c | 4688 | 99.65%, wip/cam3dMain-2 56b4aae |
| animPoseEntry | animdrv.c | 2380 | 94.66%, wip/animPoseEntry 378f6ae |
| fadeEntry | fadedrv.c | 2040 | 99.58%, wip/fadeEntry-2 d4165dc |
| FontDrawMessageMtx | fontmgr.c | 1928 | 99.26%, wip/FontDrawMessageMtx-2 1150fd6 |
| _JUTFont_DrawPos | fontmgr.c | 1192 | 74.41%, wip/_JUTFont_DrawPos-2 f1bd6a6 |
| FontGetMessageWidthLine | fontmgr.c | 848 | 96.66%, wip/FontGetMessageWidthLine-2 c0832bc |
| HSV2RGB | fontmgr.c | 496 | 67.70%, wip/HSV2RGB-2 ffdb557 |
| JUTFont_CodeToGlyph | fontmgr.c | 368 | 93.70%, wip/JUTFont_CodeToGlyph-2 8b1f55b |
| FontDrawStart | fontmgr.c | 224 | 72.62%, wip/FontDrawStart-2 cd64bfa |
| FontDrawColor | fontmgr.c | 156 | 38.15%, wip/FontDrawColor-2 6fac6b7 |
| marioInit | mario.c | 788 | 99.22%, wip/marioInit-2 a9a1d19 |
| gxsubDrawQuadGradient | gxsub.c | 536 | 88.88%, wip/gxsubDrawQuadGradient-2 778e0c9 |
| lightInit | lightdrv.c | 436 | 97.94%, wip/lightInit-2 91fdeb5 |
| _JUTFont_DrawPos | fontmgr.c | 1192 | 75.97%, wip/_JUTFont_DrawPos-3 13317e9 |
| FontDrawStart | fontmgr.c | 224 | 95.89%, wip/FontDrawStart-3 f89a2a5 |
| mapSetMaterialTev | mapdrv.c | 10212 | 98.33%, wip/mapSetMaterialTev-2 de31459 |
| mapLoad | mapdrv.c | 8840 | 71.35%, wip/mapLoad-2 6ee81da |
| mapLoad | mapdrv.c | 8840 | 99.67%, wip/mapLoad-3 9a452e8 |
| mapSetMaterial | mapdrv.c | 1800 | 99.99%, wip/mapSetMaterial-2 f1e95c0 |
| marioReInit | mario.c | 2140 | 95.43%, wip/marioReInit-2 4a731c9 |
| func_8017e880 | seq_load_sub.c | 9296 | 99.65%, wip/func_8017e880 28f3c43 |
| marioReInit | mario.c | 2140 | 95.43%, wip/marioReInit-3 0aed2cf |
| renderProc | animdrv.c | 3420 | 89.74%, wip/renderProc 7bc0fad |
| renderProc | animdrv.c | 3420 | 90.27%, wip/renderProc-2 3ec99d9 |
| msgAnalize | msgdrv.c | 6800 | 97.52%, wip/msgAnalize 4cece8a |
| msgDisp | msgdrv.c | 3276 | 95.36%, wip/msgDisp 18ff15a |
| msgWindow_disp | msgdrv.c | 2024 | 98.25%, wip/msgWindow_disp-2 2cf10e9 |
| selectWindow_Disp | msgdrv.c | 568 | 98.53%, wip/selectWindow_Disp-2 18fc9e6 |
| hudDisp | hud.c | 3612 | 99.38%, wip/hudDisp ea7c484 |
| func_8019b0dc | hud.c | 3496 | 98.87%, wip/func_8019b0dc c8a1919 |
| func_8006a3ac | framedrv.c | 2544 | 99.98%, wip/func_8006a3ac d237b80 |
| func_80067c94 | framedrv.c | 1040 | 96.22%, wip/func_80067c94-2 d905802 |
| func_8006a1b0 | framedrv.c | 508 | 99.96%, wip/func_8006a1b0-2 08c2e5b |
| func_80069a48 | framedrv.c | 324 | 79.67%, wip/func_80069a48-2 ce22d23 |
| func_800513d0 | cam_road.c | 3464 | 98.50%, wip/func_800513d0 2afe24a |
| func_80050684 | cam_road.c | 3172 | 98.31%, wip/func_80050684 f4ef8b3 |
| mapLoad | mapdrv.c | 8840 | 99.79%, wip/mapLoad-4 ff79e24 |
| hudDisp | hud.c | 3612 | 99.38%, wip/hudDisp-2 31d9873 |
| hudDisp | hud.c | 3612 | 99.61%, wip/hudDisp-3 d385e2f |
| msgAnalize | msgdrv.c | 6800 | 99.54%, wip/msgAnalize-2 8dfac14 |
| func_801bce2c | npcdrv.c | 1664 | 99.95%, wip/func_801bce2c-2 3cc3d4a |
| func_801b5214 | npcdrv.c | 1120 | 99.96%, wip/func_801b5214-2 9752d34 |
| npcDelete | npcdrv.c | 872 | 99.86%, wip/npcDelete-3 d39a542 |
| npcDelete | npcdrv.c | 872 | -%, wip/npcDelete-4 8255561 |
| npcDispSub | npcdrv.c | 740 | 99.89%, wip/npcDispSub-2 a7be029 |
| npcDelete | npcdrv.c | 872 | 99.86%, wip/npcDelete-5 cd53bb3 |
| npcDispSub | npcdrv.c | 740 | 99.89%, wip/npcDispSub-3 59e11be |
<!-- retry-end -->

- `seq_game.c`: `loadMapdataBin` is exact only with a made-up helper `seqGameStringPoolPad()` (holds the string "p_wii_" in place). Remove it once the earlier function using that string is decompiled, and before linking the file.
- Replay 1 (2026-12-08, `dolphin-test-plan.md` section 16): check these wip versions for real bugs first: `func_800e1e38`, `mobj_blk_decideItem`, `func_800e4014` (possible wrong call).
- `spmario_snd.c`: `_spsndSFXOn` is exact but names its two bubble sounds as `lbl_80344238+0x20c/0x21c`; replace with real string literals before linking the file.
- `spmario_snd.c`: its hybrid crashes at boot even with the near-misses as assembly (replay 3, `dolphin-test-plan.md` section 18). Investigate before trusting or linking it.
- `dispdrv.c`, before ever linking: `dispSetCurScissor`/`dispSetScissor` use `lbl_80327220` instead of string literals; `dispEntry` hides the header prototype with `#define dispEntry dispEntry_header` (s32 vs s8 renderMode).
- `offscreen.c`, `dispdrv.c`, `fadedrv.c`: variables declared in our C duplicate the original ones (`hybrid_check.py` `DUP` lines); fix the declarations before replaying or linking them.
- `imgdrv.c`, `icondrv.c`: same `DUP` variable problem as replay 4 (section 20). Worth one fix pass over all five files: our C should use the original variables.

- `shadowCharShadowInit` (shadowdrv.c, `wip/shadowCharShadowInit`): matches alone, but then the compiler inlines it into `shadowInit`. `dont_inline` around either function and `never_inline` all failed (65% / 24% / build error). Cleanup retry: find the original function order or flags.

- `shadowEntry` (shadowdrv.c, `wip/shadowEntry`, 88.69%): **wrong behaviour**, replay 7 froze the game with it (invalid memory read/write). Do not use it in any hybrid until fixed; compare its logic with the original.

- Replay 8 (2026-12-12): near-misses `func_800680a4`, `func_80068358`, `func_80068e60`, `func_800691c0` (framedrv), `func_8005bf88`,
  `func_8005f82c` (eff_sub) and `func_8001e5f0` (ac_pendulum_crane_timing) broke their hybrids (freeze or zeroed values); which one
  is not isolated. Do not use these in a hybrid until bisected. See `dolphin-test-plan.md` section 23.

## relF cleanup retries paused (2026-12-21)
relF is paused until the first map change (`boot-path.md`). Session C (cleanup) skips every relF wip: `func_80c47310` (97.01% line, 2 lines; its wip no longer cherry-picks onto `cleanup/work`, conflict in `rel/relf_01.c`), `func_80ca9864` (relf_04, 1 line) and the other relf_01 near-misses. Resume them when relF restarts.

## NW4R sound: after the first map (2026-12-22)
`func_802f47f4` (AX manager constructor, 0x4A0), `func_802f4c94`, `func_802f4cb4`, `func_802f4d0c`, `func_802f4d70` (its helpers, singleton setup, destructor), `func_802f4de8` (init, AX callbacks), `func_802f4ebc`, `func_802f4f28` (fade/update): NW4R sound (`snd::detail`, AX), not decompiled. The first milestones are silent (`spsnd*` stubbed), so they do not run on the 3DS. Do them after the first map.

## relF preparation (2026-12-22, session A)
- `func_80c46d94` (relf_01) exact on master (`b2ea86636`): floats `lbl_80cacf60[12]`/`[13]` and the string `lbl_80cacbe0 + 0x29c` from the original pool, not literals.
- `func_80c47310` (99.85%, only the f29/f30 numbering of the `fmadds` result) and `func_80c48734` (98.69%, pool base r5 vs r6 and the two index temps; hi/lo order and an index variable tried): rebased onto master on `wip/func_80c47310-2` and `wip/func_80c48734-2` (pushed), functionally complete. The older `wip/` branches no longer apply.
- relf_00 (5/5 exact), relf_01 (39/53), relf_02 (18/715), relf_03 (0/230, mostly huge): all four build and are queued (`phase3_queue.py next relf_0N.c`: relf_02 batch 20/599, relf_03 batch 1/185). **relf_00 cannot be flipped to `Matching`** although all 5 functions are exact: with the flip the link fails (`Failed to find symbol lbl_80caa0c0 in any module`), because a Matching unit takes its `.rodata`/`.data` (0xFD0 + 0x2DE0 bytes of the unit's split) from C, and that data is event scripts and tables, not strings. Same for every relF unit with data in its split. A fix needs the data in separate asm-only splits (`relf_00.c` keeping only `.text`); not done, relF stays NonMatching and is judged by `check_matches`/`check_values`.

## relf_03 `_prolog` (2026-12-22, session A)
The 3DS map table comes from session D's extractor (see `notes/relf-data-split.md`, "relf_03 `_prolog` is a table"). `_prolog` itself (16,916 B) can be decompiled later as **generated C in 1-2 builds**: 468 identical `if ((p = mapDataPtr(lbl_80cf0600 + 7*k)) != 0) p->initScript = &<target>;` blocks plus the `_ctors` loop, generated from the layout in that note (names only by pool offset, targets only as `extern` labels, no game text). Do it once `relf_03` is close to linking; until then it gains nothing.
