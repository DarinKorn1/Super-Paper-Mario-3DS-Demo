# Phase 3 log (EU0)

Rows 1-852 are in `notes/archive/phase3-results.md`. **Append only** (`python -I notes/tools/log_row.py`); never read this file whole.

| # | File | Function | Size class | Bytes | Matched | Match % | Attempts | Commit / branch | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 853 | mario_hit.c | func_80138b38 | huge | 4764 | deferred | 98.97 | - | wip/func_80138b38 4e08070 | huge: stub on master, WIP branch has 98.97% (committed 2026-11-20, logged 2026-11-25) |
| 854 | evt_npc.c | evt_npc_walk_to | huge | 2280 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 855 | evt_npc.c | func_8010ac50 | huge | 2304 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 856 | mario_status.c | func_80154f3c | huge | 4320 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 857 | mario_status.c | func_8015c43c | huge | 2068 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 858 | mario_status.c | func_8015f104 | huge | 3440 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 859 | mario_status.c | func_801624b8 | huge | 4636 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 860 | mario_status.c | func_8016571c | huge | 3560 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 861 | mario_status.c | func_80168378 | huge | 7712 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 862 | mario_status.c | func_80154c80 | tiny | 4 | yes | 100 | 1 | f2b5718 | matched first build |
| 863 | mario_status.c | func_80154c84 | tiny | 4 | yes | 100 | 1 | f2b5718 | matched first build |
| 864 | mario_status.c | func_80158644 | tiny | 4 | yes | 100 | 1 | f2b5718 | matched first build |
| 865 | mario_status.c | func_80161b74 | tiny | 4 | yes | 100 | 1 | f2b5718 | matched first build |
| 866 | mario_status.c | func_8016c0ac | tiny | 8 | yes | 100 | 1 | f2b5718 | matched first build |
| 867 | mario_status.c | func_80164028 | tiny | 16 | yes | 100 | 1 | f2b5718 | matched first build |
| 868 | mario_status.c | func_80164038 | tiny | 16 | yes | 100 | 1 | f2b5718 | matched first build |
| 869 | mario_status.c | func_80162014 | tiny | 24 | yes | 100 | 1 | f2b5718 | matched first build |
| 870 | mario_status.c | func_801599f8 | tiny | 28 | yes | 100 | 1 | f2b5718 | matched first build |
| 871 | mario_status.c | func_80158930 | tiny | 40 | yes | 100 | 1 | f2b5718 | matched first build |
| 872 | mario_status.c | func_8016a76c | tiny | 40 | yes | 100 | 3 | 05b72e0 | two compile errors first (missing prototypes, unused param); then matched |
| 873 | mario_status.c | func_801571bc | tiny | 44 | yes | 100 | 3 | 05b72e0 | two compile errors first (missing prototypes, unused param); then matched |
| 874 | mario_status.c | func_80157420 | tiny | 44 | yes | 100 | 3 | 05b72e0 | two compile errors first (missing prototypes, unused param); then matched |
| 875 | mario_status.c | func_80157ff0 | tiny | 44 | yes | 100 | 3 | 05b72e0 | two compile errors first (missing prototypes, unused param); then matched |
| 876 | mario_status.c | func_8016ccc0 | tiny | 44 | yes | 100 | 3 | 05b72e0 | two compile errors first (missing prototypes, unused param); then matched |
| 877 | mario_status.c | func_80157cac | tiny | 48 | yes | 100 | 3 | 05b72e0 | two compile errors first (missing prototypes, unused param); then matched |
| 878 | mario_status.c | func_80160914 | tiny | 48 | yes | 100 | 3 | 05b72e0 | two compile errors first (missing prototypes, unused param); then matched |
| 879 | mario_status.c | func_801669ac | tiny | 52 | yes | 100 | 3 | 05b72e0 | two compile errors first (missing prototypes, unused param); then matched |
| 880 | mario_status.c | func_80167298 | tiny | 52 | yes | 100 | 3 | 05b72e0 | two compile errors first (missing prototypes, unused param); then matched |
| 881 | mario_status.c | func_80160010 | tiny | 56 | yes | 100 | 3 | 05b72e0 | two compile errors first (missing prototypes, unused param); then matched |
| 882 | mario_status.c | func_801644d8 | tiny | 60 | yes | 100 | 2 | cdbfdfb | separate early-return ifs gave bltlr/bgelr |
| 883 | mario_status.c | func_8015ea78 | tiny | 64 | yes | 100 | 4 | cdbfdfb | 2.0f * n / 4.0f + 1.0f gave fmadds operand order; one failed compile in variants |
| 884 | mario_status.c | func_8016c608 | tiny | 64 | yes | 100 | 1 | cdbfdfb | matched first try |
| 885 | mario_status.c | func_80166968 | small | 68 | yes | 100 | 1 | 1226121 | early return then compare subMotionId |
| 886 | mario_status.c | func_8015eab8 | small | 72 | yes | 100 | 1 | 1226121 | 25 * (2n/4 + 1) |
| 887 | mario_status.c | func_8015eb00 | small | 72 | yes | 100 | 1 | 1226121 | same body as func_8015eab8 |
| 888 | mario_status.c | func_80163fe0 | small | 72 | yes | 100 | 1 | 1226121 | padded overlay struct; plain statements |
| 889 | mario_status.c | func_80164320 | small | 76 | yes | 100 | 1 | 1226121 | unused marioGetPtr call, three returns |
| 890 | mario_status.c | func_8016c648 | small | 76 | yes | 100 | 2 | c3cc7e7 | straight early returns; first build missing prototypes |
| 891 | mario_status.c | func_80157ab4 | small | 80 | yes | 100 | 2 | c3cc7e7 | overlay struct arg with work pointer at 0xc |
| 892 | mario_status.c | func_8016bba4 | small | 80 | yes | 100 | 2 | c3cc7e7 | return !(x > 30.0f) |
| 893 | mario_status.c | func_801576b4 | small | 84 | yes | 100 | 2 | c3cc7e7 | same shape as func_80157ab4 |
| 894 | mario_status.c | func_80166ae0 | small | 84 | yes | 100 | 2 | c3cc7e7 | range check with explicit return 1/0 |
| 895 | mario_status.c | func_801672cc | small | 84 | yes | 100 | 2 | 2a2b76e | straightforward; first build failed on missing prototypes |
| 896 | mario_status.c | func_80164514 | small | 88 | yes | 100 | 2 | 2a2b76e | straightforward; first build failed on missing prototypes |
| 897 | mario_status.c | func_80156660 | small | 92 | yes | 100 | 2 | 2a2b76e | straightforward; first build failed on missing prototypes |
| 898 | mario_status.c | func_80156894 | small | 92 | yes | 100 | 2 | 2a2b76e | straightforward; first build failed on missing prototypes |
| 899 | mario_status.c | func_80156ac8 | small | 92 | yes | 100 | 2 | 2a2b76e | straightforward; first build failed on missing prototypes |
| 900 | mario_status.c | func_80156cfc | small | 92 | yes | 100 | 1 | 6a6f403 | matched first build; status apply / status list lookup |
| 901 | mario_status.c | func_80156f30 | small | 92 | yes | 100 | 1 | 6a6f403 | matched first build; status apply / status list lookup |
| 902 | mario_status.c | func_80158c3c | small | 92 | yes | 100 | 1 | 6a6f403 | matched first build; status apply / status list lookup |
| 903 | mario_status.c | func_80158e70 | small | 92 | yes | 100 | 1 | 6a6f403 | matched first build; status apply / status list lookup |
| 904 | mario_status.c | func_8015ea1c | small | 92 | yes | 100 | 1 | 6a6f403 | matched first build; status apply / status list lookup |
| 905 | mario_status.c | func_80167320 | small | 92 | yes | 100 | 3 | 461391f | 2 shared compile fails (missing prototype, unused param), then matched |
| 906 | mario_status.c | func_80154c88 | small | 96 | yes | 100 | 3 | 461391f | 2 shared compile fails (missing prototype, unused param), then matched |
| 907 | mario_status.c | func_8015715c | small | 96 | yes | 100 | 3 | 461391f | 2 shared compile fails (missing prototype, unused param), then matched |
| 908 | mario_status.c | func_801573c0 | small | 96 | yes | 100 | 3 | 461391f | 2 shared compile fails (missing prototype, unused param), then matched |
| 909 | mario_status.c | func_80157bec | small | 96 | yes | 100 | 3 | 461391f | 2 shared compile fails (missing prototype, unused param); matched with getStatus inline |
| 910 | mario_status.c | func_80157c4c | small | 96 | yes | 100 | 1 | ceddc72 | getStatus(0x200) inline |
| 911 | mario_status.c | func_80157b04 | small | 100 | yes | 100 | 1 | ceddc72 | getStatus(0x100) inline |
| 912 | mario_status.c | func_80166904 | small | 100 | yes | 100 | 1 | ceddc72 | separate range ifs |
| 913 | mario_status.c | func_80166a7c | small | 100 | yes | 100 | 2 | ceddc72 | __fabsf avoids extra frsp |
| 914 | mario_status.c | func_80159070 | small | 100 | functional | 99.00 | 3 | wip/func_80159070 | only r30/r31 swapped between wp and saved id |
| 915 | mario_status.c | func_8015e598 | small | 108 | yes | 100 | 3 | f149fef | two compile errors (prototypes, unused param) then matched |
| 916 | mario_status.c | func_8015bd1c | small | 112 | yes | 100 | 4 | f149fef | static inline status lookup; if (status != NULL) return order |
| 917 | mario_status.c | func_8015eff4 | small | 112 | yes | 100 | 4 | f149fef | static inline status lookup; if (status != NULL) return order |
| 918 | mario_status.c | func_8015fe74 | small | 112 | yes | 100 | 3 | f149fef | two compile errors then matched |
| 919 | mario_status.c | func_80165240 | small | 112 | yes | 100 | 4 | f149fef | negated != chain with early return 0 avoids range merge |
| 920 | mario_status.c | func_8016a794 | small | 112 | yes | 100 | 3 | f961c1a | first compile failed on missing prototypes; branch sense fix |
| 921 | mario_status.c | func_80158814 | small | 116 | yes | 100 | 2 | f961c1a | first compile failed on missing prototype |
| 922 | mario_status.c | func_801589f0 | small | 116 | yes | 100 | 2 | f961c1a | getStatus inline helper |
| 923 | mario_status.c | func_80161b78 | small | 116 | yes | 100 | 2 | f961c1a | prototype for spsndSFX_chkName in header |
| 924 | mario_status.c | func_8015ad8c | small | 124 | yes | 100 | 3 | f961c1a | temp for flags OR before storing field 4 |
| 925 | mario_status.c | func_8015af7c | small | 128 | yes | 100 | 1 | 0ad6482 | inline status lookup helper returning userWork |
| 926 | mario_status.c | func_8016bb24 | small | 128 | yes | 100 | 2 | 0ad6482 | negated or-chain with early return 0 |
| 927 | mario_status.c | func_80157630 | medium | 132 | yes | 100 | 2 | 1f70fd2 | switch with fallthrough 2/8 into 7/9; first attempt failed on missing prototype |
| 928 | mario_status.c | func_80157708 | medium | 132 | yes | 100 | 1 | 70182fc | Status lookup for electrified effect via inline getStatus; matched first try |
| 929 | mario_status.c | func_80157a30 | medium | 132 | yes | 100 | 1 | f887aed | status event handler; copied the switch shape of func_80157630 with HP_REGEN flag |
| 930 | mario_status.c | func_80157b68 | medium | 132 | yes | 100 | 3 | 38826bf | two failed compiles first (offscreendrv.h clashes with local prototype, missing own prototype); then matched using getStatus(0x200) inline helper |
| 931 | mario_status.c | func_8016c774 | medium | 132 | yes | 100 | 2 | 63ac0ca | motionId != chain like func_80165240, miscFlags 0x800000 check; first compile failed for missing prototype |
| 932 | mario_status.c | func_8015ad00 | medium | 140 | yes | 100 | 1 | 3c81751 | pose range assert written as (cond) == false with __assert and rodata base offsets; matched first try |
| 933 | mario_status.c | func_8015ae08 | medium | 140 | yes | 100 | 2 | 63cee56 | inline getWork helper over getStatus(0x4000) plus early return; first compile failed on missing prototype |
| 934 | mario_status.c | func_8016a3bc | medium | 140 | yes | 100 | 4 | 91c9592 | neg/or/srwi test needed a static inline bool helper; register order fixed by declaring fairy before wp |
| 935 | mario_status.c | func_801565d0 | medium | 144 | yes | 100 | 2 | f592d91 | Switch with fallthrough (cases 2,8 delete effect, then 7,9 clear); matched first compiling try (attempt 1 failed to compile: missing prototype) |
| 936 | mario_status.c | func_80156804 | medium | 144 | yes | 100 | 2 | 26697bf | switch like func_801565d0; first build failed only for missing prototype |
| 937 | mario_status.c | func_80156a38 | medium | 144 | yes | 100 | 1 | 722d6a8 | same switch pattern as func_801565d0 with flag 0x4; first try |
| 938 | mario_status.c | func_80156c6c | medium | 144 | yes | 100 | 1 | 1cb2d54 | same switch shape as sibling status command handlers; clears STATUS_NO_JUMP |
| 939 | mario_status.c | func_80156ea0 | medium | 144 | yes | 100 | 1 | 94d6195 | same switch shape as sibling status end funcs (func_801565d0); matched first try |
| 940 | mario_status.c | func_80158648 | medium | 148 | yes | 100 | 3 | 77b0667 | first two builds were header setup (offscreendrv.h conflicts with local prototypes; missing prototype); code matched first compile |
| 941 | mario_status.c | func_8016a448 | medium | 148 | yes | 100 | 4 | f4b0d35 | u16 // chain merged 0x45/0x46 into a range check; fixed with negated && chain and early return 0 (attempts: 1 missing-prototype fail, 1 first try, 1 variants, 1 final score) |
| 942 | mario_status.c | func_801562a8 | medium | 152 | yes | 100 | 2 | adabc74 | motionId or-chain in asm order; first build failed on missing prototype |
| 943 | mario_status.c | func_80158958 | medium | 152 | yes | 100 | 2 | 576b722 | barrier status event check; inline getStatus; attempt 1 was a missing prototype |
| 944 | mario_status.c | func_80158fd4 | medium | 156 | yes | 100 | 2 | 56f88bb | first try failed only on missing prototype; same status switch pattern as siblings, with extra case 3 and a func_8007dd50 call |
| 945 | mario_status.c | func_80163f44 | medium | 156 | yes | 100 | 5 | 8d50307 | flag set before the state store, then flag clear, fixed r0/r3 swap; added animPoseGetCurrentAnim prototype; 2 of 5 builds were compile errors |
| 946 | mario_status.c | func_801669e0 | medium | 156 | yes | 100 | 3 | ed754ca | static inline helper for the 2D-camera 120/0.75 base value; uses framebufferWidth and right-left; first compile failed on missing prototype |
| 947 | mario_status.c | func_8015f064 | medium | 160 | yes | 100 | 2 | c20a720 | First compile failed only for a missing prototype; static inline random-index helper with if/return chain gave the branchless last step |
| 948 | mario_status.c | func_8016c568 | medium | 160 | yes | 100 | 3 | dda403b | flag clears on miscFlags/dispFlags; u32 compare with 0xffffffff gives addis/cmplwi |
| 949 | mario_status.c | func_8016d298 | medium | 160 | yes | 100 | 6 | a473d17 | zero Vec3 copy via (f32)(f64); flags read-modify-write must precede the Vec3 declaration; 2 builds lost to variant compile errors |
| 950 | mario_status.c | func_80163ea0 | medium | 164 | yes | 100 | 2 | c813f1d | needed real prototype for func_80144e44 in header; flags &= ~0x10 before the 0x800 test |
| 951 | mario_status.c | func_80158888 | medium | 168 | yes | 100 | 1 | a9c4a00 | local 4-float table copied from rodata via extern const struct; matched first try |
| 952 | mario_status.c | func_8015e4f0 | medium | 168 | yes | 100 | 1 | 8edf171 | status command switch; matched first try |
| 953 | mario_status.c | func_801636d4 | medium | 180 | yes | 100 | 3 | 59005d5 | prototype needed; == 0x14 // == 0x15 (not >=/<=) for inner range check |
| 954 | mario_status.c | func_80158b84 | medium | 184 | yes | 100 | 2 | 8edb86c | switch with fallthrough like sibling flower handlers; first build failed only on missing prototype |
| 955 | mario_status.c | func_80158db8 | medium | 184 | yes | 100 | 1 | 274a81d | Same shape as sibling func_80158b84 (slow flower flag, effect flag 8); matched first try |
| 956 | mario_status.c | func_80160f70 | medium | 184 | yes | 100 | 1 | e2c86c0 | static inline setter for offscreen id keeps li -1 before marioGetPtr; casts for UNKNOWN_FUNCTION callees |
| 957 | mario_status.c | func_80161700 | medium | 184 | yes | 100 | 1 | ce6aff7 | matched first try: static inline bool name check for neg/or/srwi; only diff in object is the float pool label |
| 958 | mario_status.c | func_8015affc | medium | 192 | yes | 100 | 2 | be30e2c | first compile failed for missing prototype; shared inline userWork getter and 0xb8 entry struct matched directly |
| 959 | mario_status.c | func_80157f2c | medium | 196 | yes | 100 | 1 | ccc1698 | switch on command with shared case bodies; matched first try |
| 960 | mario_status.c | func_8015edf8 | medium | 196 | yes | 100 | 1 | d06d98d | inline status lookup helper getGhostFlags reused as work pointer; matched first try |
| 961 | mario_status.c | func_8016bfe8 | medium | 196 | yes | 100 | 3 | 161e246 | statement order of flag clears (misc 0x20, flags 0x80, misc, misc) then block-scoped zero Vec3 copied per member; one failed compile from variant generator |
| 962 | mario_status.c | func_8015b0bc | medium | 200 | yes | 100 | 1 | 20e345a | matched first try with inline getWork8015ae08 and entry pointer loop |
| 963 | mario_status.c | func_80156340 | medium | 204 | yes | 100 | 2 | 953c56e | callee func_80166904 was auto-inlined; fixed with pragma dont_inline |
| 964 | mario_status.c | func_80161cf8 | medium | 204 | yes | 100 | 6 | aa46fda | switch needed explicit 'case 1: case 2: default:' to get the blt/b compare tree; found with variant copies |
| 965 | mario_status.c | func_8016202c | medium | 204 | yes | 100 | 1 | 2a9a839 | matched first try; unused first arg, caught read as s32 |
| 966 | mario_status.c | func_80163dd4 | medium | 204 | yes | 100 | 3 | 040e929 | void* callback param with local cast fixed r30/r31 swap; separate z *= -1.0f fixed fmuls operand order |
| 967 | mario_status.c | func_8015601c | medium | 212 | yes | 100 | 2 | d8693e2 | status list add: loop over statusTbl, link to list, __assert2 with string offsets; attempt 1 failed to compile (missing prototype), attempt 2 matched |
| 968 | mario_status.c | func_801561d4 | medium | 212 | yes | 100 | 2 | 872ce74 | status list removal loop; first build failed only on missing prototype |
| 969 | mario_status.c | func_8015991c | medium | 220 | yes | 100 | 2 | d21063b | matched first compiled build (one earlier failed compile: unused parameters, left unnamed); moved the 0x4000 status work typedefs and getter inline above it |
| 970 | mario_status.c | func_8016d7bc | medium | 220 | yes | 100 | 2 | 726ddc6 | marioChgMotSub needed a function-pointer cast (first compile failed); matched on the first successful compile |
| 971 | mario_status.c | func_8015b184 | medium | 224 | yes | 100 | 3 | e80bd5f | State switch with early returns; default case needed flags clear written before the 0xd4 store |
| 972 | mario_status.c | func_8016c694 | medium | 224 | yes | 100 | 1 | c929883 | matched first try: chained early returns; miscFlags & 0x10002 gives rlwinm+rlwimi |
| 973 | mario_status.c | func_801560f0 | medium | 228 | yes | 100 | 1 | d834e65 | same shape as func_801561d4 (delete-all variant); matched first try |
| 974 | mario_status.c | func_8015ae94 | medium | 232 | yes | 100 | 4 | 9b32f22 | beq+b early exit needed switch (flags & 0x6) with case 0 break; prototype for func_80144de4 added to mario_motion.h; attempt 1 was a compile fail |
| 975 | mario_status.c | func_8016a4dc | medium | 236 | yes | 100 | 1 | a83b858 | Matched first try; timer arg is a Vec2 and the 0x1c4 field is hitObjs1[2] |
| 976 | mario_status.c | func_8015a0f8 | medium | 240 | yes | 100 | 3 | 3991c8b | count cached in local; declare count before i but assign i=0 first; one compile failed on missing prototype |
| 977 | mario_status.c | func_801671a8 | medium | 240 | yes | 100 | 2 | 144e21f | first build failed on missing prototype; matched with static inline fairy check, if-chain on motionId, func_80166c54 returns s32 |
| 978 | mario_status.c | func_8016a804 | medium | 244 | yes | 100 | 4 | 4f3fc52 | register order: separate y = 240 - y statement before storing y (ranked in a variant build) |
| 979 | mario_status.c | func_8015e920 | medium | 252 | yes | 100 | 1 | 6318380 | disp function: ghost visibility flag, projected z clamp then dispEntry; matched first try |
| 980 | mario_status.c | func_80165140 | medium | 256 | yes | 100.00 | 1 | 36ee127 | matched first try: local Vec3 initialisers for scale (1,1,1) and zero rotation, per-field float stores; only pool label differs |
| 981 | mario_status.c | func_80158ecc | medium | 264 | yes | 100 | 3 | 4eacdd7 | straightforward; two failed compiles (missing prototype, unused param name) |
| 982 | mario_status.c | func_8015aaa0 | medium | 264 | yes | 100 | 5 | 3ae5d7f | two flag clears merged into one and: separate compound assignments (&= ~0x30; &= ~0x1; /= 2) kept both rlwinm; load userWork after marioGetPtr |
| 983 | mario_status.c | func_8015a1e8 | medium | 268 | yes | 100 | 1 | 6ec67b4 | matched first build; static inline state setter reproduces the repeated flags&1 test |
| 984 | mario_status.c | func_80161bec | medium | 268 | yes | 100 | 3 | 8678aec | Two zeroed Vec3 locals: declaring the second after storing the first fixed one stw order; gave spsndBGMOff and marioChgMot2 s32 prototypes in headers |
| 985 | mario_status.c | func_8015980c | medium | 272 | functional | 99 | 4 | wip/func_8015980c | only r30/r31 swap between flag and work pointer |
| 986 | mario_status.c | func_80166504 | medium | 276 | yes | 100 | 2 | 69a54ca | mask 0xff6fffff literal and bool inline helper for != NULL |
| 987 | mario_status.c | func_8016cbac | medium | 276 | yes | 100 | 3 | a21c50f | jumptable switch; arg0 holds fairy at +4, mario ptr separate |
| 988 | mario_status.c | func_8015bc00 | medium | 284 | yes | 100 | 3 | master | pool labels only; fixed Vec3 order and s32 cast on marioCheck3d |
| 989 | mario_status.c | func_80158a64 | medium | 288 | yes | 100 | 4 | HEAD | 3-arg signature (middle unused), plain float timer |
| 990 | mario_status.c | func_80158c98 | medium | 288 | yes | 100 | 1 | 221503e | slow flower twin of func_80158a64 |
| 991 | mario_status.c | func_80166b34 | medium | 288 | yes | 100 | 1 | f90938d | needed fn-pointer casts for header decls |
| 992 | mario_status.c | func_8015b878 | medium | 292 | yes | 100 | 1 | 9ca9610 | straightforward; struct overlay, cast for existing callee type |
| 993 | mario_status.c | func_8015c310 | medium | 300 | yes | 100 | 1 | 574dcb8 | QUATSlerp prototype added; straightforward |
| 994 | mario_status.c | func_8015fee4 | medium | 300 | yes | 100 | 5 | 69642ec | per-case block-local Vec3 with initialiser fixed frame |
| 995 | mario_status.c | func_801586dc | medium | 312 | yes | 100 | 2 | 05311b4 | pool labels only; dispFlags/position field names |
| 996 | mario_status.c | func_8015eebc | medium | 312 | yes | 100 | 2 | d78fc45 | stack order fixed by swapping Vec3 decls |
| 997 | mario_status.c | func_801641e4 | medium | 316 | yes | 100 | 3 | cd86d37 | struct overlay; swapped Vec3 local order for stack |
| 998 | mario_status.c | func_801566bc | medium | 328 | yes | 100 | 1 | 9a61710 | pool labels only differ |
| 999 | mario_status.c | func_801568f0 | medium | 328 | yes | 100 | 1 | 604b825 | copy of func_801566bc with effect id 4 and flag 0x4 |
| 1000 | mario_status.c | func_80156b24 | medium | 328 | yes | 100 | 1 | fc65fad | copy of func_801568f0 with effect id 2 and flag 0x8 |
| 1001 | mario_status.c | func_80156d58 | medium | 328 | yes | 100 | 2 | master | clone of func_80156b24 with id 1, flag 0x10 |
| 1002 | mario_status.c | func_8016c7f8 | medium | 332 | yes | 100 | 1 | 5190213 | matched first try |
| 1003 | mario_status.c | func_8015aba8 | medium | 344 | yes | 100 | 2 | b82e137 | state switch with assert; entry flags reset; struct state field typed |
| 1004 | mario_status.c | func_80159c44 | medium | 352 | functional | 99 | 3 | wip/func_80159c44 | only register numbering of dz/dx temps differs |
| 1005 | mario_status.c | func_8016af90 | medium | 356 | functional | 96.08 | 6 | wip/func_8016af90 | register allocation only (wp r30/fairy r31 vs ours r31/r28); decl order did not help |
| 1006 | mario_status.c | func_8016436c | medium | 364 | functional | 99 | 6 | wip/func_8016436c | only one fcmpu operand order after PSVecMag differs; rest matches |
| 1007 | mario_status.c | func_8015801c | medium | 392 | incomplete | 49.9 | 5 | wip/func_8015801c | two-vertex HSV color GX immediate; logic done, register/instruction order differs (separate offset+ptr regs); 2 compile failures |
| 1008 | mario_status.c | func_80162328 | medium | 400 | incomplete | 94 | 6 | wip/func_80162328 | all logic present; only lha/extrwi arg load order differs, not fixable by locals |
| 1009 | mario_status.c | func_80164048 | medium | 412 | yes | 100 | 1 | master | Mislabeled stub; sibling of func_801641e4 with two float limits |
| 1010 | mario_status.c | func_8016a5c8 | medium | 420 | functional | 98 | 6 | wip/func_8016a5c8 | only reg numbering in loop (n/i swapped in 2nd case) and pool label; limit arg of func_8012c188/c0f8 not passed (cast) |
| 1011 | mario_status.c | func_8015d268 | medium | 444 | yes | 100 | 5 | 736422a | needed bool temp, spd/zero locals, f32 decl in fairy.h |
| 1012 | mario_status.c | func_8015640c | medium | 452 | yes | 100 | 3 | a6fad51 | sibling of func_801566bc; double fctiwz needed (s32)work->timer twice |
| 1013 | mario_status.c | func_8015ce30 | medium | 452 | functional | 98 | 7 | wip/func_8015ce30 | only fcmpu operand order on mag != 0 differs; tried literal, local z, !(==), swapped branches |
| 1014 | mario_status.c | func_8016456c | medium | 452 | functional | 98 | 6 | wip/func_8016456c | only register numbering differs (early li r0); inline scale helper + late Vec3 init fixed rest |
| 1015 | mario_status.c | func_801652b0 | medium | 460 | yes | 100 | 1 | 69dcc98 | matched first try; only pool labels differ |
| 1016 | mario_status.c | func_80156f8c | medium | 464 | yes | 100 | 3 | master | two switches on type with case 5 merged into default; unnamed 2nd param |
| 1017 | mario_status.c | func_801571e8 | medium | 472 | yes | 100 | 1 | 9eb28a9 | copy of func_80156f8c pattern, pool labels only |
| 1018 | mario_status.c | func_8015cc50 | medium | 480 | functional | 98 | 6 | wip/func_8015cc50 | only f0/f1 reg numbering + fmr order differ; branch layout fixed via t=t if-chain |
| 1019 | mario_status.c | func_8015744c | medium | 484 | yes | 100 | 2 | 1ef5fa2 | duplicated switch template of func_80156f8c |
| 1020 | mario_status.c | func_80167790 | medium | 504 | yes | 100 | 3 | 5a965ef | overlay structs, Vec3 decl order, state=res |
| 1021 | mario_status.c | func_80167ca0 | medium | 512 | incomplete | 88 | 6 | wip/func_80167ca0 | logic done; MWCC emits add+lfs d(r3) instead of addi base,0x20 + lfsx per case |
| 1022 | mario_status.c | func_8016a198 | medium | 548 | functional | 99 | 6 | wip/func_8016a198 | only r29/r30 swap between catch target and name; flag mask order fixed by grouping flags then miscFlags |
| 1023 | mario_status.c | func_80159a14 | medium | 560 | functional | 98 | 4 | wip/func_80159a14 | only FPR constant numbering differs (reversed order); decl order did not help |
| 1024 | mario_status.c | func_801620f8 | medium | 560 | incomplete | 89.7 | 6 | wip/func_801620f8 | hitcheck arg scheduling (lha order), f32 reg numbering after hit branch, flags mask |
| 1025 | mario_status.c | func_8016b8e0 | medium | 580 | functional | 99 | 6 | wip/func_8016b8e0 | only n/i register swap (r28/r31) and pool label; fairyGetNum order tried |
| 1026 | mario_status.c | func_80157cdc | medium | 592 | functional | 98.55 | 4 | wip/func_80157cdc | switch needed explicit case 3 with default for tree shape; only pool/label diffs |
| 1027 | mario_status.c | func_80161dc4 | medium | 592 | functional | 99.7 | 4 | wip/func_80161dc4 | only r6/r7 swap for li 0 / clrrwi in prologue |
| 1028 | mario_status.c | func_80154ce8 | medium | 596 | incomplete | 80 | 7 | wip/func_80154ce8 | stack layout shifted 0xc, zero-vec address not hoisted to r26, saved gpr 26 vs 25 |
| 1029 | mario_status.c | func_8015b99c | medium | 612 | yes | 100 | 2 | 71ed0d6 | screen-bounds check then reposition; Vec3 locals at function level, -a <= x form |
| 1030 | mario_status.c | func_8016c944 | medium | 616 | incomplete | 88 | 7 | wip/func_8016c944 | motion-id chain merged into range compare by MWCC, operand order of fmuls/fadds, wp+0x8c CSE; attempt cap exceeded by compile errors |
| 1031 | mario_status.c | func_8015cff4 | medium | 628 | yes | 100 | 3 | master | pool-label only; Vec3 decl order + PSVecMag hoisted to local |
| 1032 | mario_status.c | func_8015bd8c | large | 652 | functional | 99 | 8 | wip/func_8015bd8c | Inlined min/clamp helper with early returns and inRange bool inline needed; remaining diff is f0/f1 reg swap on final !=0 compare |
| 1033 | mario_status.c | func_8016547c | large | 672 | functional | 99.94 | 5 | a90a3df | only sdata2 pool labels differ; Vec3 copy after func call, const-first operand order |
| 1034 | mario_status.c | func_8015778c | large | 676 | functional | 99.85 | 5 | wip/func_8015778c | only fp reg numbering (f1/f2) and pool labels differ; 0x100 flag, Vec3 order fixed |
| 1035 | mario_status.c | func_8015eb48 | large | 688 | functional | 99.73 | 9 | master | t Vec3 copy stack slot and fmadds operand order differ; PSMTXInverse prototype added |
| 1036 | mario_status.c | func_80160350 | large | 700 | functional | 98 | 8 | wip/func_80160350 | all logic present; only register numbering (r29/r30 and f29/f30 swaps) and pool labels differ |
| 1037 | mario_status.c | func_80163788 | large | 748 | yes | 100 | 8 | 399ac5b | switch jumptable; separate wp/fairy locals per case and Vec3 decl order fixed regs/stack |
| 1038 | mario_status.c | func_80166618 | large | 748 | incomplete | 95 | 8 | wip/func_80166618 | float reg numbering (const hoist order) and one inverted branch on flag8&1 check unresolved |
| 1039 | mario_status.c | func_8015c018 | large | 760 | functional | 99 | 7 | wip/func_8015c018 | Dead Vec3 stack stores needed f32 L[29] frame array; only fneg/store order after sin differs |
| 1040 | mario_status.c | func_80160048 | large | 776 | incomplete | 85 | 8 | wip/func_80160048 | stack layout (query alignment) fixed via wrapper struct; remaining frame size 0x10 too big and scheduling differ |
| 1041 | mario_status.c | func_8016060c | large | 776 | functional | 98.78 | 6 | wip/func_8016060c | reg numbering/scheduling only; vec3 const copy via local init, decl order fixed stack |
| 1042 | mario_status.c | func_80167988 | large | 792 | yes | 100 | 7 | 6cebcdb | overlay structs; min/max Vec3 decl order, screen-pos local order, inline Vec3 copy in block |
| 1043 | mario_status.c | func_8015e604 | large | 796 | yes | 100 | 7 | 5477c1f | Needed PSMTXQuat prototype; local order trans/tmp/rot/axis; gravity switch 0/1 for branch layout; int flag for range check |
| 1044 | mario_status.c | func_8015da20 | large | 812 | yes | 100 | 5 | 2eb4f1d | goto-shared li 0 for moveMode switch; extern consts; fn ptr cast for func_801be14c |
| 1045 | mario_status.c | func_80164730 | large | 836 | functional | 96 | 8 | wip/func_80164730 950ce2c | all logic present; f-reg numbering of hitHeight temp (f1/f2/f3 order) and extra cmpwi r28 differ; used literal 0.0f to fix f29/f30 swap |
| 1046 | mario_status.c | func_80159da4 | large | 852 | yes | 100 | 6 | 8ddbe77 | Needed Vec3* as 2nd arg of func_8013f020; <= 0 conditions; decl order of state/moved |
| 1047 | mario_status.c | func_80163a74 | large | 864 | functional | 94 | 6 | wip/func_80163a74 | only r30/r31 swap (param vs MarioWork ptr) remains; declaration order and switch did not fix |
| 1048 | mario_status.c | func_8015948c | large | 896 | functional | 99 | 4 | wip/func_8015948c | unrolled loop; one addi r4 scheduled differently, tried loop-increment forms |
| 1049 | mario_status.c | func_801590d4 | large | 952 | yes | 100 | 4 | master | int-to-float pool label only; decl order fixed regs, j++,k++ in for header |
| 1050 | mario_status.c | func_801617b8 | large | 956 | functional | 99.83 | 5 | wip/func_801617b8 c1d4ff5 | only register numbering in final cam y-500 compare differs; switch needed case 99 for binary search, (s32) cast on marioCheck3d |
| 1051 | mario_status.c | func_8016bbf4 | large | 1012 | incomplete | 98.7 | 8 | wip/func_8016bbf4 | only reg numbering, fmadds operand order, 1 duplicated bne/beq branch pair (2 insns) missing; pool labels |
| 1052 | mario_status.c | func_8016737c | large | 1044 | yes | 100 | 4 | ea1db8e | casts for unknown callee protos; local decl order fixed regs and stack floats |
| 1053 | mario_status.c | func_8016d338 | large | 1156 | functional | 99 | 6 | wip/func_8016d338 | only register numbering differs in first block (trigFlags r4/r5, zero r0/r4); 2 compile errors, Vec3 zero declared after PSVECAdd |
| 1054 | mario_status.c | func_801581a4 | large | 1184 | functional | 99.7 | 8 | wip/func_801581a4 | only srwi vs extrwi on GXSetChanCtrl ambsrc arg differs; needed dont_inline on callees, frame local declared first |
| 1055 | mario_status.c | func_8016c0b4 | large | 1204 | functional | 99.9 | 5 | wip/func_8016c0b4 | only r0/r3 swap on dispFlags/prevMotionId temp at start; rest matches |
| 1056 | mario_status.c | func_80167ea0 | large | 1240 | yes | 100 | 4 | master | fairy follow; prototype needed, mv vec store order fixed regs |
| 1057 | mario_status.c | func_80166c54 | large | 1364 | functional | 99 | 8 | wip/func_80166c54 | only 3 lfs load-order swaps (f14/f18 pair); needed opt_common_subs off to avoid npc+0x2a0 CSE |
| 1058 | mario_status.c | func_8016ccec | large | 1452 | functional | 99 | 5 | wip/func_8016ccec | opt_common_subs off needed to stop CSE of &wp->0x8c; only r4/r5 and r0/r3 numbering differ |
| 1059 | mario_status.c | func_8015d424 | large | 1532 | functional | 99.74 | 9 | wip/func_8015d424 | sibling of func_8015da20; stack Vec3 and float local order fixed; left with one fadds/fsubs register swap near hi/lo center calc; used 9 builds (cap 8 exceeded by one on a compile error) |
| 1060 | mario_status.c | func_8015b264 | large | 1556 | incomplete | 90 | 8 | wip/func_8015b264 | all logic done, regs match; switch(idx) compiles with different compare-tree/case order, ~213 diff lines |
| 1061 | mario_status.c | func_80160944 | large | 1580 | incomplete | 0 | 8 | wip/func_80160944 | All logic written (switch state machine); MWCC folds &wp->jumpFallPara instead of keeping r31, fewer saved f-regs than original; diff not measured exactly |
| 1062 | mario_status.c | func_8016a8f8 | large | 1688 | functional | 98 | 7 | wip/func_8016a8f8 | All logic present; only FPR numbering and scheduling of frame float loads differ. Needed dont_inline on func_8016a804, case 20 fallthrough, overlay structs |
| 1063 | mario_status.c | func_80164a74 | large | 1740 | incomplete | 85 | 8 | wip/func_80164a74 | frame 0x10 too big, Vec3 local stack order and f30/f31 numbering not matched; ~175 differing lines |
| 1064 | mario_status.c | func_80161028 | large | 1752 | functional | 99.98 | 8 | wip/func_80161028 | switch state machine with fallthrough cases; hoisted Vec3/int locals fixed frame; only fnmsubs operand order differs |
| 1065 | mario_status.c | func_8015dd4c | large | 1956 | yes | 100 | 4 | 3f21d93 | ghost shroom status main; fmadds operand order fixed via split temp; pool label only |
| 1066 | mario_status.c | func_8015a2f4 | large | 1964 | incomplete | 86.26 | 8 | wip/func_8015a2f4 9c78f18 | 4 of 8 builds lost to compile errors; reg allocation and 0.0 const handling differ; Vec3 brace init + by-value ray helper fixed frame size |
| 1067 | mario_status.c | func_8016b0f4 | large | 2028 | functional | 98.2 | 8 | wip/func_8016b0f4 | switch state machine; fixed inlining of func_8016a804 via dont_inline; left: float load/reg numbering in frame calc, store order |
| 1068 | npcdrv.c | npcMain | huge | 4972 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1069 | npcdrv.c | npcHitMain | huge | 8628 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1070 | npcdrv.c | func_801ad058 | huge | 3404 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1071 | npcdrv.c | npcDispMain | huge | 4128 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1072 | npcdrv.c | func_801af4fc | huge | 2560 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1073 | npcdrv.c | func_801b0480 | huge | 2192 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1074 | npcdrv.c | func_801b0ed4 | huge | 2832 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1075 | npcdrv.c | func_801b2928 | huge | 2680 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1076 | npcdrv.c | mtx_setup | huge | 3172 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1077 | npcdrv.c | func_801b4514 | huge | 2744 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1078 | npcdrv.c | npcHitboxDisp | huge | 2876 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1079 | npcdrv.c | npcEntry | huge | 2740 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1080 | npcdrv.c | func_801b84d4 | huge | 7248 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1081 | npcdrv.c | func_801ba124 | huge | 5592 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1082 | npcdrv.c | func_801bba3c | huge | 2964 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1083 | npcdrv.c | func_801c25d8 | huge | 2680 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1084 | npcdrv.c | func_801c3d94 | huge | 2064 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1085 | npcdrv.c | func_801c5140 | huge | 5288 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1086 | npcdrv.c | func_801c65e8 | huge | 6528 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1087 | npcdrv.c | func_801c8d70 | huge | 2724 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1088 | npcdrv.c | func_801cb754 | huge | 2096 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1089 | npcdrv.c | func_801cdb84 | huge | 3972 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1090 | npcdrv.c | func_801cf16c | huge | 4364 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1091 | npcdrv.c | func_801d0640 | huge | 2584 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1092 | npcdrv.c | func_801c0454 | tiny | 8 | yes | 100 | 3 | bda0aa9 | batch edited together (finish.py committed all 10 at once, measured 100% each); one wasted build each before first compile |
| 1093 | npcdrv.c | func_801c213c | tiny | 12 | yes | 100 | 3 | bda0aa9 | batch edited together (finish.py committed all 10 at once, measured 100% each); one wasted build each before first compile |
| 1094 | npcdrv.c | func_801c3bb8 | tiny | 12 | yes | 100 | 2 | bda0aa9 | batch edited together (finish.py committed all 10 at once, measured 100% each); one wasted build each before first compile |
| 1095 | npcdrv.c | func_801c85e4 | tiny | 8 | yes | 100 | 2 | bda0aa9 | batch edited together (finish.py committed all 10 at once, measured 100% each); one wasted build each before first compile |
| 1096 | npcdrv.c | func_801c8d48 | tiny | 12 | yes | 100 | 2 | bda0aa9 | batch edited together (finish.py committed all 10 at once, measured 100% each); one wasted build each before first compile |
| 1097 | npcdrv.c | func_801cccdc | tiny | 4 | yes | 100 | 2 | bda0aa9 | batch edited together (finish.py committed all 10 at once, measured 100% each); one wasted build each before first compile |
| 1098 | npcdrv.c | func_801cd82c | tiny | 8 | yes | 100 | 2 | bda0aa9 | batch edited together (finish.py committed all 10 at once, measured 100% each); one wasted build each before first compile |
| 1099 | npcdrv.c | func_801d23cc | tiny | 8 | yes | 100 | 2 | bda0aa9 | batch edited together (finish.py committed all 10 at once, measured 100% each); one wasted build each before first compile |
| 1100 | npcdrv.c | func_801d23d4 | tiny | 8 | yes | 100 | 2 | bda0aa9 | batch edited together (finish.py committed all 10 at once, measured 100% each); one wasted build each before first compile |
| 1101 | npcdrv.c | npcGetWorkPtr | tiny | 8 | yes | 100 | 2 | bda0aa9 | batch edited together (finish.py committed all 10 at once, measured 100% each); one wasted build each before first compile |
| 1102 | npcdrv.c | func_801c35fc | tiny | 16 | yes | 100 | 1 | fb11c9c | x |
| 1103 | npcdrv.c | func_801c38a4 | tiny | 16 | yes | 100 | 1 | dbf310f | header proto |
| 1104 | npcdrv.c | func_801c38b4 | tiny | 16 | yes | 100 | 1 | 5ec94ad | x |
| 1105 | npcdrv.c | func_801ca198 | tiny | 12 | incomplete | - | 1 | wip/func_801ca198 d66d467 | trivial |
| 1106 | npcdrv.c | func_801cab20 | tiny | 12 | yes | 100 | 2 | 84adfa5 | header proto must match |
| 1107 | npcdrv.c | func_801cb268 | tiny | 12 | yes | 100 | 2 | 3778c17 | needs msl/string.h |
| 1108 | npcdrv.c | func_801d1058 | tiny | 12 | yes | 100 | 1 | bdbcce7 | x |
| 1109 | npcdrv.c | npcGetEntries | tiny | 12 | yes | 100 | 1 | f96f1ca | x |
| 1110 | npcdrv.c | npcGetMaxEntries | tiny | 12 | yes | 100 | 1 | b42e85b | x |
| 1111 | npcdrv.c | npcGetNextTemplateNpcId | tiny | 12 | yes | 100 | 1 | aac5e98 | wp label |
| 1112 | npcdrv.c | func_801c38c4 | tiny | 16 | yes | 100 | 2 | ad66a9f | header type needed |
| 1113 | npcdrv.c | func_801c3a74 | tiny | 16 | yes | 100 | 1 | e7da43d | trivial |
| 1114 | npcdrv.c | func_801c3ba8 | tiny | 16 | yes | 100 | 1 | 746c434 | trivial |
| 1115 | npcdrv.c | func_801c7fe0 | tiny | 16 | yes | 100 | 1 | 35027a9 | trivial |
| 1116 | npcdrv.c | func_801c7ff0 | tiny | 16 | yes | 100 | 1 | c5211e6 | trivial |
| 1117 | npcdrv.c | func_801ca300 | tiny | 16 | yes | 100 | 1 | fbfbc90 | trivial |
| 1118 | npcdrv.c | func_801d029c | tiny | 16 | yes | 100 | 1 | 6d75271 | trivial |
| 1119 | npcdrv.c | func_801d1064 | tiny | 16 | yes | 100 | 1 | 38faa79 | trivial |
| 1120 | npcdrv.c | func_801d1074 | tiny | 16 | yes | 100 | 1 | b99a036 | trivial |
| 1121 | npcdrv.c | func_801d1084 | tiny | 16 | yes | 100 | 1 | 46e4685 | trivial |
| 1122 | npcdrv.c | func_801c01a8 | tiny | 24 | yes | 100 | 1 | be22695 |  |
| 1123 | npcdrv.c | func_801c3b6c | tiny | 20 | yes | 100 | 2 | 311bdaf | header proto needed |
| 1124 | npcdrv.c | func_801c3b80 | tiny | 20 | yes | 100 | 1 | 1aaefc3 |  |
| 1125 | npcdrv.c | func_801c3b94 | tiny | 20 | yes | 100 | 1 | 64f6b1a |  |
| 1126 | npcdrv.c | func_801cab08 | tiny | 24 | yes | 100 | 1 | c9fa093 |  |
| 1127 | npcdrv.c | func_801d0610 | tiny | 20 | yes | 100 | 1 | ebbc1e6 |  |
| 1128 | npcdrv.c | func_801d1094 | tiny | 16 | yes | 100 | 1 | 56467de | trivial |
| 1129 | npcdrv.c | npcFlag2On | tiny | 20 | yes | 100 | 1 | b3eb05a |  |
| 1130 | npcdrv.c | npcGetTribe | tiny | 20 | yes | 100 | 1 | 206fa5d |  |
| 1131 | npcdrv.c | npcSetAnim | tiny | 20 | incomplete | 76.00 | 4 | wip/npcSetAnim 1d70030 | extra mr r0 shuffle |
| 1132 | npcdrv.c | func_801c018c | tiny | 28 | incomplete | - | 1 | wip/func_801c018c ff41d6a | easy |
| 1133 | npcdrv.c | func_801c01c0 | tiny | 28 | incomplete | - | 1 | wip/func_801c01c0 7948787 | easy |
| 1134 | npcdrv.c | func_801c8b7c | tiny | 28 | yes | 100 | 1 | 97ff7f7 | pool label only |
| 1135 | npcdrv.c | func_801c8d54 | tiny | 28 | incomplete | 70.43 | 4 | wip/func_801c8d54 2d8596d | reg swap |
| 1136 | npcdrv.c | func_801cbf84 | tiny | 24 | yes | 100 | 1 | cc8f558 | easy |
| 1137 | npcdrv.c | func_801cc134 | tiny | 28 | yes | 100 | 1 | 2aedf14 | easy |
| 1138 | npcdrv.c | func_801d0624 | tiny | 28 | yes | 100 | 1 | fc71376 | easy |
| 1139 | npcdrv.c | npcDisp | tiny | 28 | incomplete | 34.29 | 4 | wip/npcDisp 3b3118f | arg scheduling |
| 1140 | npcdrv.c | npcDisp_xlu | tiny | 28 | incomplete | 34.29 | 1 | wip/npcDisp_xlu 601b425 | same mr r9 scheduling as npcDisp |
| 1141 | npcdrv.c | npcGetKillXp | tiny | 28 | yes | 100 | 1 | e807f6c | easy |
| 1142 | npcdrv.c | func_801ca2d8 | tiny | 40 | yes | 100 | 1 | f8723da | ok |
| 1143 | npcdrv.c | func_801ca3b8 | tiny | 40 | yes | 100 | 1 | 7a98367 | ok |
| 1144 | npcdrv.c | func_801ca748 | tiny | 32 | yes | 100 | 2 | d5f4849 | pool label only |
| 1145 | npcdrv.c | func_801ccb40 | tiny | 40 | yes | 100 | 4 | 53e6cb3 | cap used by header/sed mistakes |
| 1146 | npcdrv.c | func_801ccf4c | tiny | 40 | yes | 100 | 1 | ce11af8 | ok |
| 1147 | npcdrv.c | func_801cd394 | tiny | 40 | yes | 100 | 1 | e8357b9 | ok |
| 1148 | npcdrv.c | func_801cd3bc | tiny | 32 | yes | 100 | 2 | 97f3ecf | store order |
| 1149 | npcdrv.c | func_801d0278 | tiny | 36 | yes | 100 | 1 | 0889077 | ok |
| 1150 | npcdrv.c | npcPartDisp | tiny | 32 | yes | 100 | 2 | a35c300 | tail call via cast |
| 1151 | npcdrv.c | npcPartDisp_xlu | tiny | 32 | yes | 100 | 1 | ad0a8a9 | same |
| 1152 | npcdrv.c | func_801bfc14 | tiny | 52 | yes | 100 | 1 | 79f4fd6 | easy |
| 1153 | npcdrv.c | func_801c3930 | tiny | 56 | yes | 100 | 2 | 2636070 | inlined npcGetPartById; u32 id |
| 1154 | npcdrv.c | func_801c8b44 | tiny | 56 | yes | 100 | 3 | f8ffe3d | separate ifs; also corrected npcFinishFlipInstant const to 270.0f |
| 1155 | npcdrv.c | func_801cc0a0 | tiny | 44 | yes | 100 | 1 | 1457612 | easy |
| 1156 | npcdrv.c | func_801cd3dc | tiny | 40 | yes | 100 | 2 | 5eb77c8 | pool label only |
| 1157 | npcdrv.c | func_801cd804 | tiny | 40 | yes | 100 | 1 | c27b021 | same as 3dc |
| 1158 | npcdrv.c | func_801d10a4 | tiny | 40 | yes | 100 | 2 | cd05ba2 | symbol names only |
| 1159 | npcdrv.c | func_801d2304 | tiny | 56 | yes | 100 | 1 | 554a76d | easy |
| 1160 | npcdrv.c | npcFinishFlipInstant | tiny | 44 | yes | 100 | 1 | a679c46 | 1.0f guess |
| 1161 | npcdrv.c | npcGetPartById | tiny | 40 | yes | 100 | 2 | 827e1fb | s32 cast for cmpw |
| 1162 | npcdrv.c | func_801bf5cc | tiny | 64 | yes | 100 | 1 | 167c3eb | label-only diff |
| 1163 | npcdrv.c | func_801d25b8 | tiny | 60 | incomplete | 92.67 | 4 | wip/func_801d25b8 3a80850 | branch layout (beq/b) not reproduced |
| 1164 | npcdrv.c | npcSearchAnimDefs | tiny | 60 | yes | 100 | 1 | 009ea23 | straightforward |
| 1165 | npcdrv.c | func_801be14c | small | 76 | yes | 100 | 4 | 1adce6d | mask 0x80000 |
| 1166 | npcdrv.c | func_801ca150 | small | 72 | yes | 100 | 1 | 632b7c9 | same as npcIdToPtr |
| 1167 | npcdrv.c | func_801d2384 | small | 72 | yes | 100 | 1 | f56f65e | ok |
| 1168 | npcdrv.c | npcFreezeAll | small | 72 | yes | 100 | 1 | c166916 | ok |
| 1169 | npcdrv.c | npcIdToPtr | small | 72 | yes | 100 | 1 | 17b24f2 | simple loop |
| 1170 | npcdrv.c | func_801b3860 | small | 80 | yes | 100 | 4 | 468fc26 | 3rd-arg signature |
| 1171 | npcdrv.c | func_801c2480 | small | 76 | functionally complete | 98.16 | 3 | wip/func_801c2480 1b32fdb | only reg numbering r4/r5 swap |
| 1172 | npcdrv.c | func_801caab4 | small | 84 | yes | 100 | 4 | e4196b9 | u32 id compare |
| 1173 | npcdrv.c | func_801cbf9c | small | 76 | yes | 100 | 2 | 3404c74 | header sig, setupFileIndex |
| 1174 | npcdrv.c | func_801cc0cc | small | 76 | incomplete | 87.58 | 3 | wip/func_801cc0cc a90e05d | string pool offsets; assert 0 / おかしい |
| 1175 | npcdrv.c | func_801a96a4 | small | 88 | incomplete | 81.36 | 4 | wip/func_801a96a4 f3e22c1 | x<10 signed idiom found; branch layout of bool ternary not matched |
| 1176 | npcdrv.c | func_801b2460 | small | 96 | incomplete | 99.38 | 1 | wip/func_801b2460 9a3baac | switch |
| 1177 | npcdrv.c | func_801c3848 | small | 92 | yes | 100 | 2 | b7235ec | i declared before npc |
| 1178 | npcdrv.c | func_801c38d4 | small | 92 | yes | 100 | 1 | 40c7b46 | straightforward |
| 1179 | npcdrv.c | func_801d1b9c | small | 88 | yes | 100 | 1 | 0cfa7aa | easy |
| 1180 | npcdrv.c | func_801c37e4 | small | 100 | yes | 100 | 2 | 4de1252 | u32 read of flags |
| 1181 | npcdrv.c | func_801ca3e0 | small | 104 | yes | 100 | 2 | 6a14637 | decl order |
| 1182 | npcdrv.c | func_801d2554 | small | 100 | yes | 100 | 1 | 966edd3 | simple |
| 1183 | npcdrv.c | npcCheckFlipFinished | small | 96 | yes | 100 | 1 | b810bac | simple |
| 1184 | npcdrv.c | npcSfxOn | small | 100 | yes | 100 | 1 | 79f03dc | header ret s32 |
| 1185 | npcdrv.c | func_801bf554 | small | 120 | yes | 100 | 2 | 4c08077 | easy; header signature fixed |
| 1186 | npcdrv.c | func_801c7f68 | small | 120 | yes | 100 | 1 | 6ac2a90 | easy; header signature fixed |
| 1187 | npcdrv.c | func_801c9874 | small | 124 | yes | 100 | 1 | 092fa94 | easy |
| 1188 | npcdrv.c | func_801c99b0 | small | 116 | incomplete | - | 4 | wip/func_801c99b0 fc58a1e | branch layout (bne;b) and fabs reg not matched; tried nested/do-while/goto |
| 1189 | npcdrv.c | npcGetDefense | small | 120 | incomplete | 31.07 | 4 | wip/npcGetDefense 4fcc8f1 | assert2 tail call b vs bl, frame saved regs; needs else-structure |
| 1190 | npcdrv.c | func_801c2558 | small | 128 | functionally complete | 99.22 | 4 | wip/func_801c2558 1d6bc1e | register numbering only; locals x,y,z |
| 1191 | npcdrv.c | func_801c360c | medium | 136 | incomplete | 95.97 | 2 | wip/func_801c360c 4e7450d | assert string pool base reg only differs |
| 1192 | npcdrv.c | func_801bcc00 | medium | 140 | yes | 100 | 2 | 08baaa0 | simple; header prototype typed |
| 1193 | npcdrv.c | func_801c24cc | medium | 140 | yes | 100 | 1 | 41f1018 | straightforward part list loop |
| 1194 | npcdrv.c | func_801c3694 | medium | 140 | functionally complete | 99.14 | 5 | wip/func_801c3694 172d71c | inline find-by-name helper fixed structure; reg numbering only left |
| 1195 | npcdrv.c | npcGetScript | medium | 140 | yes | 100 | 2 | 9a5876c | switch case order matters; jumptable label only diff |
| 1196 | npcdrv.c | func_801bd7dc | medium | 144 | yes | 100 | 2 | c959742 | casts for fields beyond header; header prototype changed |
| 1197 | npcdrv.c | npcNameToPtr_NoAssert | medium | 144 | yes | 100 | 3 | 8c53462 | load order fixed via decl order; only sda label differs |
| 1198 | npcdrv.c | func_801c98f0 | medium | 148 | yes | 100 | 1 | 48fa751 | matched first try, pool labels only |
| 1199 | npcdrv.c | func_801ca1a4 | medium | 148 | yes | 100 | 1 | c216090 | matched first try; part anim at +0x54 via cast |
| 1200 | npcdrv.c | npcAreOnSpawnEvtsDone | medium | 148 | yes | 100 | 1 | ebeca6e | matched first try |
| 1201 | npcdrv.c | func_801bf60c | medium | 152 | yes | 100 | 1 | 6128852 | easy; 0.5/1.0 clamps |
| 1202 | npcdrv.c | npcDisp_offscreen | medium | 156 | yes | 100 | 3 | 4b66aa7 | needed header prototype, raw offsets |
| 1203 | npcdrv.c | npcDisp_offscreen_xlu | medium | 156 | yes | 100 | 1 | f6f06e4 | copy of npcDisp_offscreen with flag 1 |
| 1204 | npcdrv.c | func_801ca238 | medium | 160 | yes | 100 | 1 | 20966e3 | mirror of func_801ca1a4 with poseId checks, clear flag |
| 1205 | npcdrv.c | func_801c9a24 | medium | 164 | incomplete | 85.00 | 6 | wip/func_801c9a24 deeea99 | early-return structure and fabs/frsp regalloc differ |
| 1206 | npcdrv.c | npcDisp_general | medium | 164 | incomplete | 89.76 | 6 | wip/npcDisp_general 85e1669 | only r30/r31 swap (pose vs npc) remained; header changed to real prototype |
| 1207 | npcdrv.c | npcPartDisp_general | medium | 164 | yes | 100 | 3 | da7070f | needed owner loaded before pose local; header signature changed |
| 1208 | npcdrv.c | func_801c01dc | medium | 168 | yes | 100 | 3 | 45e8b79 | header changed to bool(npc,part,flags); only pool labels differ |
| 1209 | npcdrv.c | func_801c23b0 | medium | 168 | yes | 100 | 6 | cfb0af8 | inlined npcGetPartById plus extra parts==0 early return |
| 1210 | npcdrv.c | func_801ca310 | medium | 168 | incomplete | 64.14 | 6 | wip/func_801ca310 518fe45 | float mul and reg numbering hard; no exact match |
| 1211 | npcdrv.c | npcNameToPtr | medium | 168 | incomplete | 94.00 | 6 | wip/npcNameToPtr 81eaf82 | num/wp register swap and string pool offsets remain |
| 1212 | npcdrv.c | npcReset | medium | 172 | yes | 100 | 1 | c2b45cf | label-only diffs; float assumed 0.0 |
| 1213 | npcdrv.c | npcUpdateSetupFile | medium | 176 | incomplete | 97.50 | 6 | wip/npcUpdateSetupFile c927965 | table copy inside loop matched; branch layout of pre-check ==6 not reproduced |
| 1214 | npcdrv.c | func_801b24c0 | medium | 180 | yes | 100 | 4 | f94bd1e | float pool label only; result var with 0 init fixed branches |
| 1215 | npcdrv.c | func_801cbfe8 | medium | 184 | yes | 100 | 1 | 54fffcc | pool labels only; casts on raw offsets |
| 1216 | npcdrv.c | func_801d23dc | medium | 188 | yes | 100 | 2 | e12b29f | return type void (header changed for 4 fns); raw offsets |
| 1217 | npcdrv.c | func_801d2498 | medium | 188 | yes | 100 | 1 | e4374e5 | copy of func_801d23dc with func_80043ca4 |
| 1218 | npcdrv.c | npcInit | medium | 188 | yes | 100 | 1 | ab5f928 | straightforward |
| 1219 | npcdrv.c | func_801aabe4 | medium | 192 | incomplete | 97.92 | 5 | wip/func_801aabe4 e3794d7 | only redundant bne after beq differs; tried else-if, switch |
| 1220 | npcdrv.c | func_801aef10 | medium | 192 | yes | 100 | 4 | 083ae99 | needed NPC overlay struct with name field so strcmp arg is not hoisted |
| 1221 | npcdrv.c | func_801c3720 | medium | 196 | incomplete | 94.96 | 4 | wip/func_801c3720 6cf1a18 | regs fixed by decl order; only bne+b branch shape and string pool differ |
| 1222 | npcdrv.c | func_801b2574 | medium | 204 | yes | 100 | 3 | fcb597a | calls func_801b24c0 (inlined) then func_801b20dc; header sig changed |
| 1223 | npcdrv.c | func_801b285c | medium | 204 | yes | 100 | 2 | deefd35 | inlined func_801b24c0 body; header sig changed |
| 1224 | npcdrv.c | func_801c0284 | medium | 204 | incomplete | 83.41 | 6 | wip/func_801c0284 6278f35 | register alloc: part in r3 vs r8, string pool offsets; assert tail-calls needed else-less returns |
| 1225 | npcdrv.c | func_801cf0a0 | medium | 204 | yes | 100 | 5 | 62a03d7 | needed inline helper with explicit r=0/1 branches |
| 1226 | npcdrv.c | func_801b4fcc | medium | 212 | functionally complete | 99.43 | 3 | wip/func_801b4fcc 84ee4b1 | register numbering only; int copy of Vec3, pose-relative offsets |
| 1227 | npcdrv.c | func_801bd4ac | medium | 216 | yes | 100 | 2 | ddad12a | only float pool label differs |
| 1228 | npcdrv.c | func_801c8000 | medium | 216 | functionally complete | 98.80 | 3 | wip/func_801c8000 dc5e762 | register numbering only; a1 unnamed param |
| 1229 | npcdrv.c | func_801c3cb4 | medium | 224 | yes | 100 | 3 | 16b62ef | id at +4 raw s32, init order of locals |
| 1230 | npcdrv.c | npcSetStayPose | medium | 228 | yes | 100 | 1 | 848c70f | inlined npcNameToPtr_NoAssert, first try |
| 1231 | npcdrv.c | npcSetTalkPose | medium | 228 | yes | 100 | 2 | e3fdf79 | twin of npcSetStayPose with pose 3; header decl added |
| 1232 | npcdrv.c | func_801c3a84 | medium | 232 | incomplete | 97.64 | 3 | wip/func_801c3a84 2ad19be | assert2 with 3 strings; local order for f2/f3; only pool diffs |
| 1233 | npcdrv.c | func_801cd124 | medium | 236 | incomplete | 79.19 | 6 | wip/func_801cd124 8ba0695 | scheduling/reg alloc of 0.35 const and old value differ; header changed to NPCEntry* sig |
| 1234 | npcdrv.c | func_801cd5e8 | medium | 236 | incomplete | 96.86 | 3 | wip/func_801cd5e8 4fddd86 | only register numbering diffs; header changed to real prototype |
| 1235 | npcdrv.c | func_801c3bc4 | medium | 240 | incomplete | 94.25 | 6 | wip/func_801c3bc4 a4c166d | npc+0x5c arg hoisted by MWCC, extra reg |
| 1236 | npcdrv.c | npcSetAnimSub | medium | 248 | yes | 100 | 3 | f0d9240 | locals order result,part,mask,p |
| 1237 | npcdrv.c | func_801aada8 | medium | 252 | incomplete | 97.62 | 6 | wip/func_801aada8 8224840 | gravity branch layout and float compare order not matched |
| 1238 | npcdrv.c | func_801b5118 | medium | 252 | yes | 100 | 3 | a0962bf | pool labels only; header prototype changed |
| 1239 | npcdrv.c | func_801be6cc | medium | 252 | yes | 100 | 3 | 009559c | only symbol-name diff |
| 1240 | npcdrv.c | func_801bf6a4 | medium | 252 | functionally complete | 99.44 | 3 | wip/func_801bf6a4 0f794d9 | register numbering only (i vs name regs swapped); changed header sig |
| 1241 | npcdrv.c | func_801d2208 | medium | 252 | yes | 100 | 3 | b96a519 | return type s32 in header; cast call to void(*)(args) |
| 1242 | npcdrv.c | func_801aaca4 | medium | 260 | yes | 100 | 2 | 31be7db | needed 3-level manual unroll of recursion |
| 1243 | npcdrv.c | func_801c3968 | medium | 268 | incomplete | 97.96 | 6 | wip/func_801c3968 bd3ab44 | inline part lookup helper with return; string pool offsets only |
| 1244 | npcdrv.c | func_801cc8d0 | medium | 268 | yes | 100 | 3 | 366872a | pool-only diffs; header proto changed to take NPCEntry* |
| 1245 | npcdrv.c | func_801afefc | medium | 272 | incomplete | 96.60 | 4 | wip/func_801afefc cec00bf | gave up at 4/6: only string-pool addressing differs (r30 base vs r3 offset in assert call) |
| 1246 | npcdrv.c | func_801b0154 | medium | 272 | yes | 100 | 3 | d15ee84 | only sda label name differs |
| 1247 | npcdrv.c | func_801cd834 | medium | 296 | yes | 100 | 3 | ad2334d | pool labels only |
| 1248 | npcdrv.c | func_801ccce0 | medium | 304 | incomplete | 81.50 | 5 | wip/func_801ccce0 4057d0b | gave up at 5/6: frame too large, Vec3 locals/stack layout not matched |
| 1249 | npcdrv.c | func_801cd6d4 | medium | 304 | incomplete | 96.11 | 6 | wip/func_801cd6d4 7ce0660 | dead Vec3 stack stores, frame size and reg order unmatched |
| 1250 | npcdrv.c | func_801cce10 | medium | 316 | incomplete | 98.72 | 6 | wip/func_801cce10 35368fb | Vec3 stack layout / frame size and fadds register order not matched |
| 1251 | npcdrv.c | func_801b000c | medium | 328 | incomplete | 97.74 | 3 | wip/func_801b000c 2e8bb57 | register numbering only; entry stride needed pad to 0x748 |
| 1252 | npcdrv.c | func_801adda4 | medium | 332 | yes | 100 | 5 | 7138f70 | Vec3 init after angleABf call; header prototype fixed |
| 1253 | npcdrv.c | func_801d1424 | medium | 348 | incomplete | 97.99 | 6 | wip/func_801d1424 d2fef37 | inlined part lookup with asserts; register order/loop shape mismatched |
| 1254 | npcdrv.c | npcHandleHitXp | medium | 352 | functionally complete | 99.20 | 5 | wip/npcHandleHitXp cd568e8 | register numbering and fmadd; used temps |
| 1255 | npcdrv.c | func_801cc9dc | medium | 356 | functionally complete | 99.65 | 4 | wip/func_801cc9dc 34dc964 | functionally complete; fmuls operand order, b+8 arg |
| 1256 | npcdrv.c | func_801c498c | medium | 368 | yes | 100 | 3 | 1db8444 | pool label only; header sig changed, cast func_801c45a4 |
| 1257 | npcdrv.c | func_801c85ec | medium | 372 | yes | 100 | 3 | c1e47db | pool constants unknown; zero-literal inline fixed it |
| 1258 | npcdrv.c | func_801ccb68 | medium | 372 | incomplete | 90.97 | 6 | wip/func_801ccb68 4233528 | frame size 0x70 vs 0x40 and reg numbering unresolved; float pool guessed 0.5/90 |
| 1259 | npcdrv.c | func_801d10cc | medium | 372 | incomplete | 94.52 | 6 | wip/func_801d10cc 86b7a44 | register numbering of inlined part lookup (r8 vs r3) not fixed |
| 1260 | npcdrv.c | func_801cd210 | medium | 388 | incomplete | 93.75 | 6 | wip/func_801cd210 7d9831f | frame 0x50 vs 0x30 and reg order (npc r29 vs r28); mario ptr/Vec3 locals unresolved |
| 1261 | npcdrv.c | npcTryCatchCard | medium | 392 | functionally complete | 99.90 | 5 | wip/npcTryCatchCard c71e297 | inline find helper, local order for stack slots; only r8 vs r4 for id |
| 1262 | npcdrv.c | func_801bcc8c | medium | 416 | incomplete | 99.93 | 6 | wip/func_801bcc8c 786d9ee | cond polarity of camCheck3d branch not matched; floats guessed 0.0/1.0 |
| 1263 | npcdrv.c | func_801c8b98 | medium | 432 | incomplete | 96.12 | 6 | wip/func_801c8b98 f344388 | instruction scheduling of Vec3 copies/query setup not matched |
| 1264 | npcdrv.c | func_801ccf74 | medium | 432 | yes | 100 | 3 | c9f48f9 | lazy Vec3 init in blocks; knockDir Vec3 field avoids CSE of address |
| 1265 | npcdrv.c | func_801b0d10 | medium | 452 | yes | 100 | 3 | cfb2a64 | vec3 decl order a1,a2,b1,b2; header prototypes |
| 1266 | npcdrv.c | npcTimerDisp | medium | 464 | functionally complete | 99.87 | 5 | wip/npcTimerDisp 1e79990 | register order and Vec3i copy; only init order/pool diffs |
| 1267 | npcdrv.c | func_801b33a0 | medium | 476 | incomplete | 86.78 | 6 | wip/func_801b33a0 f066fb4 | loop over 4 slots at other+0x4c0 got unrolled or not ctr-based; locals order/regs differ |
| 1268 | npcdrv.c | npcTimerMain | medium | 476 | incomplete | 98.45 | 6 | wip/npcTimerMain ae012bb | 64-bit time math; only register numbering of locals (g/clk/off/t) off |
| 1269 | npcdrv.c | func_801bc7cc | medium | 480 | yes | 100 | 4 | 97affeb | only pool label diffs; added 0x4ac/0x4b4 fields, fabsf |
| 1270 | npcdrv.c | func_801d2028 | medium | 480 | yes | 100 | 5 | f545161 | switch needed explicit empty case 0/3; header prototype changed |
| 1271 | npcdrv.c | func_801cd404 | medium | 484 | incomplete | 80.53 | 6 | wip/func_801cd404 5e02d2f | dead Vec3 temp stores and savegpr count/frame not matched; arg3 is Vec3* pos, knockDir at 0x68c |
| 1272 | npcdrv.c | func_801d1240 | medium | 484 | incomplete | 97.73 | 6 | wip/func_801d1240 6f72a0c | inline part lookup asserts; dead branches after first assert and id reg r8 not reproduced; unused args unnamed |
| 1273 | npcdrv.c | func_801ceeac | medium | 500 | incomplete | 89.24 | 6 | wip/func_801ceeac ad3998e | switch case order and tribeId range check; leftover reg swaps r0/r4 |
| 1274 | npcdrv.c | func_801bc5d0 | medium | 508 | yes | 100 | 3 | 2ec7e74 | overlay casts; only labels differ |
| 1275 | npcdrv.c | func_801be7c8 | medium | 508 | incomplete | 92.40 | 6 | wip/func_801be7c8 7a1067f | be14c inline expansion and r3/r4 for flag10 differed; header prototype changed |
| 1276 | npcdrv.c | func_801b0264 | medium | 540 | functionally complete | 99.07 | 6 | wip/func_801b0264 98001fd | register numbering only; u16 vs s32 flags for clrrwi |
| 1277 | npcdrv.c | func_801b2640 | medium | 540 | incomplete | 92.13 | 6 | wip/func_801b2640 49b2faa | switch case order 2,3,1 matched; 4 extra lines/label numbering unresolved near end |
| 1278 | npcdrv.c | func_801cd95c | medium | 552 | yes | 100 | 5 | 3c2ac1b | Vec3 copies need s32 casts; matrix axis is 'z'; hoisted Vec3 locals in stack order |
| 1279 | npcdrv.c | _npcSetAnim | medium | 564 | incomplete | 90.48 | 6 | wip/_npcSetAnim ad47794 | flags/string pool, add operand order, alpha branch layout left |
| 1280 | npcdrv.c | npcDropFromCatch | medium | 596 | yes | 100 | 3 | 5fbd12d | stack Vec3 order reversed, if/else for marioCheck3d |
| 1281 | npcdrv.c | func_801bd584 | medium | 600 | incomplete | 72.30 | 6 | wip/func_801bd584 3169589 | z-vector int zero stores and scheduling of vec swap not matched |
| 1282 | npcdrv.c | npcAddPart | medium | 616 | incomplete | 79.75 | 6 | wip/npcAddPart 0a52a80 | color/Vec3 stack temps hard to reproduce; frame size mismatch |
| 1283 | npcdrv.c | npcUpdateSetupFile1To2 | medium | 640 | incomplete | 49.21 | 6 | wip/npcUpdateSetupFile1To2 8507dc2 | struct copy loop emitted as 8-byte/iter not 0x70/iter; could not find source form |
| 1284 | npcdrv.c | func_801cc644 | large | 652 | incomplete | 97.29 | 8 | wip/func_801cc644 41c1c7d | dead Vec3 temp stores and 0.5 mul operand order not matched |
| 1285 | npcdrv.c | func_801d1d7c | large | 684 | yes | 100 | 3 | 50e85a0 | switch jumptable label only differs; header signature fixed |
| 1286 | npcdrv.c | npcDispSub | large | 740 | incomplete | - | 8 | wip/npcDispSub 44c07bb | gave up at 8/8: saved register numbering of params differs; header prototypes for npcDispSub/mtx_setup changed |
| 1287 | npcdrv.c | func_801ca448 | large | 768 | yes | 100 | 5 | 3691476 | NPCEntry/NPCAnim args; any declared first for regs; nested chain for second slot search |
| 1288 | npcdrv.c | npcUpdateSetupFile0To1 | large | 788 | incomplete | 69.75 | 8 | wip/npcUpdateSetupFile0To1 a37fdd9 | 100-group copy loop matched; tail copy/regalloc after loop differs |
| 1289 | npcdrv.c | npcReadSetupFile | large | 800 | incomplete | 95.97 | 6 | wip/npcReadSetupFile f88a328 | gave up at 6/8: table copy inside loop; string pool base differs, 6 lines short unknown |
| 1290 | npcdrv.c | func_801bde20 | large | 812 | incomplete | 74.82 | 8 | wip/func_801bde20 8428ca3 | frame layout: dir/pos Vec3 slot order; hoisted copies |
| 1291 | npcdrv.c | func_801bb6fc | large | 832 | incomplete | 92.65 | 8 | wip/func_801bb6fc f98be2e | Frame too big (extra Vec3 temps), stack layout and Vec3 copies not matched |
| 1292 | npcdrv.c | func_801ca768 | large | 844 | yes | 100 | 6 | fb5e2fa | u32 sfx id (addis compare), inline sfx helper |
| 1293 | npcdrv.c | func_801d02ac | large | 868 | yes | 100 | 5 | 65b1b37 | hoisted table index before switch; only pool label diffs |
| 1294 | npcdrv.c | npcDelete | large | 872 | incomplete | - | 8 | wip/npcDelete-2 2c22e48 | wip form; wp/num register swap r27/r28 in inlined name lookup unresolved |
| 1295 | npcdrv.c | func_801b20dc | large | 900 | incomplete | 94.69 | 8 | wip/func_801b20dc 8b7ab0c | float zero cmp order fixed with decl order; rest label/pool only; header UNKNOWN_FUNCTION changed to prototype |
| 1296 | npcdrv.c | func_801ceb08 | large | 932 | incomplete | 75.23 | 7 | wip/func_801ceb08 c1c76ea | gave up at 7/8: large; zero Vec3 init hoisting and stack slot order (zz at 0x38) not matched |
| 1297 | npcdrv.c | func_801c8760 | large | 996 | incomplete | 96.02 | 8 | wip/func_801c8760 d8657f0 | branch/range-check structure and rate load order not matched; bool marioCheck3d ternary |
| 1298 | npcdrv.c | func_801c45a4 | large | 1000 | incomplete | 96.12 | 8 | wip/func_801c45a4 db46028 | regs matched; cmd-lookup loop order and blt/b branch layout differ |
| 1299 | npcdrv.c | func_801b5214 | large | 1120 | incomplete | 87.53 | 8 | wip/func_801b5214 f75fc5f | stack layout/frame 0x10 smaller than original; color temp slots and vec order not resolved |
| 1300 | npcdrv.c | npcEntryFromSetupEnemy | large | 1128 | incomplete | 72.60 | 8 | wip/npcEntryFromSetupEnemy 2350b07 | struct copy staging/frame 0x30 too big, regs pressure not reproduced |
| 1301 | npcdrv.c | func_801b8064 | large | 1136 | incomplete | 92.99 | 7 | wip/func_801b8064 11850b7 | gave up at 7/8: large; line count matches, register numbering unresolved; 2 builds wasted by sed mishap |
| 1302 | npcdrv.c | npcUpdateSetupFile2To3 | large | 1180 | incomplete | 28.26 | 8 | wip/npcUpdateSetupFile2To3 c9b6be2 | chunk-of-8 blob copy unrolled pattern not found; last build had a typo, final source untested |
| 1303 | npcdrv.c | npcEntryFromTemplate | large | 1184 | incomplete | 97.81 | 7 | wip/npcEntryFromTemplate 85f53a8 | gave up at 7/8: pool/regs; 2 extra lines in unknown spot, drop-item loop likely |
| 1304 | npcdrv.c | npcUpdateSetupFile4To5 | large | 1196 | incomplete | 73.68 | 8 | wip/npcUpdateSetupFile4To5 0eb23ec | struct copy order near-miss; scheduling r7/r8 only |
| 1305 | npcdrv.c | func_801cb274 | large | 1248 | incomplete | 79.31 | 7 | wip/func_801cb274 b6128dc | gave up at 7/8: dedup of 64x16 string table; structure matches but original uses bytewise struct copy (unknown struct), reg numbering differs |
| 1306 | npcdrv.c | func_801cc150 | large | 1268 | incomplete | 92.59 | 8 | wip/func_801cc150 d5b29d4 | frame 0xc0 vs 0x60, Vec3 locals scalarized, inline defense assert helper, reg numbering off |
| 1307 | npcdrv.c | npcUpdateSetupFile3To4 | large | 1284 | incomplete | 78.82 | 8 | wip/npcUpdateSetupFile3To4 24b0ef2 | struct-copy unroll style from 4To5; tail 4-entry copy and r7/r8 scheduling off |
| 1308 | npcdrv.c | func_801be9c4 | large | 1296 | incomplete | 97.04 | 7 | wip/func_801be9c4 53eabb8 | gave up at 7/8: large; close structurally. Left: frame 0x10 short (orig has dead f32 stack stores at 0x10/0x20 around Vec3 at 0x14; used volatile locals), fmadd fusion on npc.y+h*scale, fmuls operand order/0.5 double reg |
| 1309 | npcdrv.c | npcUpdateSetupFile5To6 | large | 1304 | incomplete | 76.49 | 7 | wip/npcUpdateSetupFile5To6 c497b71 | gave up at 7/8: unrolled copy loop reg numbering r7/r8 and tail differ |
| 1310 | npcdrv.c | func_801aefd0 | large | 1324 | yes | 100 | 3 | 4d710b4 | overlay struct; sfx call before state stores; last fix (struct size pad 0x748) unbuilt |
| 1311 | npcdrv.c | func_801c3050 | large | 1452 | incomplete | 91.35 | 8 | wip/func_801c3050 cf7b8fc | frame size fixed via c=a copy; remaining: pose pointer kept in r26 (&part->animPoseId, vec at r26+0x138), flag2c reg, fp scheduling |
| 1312 | npcdrv.c | func_801bd86c | large | 1460 | incomplete | 77.39 | 8 | wip/func_801bd86c 760876b | register numbering/FPR allocation and 6 extra lines unresolved; logic reconstructed |
| 1313 | npcdrv.c | func_801d1580 | large | 1564 | incomplete | 90.07 | 8 | wip/func_801d1580 363bd2e | stack layout: query at 0x78 vs orig 0x74, insn order diffs; 129 diff lines |
| 1314 | npcdrv.c | func_801b7a20 | large | 1604 | incomplete | 91.58 | 8 | wip/func_801b7a20 6cdc63f | frame size off by 0x10, inlined cmd/part lookups; could not see later diff lines |
| 1315 | npcdrv.c | func_801c4afc | large | 1604 | incomplete | - | 8 | wip/func_801c4afc d2abafd | large switch tree and ctr hoist not matched |
| 1316 | npcdrv.c | func_801b73cc | large | 1620 | incomplete | 87.94 | 8 | wip/func_801b73cc 52f0c1f | large inline-heavy hitbox test; regalloc/frame off (extra fp const) |
| 1317 | npcdrv.c | func_801c9ae4 | large | 1644 | incomplete | 88.71 | 8 | wip/func_801c9ae4 b8baafa | structure matches; saved-reg numbering off (one fewer hoisted loop count reg, decl order tried) |
| 1318 | npcdrv.c | func_801bce2c | large | 1664 | incomplete | 74.85 | 7 | wip/func_801bce2c 76156fd | gave up at 7/8: large; zero-const hoisted into f28, base Vec3 in regs vs stack, frame 0x100 vs 0x110 |
| 1319 | npcdrv.c | func_801beed4 | large | 1664 | incomplete | 60.22 | 6 | wip/func_801beed4 99e0dc3 | gave up at 6/8: large; prologue FPR count off by one (13 vs 14 saved), could not see full diff |
| 1320 | npcdrv.c | func_801b19e4 | large | 1784 | incomplete | 99.17 | 8 | wip/func_801b19e4 26de28b | structure matches; only loop-variable register numbering differs |
| 1321 | npcdrv.c | func_801cab2c | large | 1852 | incomplete | 95.11 | 8 | wip/func_801cab2c 3675592 | register allocation off (skip/is2d regs, hoisted zero); inline asserts/cmd lookups modelled |
| 1322 | itemdrv.c | itemMain | huge | 3684 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1323 | itemdrv.c | func_8007a758 | huge | 3700 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1324 | itemdrv.c | func_8007dd50 | tiny | 16 | yes | 100 | 3 | 3378f8a | label-only diff |
| 1325 | itemdrv.c | itemGetWork | tiny | 8 | yes | 100 | 3 | 7fefe88 | static wp; label-only diff |
| 1326 | itemdrv.c | func_80077c48 | small | 72 | yes | 100 | 3 | 2933cf9 | decl order i after entry |
| 1327 | itemdrv.c | func_80077c90 | small | 72 | yes | 100 | 3 | 3363e4e | same |
| 1328 | itemdrv.c | func_8007d868 | small | 76 | yes | 100 | 3 | 73d7bd7 | flag chain |
| 1329 | itemdrv.c | itemCheckForId | small | 72 | yes | 100 | 3 | b7692d6 | simple |
| 1330 | itemdrv.c | itemReInit | small | 72 | yes | 100 | 3 | b2c2e90 | simple; only sda label diff |
| 1331 | itemdrv.c | itemInit | small | 116 | yes | 100 | 3 | 13ba93d | label-only diffs |
| 1332 | itemdrv.c | func_80077724 | medium | 132 | yes | 100 | 2 | d6e5425 | easy; header sig changed to (s32, ItemEntry*) |
| 1333 | itemdrv.c | itemNameToPtr | medium | 132 | functionally complete | 99.09 | 5 | wip/itemNameToPtr 34b2a0b | register numbering of w/num swapped only |
| 1334 | itemdrv.c | func_8007bc2c | medium | 160 | incomplete | 97.62 | 3 | wip/func_8007bc2c a541a42 | inlined itemNameToPtr; only register numbering differs |
| 1335 | itemdrv.c | itemSetAnim | medium | 164 | incomplete | 97.68 | 3 | wip/itemSetAnim b6c56ed | inlined itemNameToPtr; only register numbering differs |
| 1336 | itemdrv.c | itemDelete | medium | 172 | yes | 100 | 1 | 61e6db3 | matched first build |
| 1337 | itemdrv.c | func_8007be24 | medium | 192 | yes | 100 | 3 | c07a2ad | bf/f decl order fixed regs; fabsf compare |
| 1338 | itemdrv.c | func_8007e0e4 | medium | 196 | yes | 100 | 2 | b1005c1 | stride fix and local order |
| 1339 | itemdrv.c | func_8007dd60 | medium | 240 | yes | 100 | 3 | 7c5c049 | stride fix; pool/label only |
| 1340 | itemdrv.c | func_8007d454 | medium | 276 | incomplete | 93.49 | 5 | wip/func_8007d454 a760634 | gave up at 5/6: flag store ordering and register numbering not matched |
| 1341 | itemdrv.c | func_8007d568 | medium | 284 | functionally complete | 98.45 | 4 | wip/func_8007d568 02ed156 | itemDelete inline fixed by dont_inline; reg numbering remains |
| 1342 | itemdrv.c | func_8007dc24 | medium | 300 | yes | 100 | 4 | 112af36 | only label diffs (wp symbol); needed per-use wp casts to avoid reg caching |
| 1343 | itemdrv.c | func_8007d684 | medium | 320 | functionally complete | 99.31 | 3 | wip/func_8007d684 96445f6 | register numbering only; local flags var |
| 1344 | itemdrv.c | func_80079468 | medium | 336 | incomplete | 98.76 | 4 | wip/func_80079468 eea03a8 | gave up at 4/6: only string pool/jumptable symbol diffs |
| 1345 | itemdrv.c | itemTypeNameToId | medium | 344 | incomplete | 98.81 | 3 | wip/itemTypeNameToId 08d07a3 | gave up at 3/6: string pool base only; prefixes guessed |
| 1346 | itemdrv.c | func_8007ce34 | medium | 396 | yes | 100 | 6 | 975a7fe | query struct needed enclosing struct with vec for stack alignment |
| 1347 | itemdrv.c | func_8007a598 | medium | 448 | incomplete | 97.37 | 6 | wip/func_8007a598 87bf0f8 | register alloc: entry r31 vs r30, msg/width r30 vs r31 |
| 1348 | itemdrv.c | func_8007cfc0 | medium | 564 | yes | 100 | 1 | fd73033 | matched first build |
| 1349 | itemdrv.c | func_800795b8 | medium | 604 | incomplete | 97.25 | 6 | wip/func_800795b8 b2dcdcc | float reg numbering of td/t0/dy; logic matches |
| 1350 | itemdrv.c | func_8007d1f4 | medium | 608 | functionally complete | 99.93 | 4 | wip/func_8007d1f4 69995e6 | register order of cmpw only; pane compare |
| 1351 | itemdrv.c | func_8007de50 | large | 660 | incomplete | 98.15 | 7 | wip/func_8007de50 e40a4d8 | gave up at 7/8: functionally complete; only string/float pool offsets differ |
| 1352 | itemdrv.c | func_8007a2e0 | large | 696 | incomplete | 98.32 | 7 | wip/func_8007a2e0 93d44ad | gave up at 7/8: large; sin/cos reg numbering f28/f29 swapped, s64 tick macros |
| 1353 | itemdrv.c | func_8007d8fc | large | 808 | incomplete | 96.62 | 8 | wip/func_8007d8fc fe798ee | large; compare operand order |
| 1354 | itemdrv.c | itemHandlePickupEffect | large | 1184 | yes | 100 | 6 | 7fb6db7 | cast hpGain to u16 for lhz |
| 1355 | itemdrv.c | func_8007bee4 | large | 1236 | incomplete | 91.98 | 8 | wip/func_8007bee4 5c54ca3 | large float/hit func; frame 0x10 off, regs differ; vec init idiom guessed |
| 1356 | itemdrv.c | func_80079df4 | large | 1260 | incomplete | 93.89 | 8 | wip/func_80079df4 d5d96c1 | large; state machine with dead tick conversions; fpr numbering/scheduling diffs remain (scoped locals fixed dt reg) |
| 1357 | itemdrv.c | func_8007c3b8 | large | 1332 | incomplete | 81.46 | 8 | wip/func_8007c3b8 54c16ca | large; stack layout fixed, fp/gpr reg alloc and scale CSE differ |
| 1358 | itemdrv.c | func_8007c8ec | large | 1352 | incomplete | 78.03 | 7 | wip/func_8007c8ec 4d3be2a | gave up at 7/8: register pressure (extra f26), loop code shape mismatch; 260 diff lines |
| 1359 | itemdrv.c | func_80079814 | large | 1504 | incomplete | 99.92 | 8 | wip/func_80079814 56a6831 | regs only: 0.125 fmuls operand order, last-block lha/lwz regs, fixed with s64 cast, dont_inline itemDelete, switch(state) |
| 1360 | itemdrv.c | itemCollect | large | 1632 | incomplete | 99.63 | 7 | wip/itemCollect d6a952a | gave up at 7/8: only beq/b branch shape differs (2 lines); dont_inline needed |
| 1361 | itemdrv.c | itemEntry | large | 2044 | incomplete | 92.13 | 8 | wip/itemEntry-2 3d6ad6f | wip start; extra saved regs r20-21 vs orig; not solved |
| 1362 | hud.c | hudDisp | huge | 3612 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1363 | hud.c | func_8019b0dc | huge | 3496 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1364 | hud.c | func_80199c74 | tiny | 20 | yes | 100 | 1 | cc1b941 | easy |
| 1365 | hud.c | func_80199c88 | tiny | 20 | yes | 100 | 1 | d544c98 | easy |
| 1366 | hud.c | func_80199c9c | tiny | 20 | yes | 100 | 1 | 4f06a30 | easy |
| 1367 | hud.c | func_80199cb0 | tiny | 20 | yes | 100 | 1 | 111977c | easy |
| 1368 | hud.c | func_8019be84 | tiny | 36 | yes | 100 | 1 | f976ce0 | easy |
| 1369 | hud.c | func_8019bea8 | tiny | 12 | yes | 100 | 1 | 4aaf596 | easy |
| 1370 | hud.c | hudGetPos | tiny | 28 | yes | 100 | 1 | 48ba05e | easy |
| 1371 | hud.c | hudHide | tiny | 60 | yes | 100 | 1 | c0eea8e | easy |
| 1372 | hud.c | hudStartCountdown | tiny | 52 | yes | 100 | 3 | ac93f25 | local ptr |
| 1373 | hud.c | hudUnhideAlt | tiny | 64 | yes | 100 | 1 | a53e733 | easy |
| 1374 | hud.c | func_80199b0c | small | 80 | yes | 100 | 1 | 9de838b | simple flags |
| 1375 | hud.c | func_80199b5c | small | 76 | yes | 100 | 1 | c8caca5 | simple flags |
| 1376 | hud.c | hudLoadStats | small | 80 | yes | 100 | 1 | 1d247a2 | named hud fields |
| 1377 | hud.c | func_80199cf8 | medium | 160 | yes | 100 | 1 | f4ed7a3 | straightforward |
| 1378 | hud.c | hudUnhide | medium | 204 | yes | 100 | 1 | 8bc641d | matched first try |
| 1379 | hud.c | hudInit | medium | 240 | yes | 100 | 2 | f8e61cf | overlay offsets via casts |
| 1380 | hud.c | func_8019af88 | medium | 300 | incomplete | 89.36 | 6 | wip/func_8019af88 4a02280 | unrolled 2x5 struct stores; output truncated, diff in loop body unclear |
| 1381 | hud.c | hudReInit | medium | 428 | functionally complete | 99.49 | 3 | wip/hudReInit f681123 | only r30/r31 swap of zero vs wp |
| 1382 | hud.c | hudUpdateStats | large | 980 | incomplete | 94.87 | 8 | wip/hudUpdateStats cf2eebc | inline step helper, per-use locals, 0x18c as u32; only string pool/lbz sched diffs |
| 1383 | hud.c | hudMain | large | 1428 | functionally complete | 99.83 | 5 | wip/hudMain-2 f92526b | ported wip; motionId+0xffe1 trick for addis |
| 1384 | winmgr.c | func_8003bc78 | huge | 3120 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1385 | winmgr.c | func_8003c9d8 | huge | 2260 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1386 | winmgr.c | func_8003d2ac | huge | 4916 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1387 | winmgr.c | func_8003c9d0 | tiny | 8 | yes | 100 | 2 | 3614d14 | needed prototype |
| 1388 | winmgr.c | winMgrAction | tiny | 24 | yes | 100 | 2 | be38079 | flag bit 2, s32 return |
| 1389 | winmgr.c | winMgrCloseAutoDelete | tiny | 60 | yes | 100 | 1 | ee995ab | trivial |
| 1390 | winmgr.c | winMgrOpen | tiny | 48 | yes | 100 | 1 | 597d02d | named state/timer fields |
| 1391 | winmgr.c | winMgrSetParam | tiny | 32 | yes | 100 | 1 | 5b7d495 | added id arg to header |
| 1392 | winmgr.c | winMgrSetPriority | tiny | 32 | yes | 100 | 1 | 06663bb | trivial |
| 1393 | winmgr.c | winmgrReInit | tiny | 24 | yes | 100 | 2 | 15f17d0 | needed string.h |
| 1394 | winmgr.c | func_8003c8a8 | small | 100 | yes | 100 | 3 | 34b665a | u16 cast for lhzx |
| 1395 | winmgr.c | winMgrInit | small | 68 | yes | 100 | 1 | 521cfb8 | straight |
| 1396 | winmgr.c | func_8003c90c | medium | 196 | yes | 100 | 1 | a3cf842 | matched first try |
| 1397 | winmgr.c | winMgrEntry | medium | 228 | yes | 100 | 3 | 20ef3bb | needed system.h include; entry declared before i; flags=0 then /=1 |
| 1398 | winmgr.c | winMgrMain | medium | 244 | yes | 100 | 1 | 02f0af6 | label-only diffs, matched first try |
| 1399 | winmgr.c | func_8003e954 | medium | 504 | incomplete | 78.82 | 6 | wip/func_8003e954 0df809a | color const bytes from sdata2 unmatched; alpha reg order |
| 1400 | winmgr.c | winMgrSeq | large | 764 | incomplete | 99.42 | 5 | wip/winMgrSeq 9aed11a | gave up at 5/8: only entry beq/b branch shape differs; tried if/else, goto, return variants |
| 1401 | winmgr.c | func_8003e5e0 | large | 884 | incomplete | 93.46 | 8 | wip/func_8003e5e0 dd7167f | tail scheduling and fmuls order differ; strings/pool offsets only otherwise |
| 1402 | winmgr.c | winMgrDisp | large | 1004 | incomplete | 87.72 | 8 | wip/winMgrDisp 6825891 | per-call GXColor temps/stack layout not matched |
| 1403 | charpixlitemwin.c | charPixlItemWinOpen | huge | 3392 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1404 | charpixlitemwin.c | func_80196174 | huge | 2152 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1405 | charpixlitemwin.c | func_80196c8c | huge | 2232 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1406 | charpixlitemwin.c | func_801976e8 | huge | 2896 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1407 | charpixlitemwin.c | charPixlItemWinInit | tiny | 16 | yes | 100 | 1 | fa9efa4 | x |
| 1408 | charpixlitemwin.c | func_801969dc | tiny | 12 | yes | 100 | 1 | a48bba1 | x |
| 1409 | charpixlitemwin.c | func_80197544 | tiny | 12 | yes | 100 | 1 | 149df87 | x |
| 1410 | charpixlitemwin.c | func_80198238 | tiny | 12 | yes | 100 | 1 | d90e561 | x |
| 1411 | charpixlitemwin.c | func_80198290 | tiny | 4 | yes | 100 | 1 | 09ae457 | tail call |
| 1412 | charpixlitemwin.c | func_801982ac | tiny | 4 | yes | 100 | 3 | 14c1233 | needed header proto |
| 1413 | charpixlitemwin.c | func_801982b0 | tiny | 4 | yes | 100 | 1 | 8b0c47e | tail call |
| 1414 | charpixlitemwin.c | func_801982b4 | tiny | 12 | yes | 100 | 1 | 14fde70 | x |
| 1415 | charpixlitemwin.c | func_801982c0 | tiny | 4 | yes | 100 | 1 | 1e256e6 | empty |
| 1416 | charpixlitemwin.c | func_801984f0 | tiny | 4 | yes | 100 | 1 | d97fc3b | empty |
| 1417 | charpixlitemwin.c | charPixlItemWinIsClosed | tiny | 20 | yes | 100 | 1 | c8b2b5c | trivial |
| 1418 | charpixlitemwin.c | charPixlItemWinReInit | tiny | 16 | yes | 100 | 1 | 283cd7a | trivial |
| 1419 | charpixlitemwin.c | deleteCharTab | tiny | 60 | yes | 100 | 1 | d93424d | trivial |
| 1420 | charpixlitemwin.c | deleteItemTab | tiny | 60 | yes | 100 | 1 | cd9cffe | trivial |
| 1421 | charpixlitemwin.c | deletePixlTab | tiny | 60 | yes | 100 | 1 | 3935f3f | trivial |
| 1422 | charpixlitemwin.c | dispCharTab | tiny | 16 | yes | 100 | 1 | e76f771 | trivial |
| 1423 | charpixlitemwin.c | dispItemTab | tiny | 16 | yes | 100 | 1 | 84f8360 | trivial |
| 1424 | charpixlitemwin.c | dispPixlTab | tiny | 16 | yes | 100 | 1 | d20caef | trivial |
| 1425 | charpixlitemwin.c | func_80198294 | tiny | 24 | functionally complete | 98.33 | 4 | wip/func_80198294 0d6bef5 | r3 vs r4 register |
| 1426 | charpixlitemwin.c | charPixlItemWinGetNextWindow | small | 88 | yes | 100 | 1 | be88882 | first try |
| 1427 | charpixlitemwin.c | func_80196004 | small | 88 | incomplete | 97.95 | 3 | wip/func_80196004 93b8a0d | register numbering only |
| 1428 | charpixlitemwin.c | func_80195e64 | medium | 308 | incomplete | 98.70 | 3 | wip/func_80195e64 c50434b | gave up at 3/6: string pool offset only |
| 1429 | charpixlitemwin.c | initItemTab | medium | 332 | functionally complete | 98.80 | 3 | wip/initItemTab ad1ad88 | register numbering only |
| 1430 | charpixlitemwin.c | func_801982c4 | medium | 556 | incomplete | 93.27 | 6 | wip/func_801982c4 381b98d | p/title r30/r31 swap persists |
| 1431 | charpixlitemwin.c | initPixlTab | medium | 600 | incomplete | 78.37 | 5 | wip/initPixlTab 51481a1 | gave up at 5/6: sort loop uses extra saved regs (savegpr_26 vs 3 saved); swap temp/reg alloc not matched |
| 1432 | charpixlitemwin.c | func_801984f4 | large | 896 | incomplete | 99.55 | 8 | wip/func_801984f4 1ed39c9 | gave up at 8/8: only string-pool offset/label diffs remain (99.55%), functionally complete |
| 1433 | charpixlitemwin.c | dispTab | large | 948 | incomplete | 85.90 | 8 | wip/dispTab d57ad08 | large; hand-decoded, stuck on reg alloc (tab/type/win saved regs) and colour copy placement |
| 1434 | charpixlitemwin.c | func_80198874 | large | 1484 | incomplete | 74.54 | 7 | wip/func_80198874 d4f21de | gave up at 7/8: frame 0x10 larger than orig, cause not found; colours/loop structure reconstructed |
| 1435 | msgdrv.c | msgDisp | huge | 3276 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1436 | msgdrv.c | msgAnalize | huge | 6800 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1437 | msgdrv.c | msgWindow_Main | huge | 2060 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1438 | msgdrv.c | dvdCb | tiny | 48 | yes | 100 | 2 | 8899c1c | unnamed unused arg |
| 1439 | msgdrv.c | msgUnload | tiny | 32 | yes | 100 | 1 | 21b1b3b | easy |
| 1440 | msgdrv.c | msgPreLoad | small | 120 | incomplete | 88.00 | 3 | wip/msgPreLoad 5642298 | gave up at 3/4: reg/pool diffs only |
| 1441 | msgdrv.c | msgWindow_Add | small | 116 | yes | 100 | 2 | b064217 | local sp |
| 1442 | msgdrv.c | msgWindow_Delete | small | 68 | yes | 100 | 2 | 7912564 | return type void |
| 1443 | msgdrv.c | msgWindow_Repeat | small | 116 | yes | 100 | 1 | 558a459 | easy |
| 1444 | msgdrv.c | msg_compare | small | 72 | incomplete | 82.22 | 4 | wip/msg_compare 101c05d | sign return codegen |
| 1445 | msgdrv.c | msgDispKeyWait_render | small | 128 | yes | 100 | 2 | df4ca7b | header sig changed to s32 arg |
| 1446 | msgdrv.c | msgIconStr2ID | medium | 132 | yes | 100 | 4 | 8a67f90 | unsigned loop counter for cmplwi; extern table |
| 1447 | msgdrv.c | msgWindow_ForceCloseAll | medium | 136 | yes | 100 | 1 | 37eec61 | straightforward |
| 1448 | msgdrv.c | msgWindow_Continue | medium | 144 | incomplete | 95.92 | 2 | wip/msgWindow_Continue f294912 | gave up at 2/6: assert args; only string pool/regs differ |
| 1449 | msgdrv.c | msgGetCommand | medium | 160 | functionally complete | 98.75 | 3 | wip/msgGetCommand e215247 | only register numbering differs (r7/r8 swap) |
| 1450 | msgdrv.c | msgWindow_ForceClose | medium | 176 | yes | 100 | 1 | 7d165bc | straight copy of ForceCloseAll with strcmp |
| 1451 | msgdrv.c | msgSearchNoFallback | medium | 204 | functionally complete | 98.92 | 6 | wip/msgSearchNoFallback c8e41d2 | volatile MsgFile ptr to force reloads; only r30/r31 swap left |
| 1452 | msgdrv.c | msgSearch | medium | 216 | incomplete | 97.13 | 5 | wip/msgSearch dcbc194 | gave up at 5/6: r30/r31 swap unresolved |
| 1453 | msgdrv.c | msgSetStayPose | medium | 272 | incomplete | 95.10 | 3 | wip/msgSetStayPose f4bcfe9 | gave up at 3/6: only string pool base/offset diffs (file-wide string pool, stubs elsewhere) |
| 1454 | msgdrv.c | msgSetTalkPose | medium | 272 | incomplete | 95.10 | 2 | wip/msgSetTalkPose c1af45b | gave up at 2/6: only string-pool offsets differ (other stubs) |
| 1455 | msgdrv.c | msgSpeakerInit | medium | 296 | yes | 100 | 2 | 262b1f9 | register order fixed by declaration order |
| 1456 | msgdrv.c | msgInit | medium | 376 | incomplete | 88.66 | 5 | wip/msgInit c843233 | gave up at 5/6: only static-name/string-pool symbol diffs; same line count |
| 1457 | msgdrv.c | msgdrvMain | medium | 488 | incomplete | 96.64 | 6 | wip/msgdrvMain 36532cb | register numbering of p/n/offset locals in parse loops; assert string pool |
| 1458 | msgdrv.c | msgDispKeyWait | medium | 540 | incomplete | 92.44 | 6 | wip/msgDispKeyWait 24f2294 | pool values guessed, color consts |
| 1459 | msgdrv.c | msgLoad | medium | 556 | incomplete | 97.19 | 6 | wip/msgLoad e923191 | register numbering p r30 vs r29, string pool; caps hit |
| 1460 | msgdrv.c | selectWindow_Disp | medium | 568 | incomplete | 56.26 | 6 | wip/selectWindow_Disp aa8e09c | stack slots of GXColor temps and sdata2 consts differ; 5th float arg of ItemBox unknown |
| 1461 | msgdrv.c | msgWindow_Clear_Main | large | 768 | incomplete | 97.49 | 7 | wip/msgWindow_Clear_Main eaca260 | gave up at 7/8: msgMain switch layout differs (binary-search pivot); header msgMain now returns s32 |
| 1462 | msgdrv.c | msgWindow_Entry | large | 768 | incomplete | 99.97 | 5 | wip/msgWindow_Entry 9cd4cd2 | gave up at 5/8: functionally complete: only labels/jumptable/pool differ; switch with shared default fallthrough |
| 1463 | msgdrv.c | selectWindow_Main | large | 996 | incomplete | 89.07 | 7 | wip/selectWindow_Main f7eb4f0 | gave up at 7/8: register pressure: ours uses r28-r31 vs orig r29-r31, addis CSE not reproduced |
| 1464 | msgdrv.c | msgMain | large | 1968 | incomplete | 93.86 | 6 | wip/msgMain ae39eb1 | gave up at 6/8: hist helper addressing and progress/target load order differ |
| 1465 | msgdrv.c | msgWindow_disp | large | 2024 | incomplete | 81.73 | 8 | wip/msgWindow_disp 569a0aa | register allocation (window r29 vs r30) and stack layout mismatched |
| 1466 | pausewin.c | pluswinStatsDisp | huge | 2460 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1467 | pausewin.c | pluswinKeyItemMain | huge | 2944 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1468 | pausewin.c | pluswinChapterWinOpen | huge | 2244 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1469 | pausewin.c | pluswinChapterCtrlMain | huge | 5856 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1470 | pausewin.c | pluswinCardBgMain | huge | 3140 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1471 | pausewin.c | pluswinCardBgDisp | huge | 2960 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1472 | pausewin.c | func_8018f200 | huge | 2176 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1473 | pausewin.c | func_80190444 | huge | 2676 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1474 | pausewin.c | func_80191d54 | huge | 3396 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1475 | pausewin.c | minuswinDisp | huge | 4192 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1476 | pausewin.c | evt_pluswin_select_return_pipe | tiny | 20 | yes | 100 | 3 | d18b2ee | header proto |
| 1477 | pausewin.c | func_8018efb0 | tiny | 4 | yes | 100 | 2 | 0294418 | trivial |
| 1478 | pausewin.c | func_80193860 | tiny | 20 | yes | 100 | 3 | 219952f | field index order |
| 1479 | pausewin.c | func_80193874 | tiny | 20 | yes | 100 | 1 | 63359ab | same as 60 |
| 1480 | pausewin.c | func_801950f8 | tiny | 12 | yes | 100 | 1 | dfa2297 | trivial |
| 1481 | pausewin.c | pausewinGetOpenButtonMask | tiny | 8 | yes | 100 | 1 | 8aebcf0 | trivial |
| 1482 | pausewin.c | pausewinGetTpl | tiny | 12 | yes | 100 | 1 | f85716b | trivial |
| 1483 | pausewin.c | pausewinMsgBoxDelete | tiny | 4 | yes | 100 | 1 | 3c0169c | trivial |
| 1484 | pausewin.c | pluswinChapterCtrlDisp | tiny | 4 | yes | 100 | 1 | 5c529d9 | trivial |
| 1485 | pausewin.c | pluswinStubButtonCheck | tiny | 8 | yes | 100 | 1 | 489f667 | trivial |
| 1486 | pausewin.c | pausewinCheckHaveCards | tiny | 44 | yes | 100 | 1 | 0e42236 | trivial |
| 1487 | pausewin.c | pausewinCheckHaveMaps | tiny | 44 | yes | 100 | 1 | 4683a99 | trivial |
| 1488 | pausewin.c | pausewinCheckMoveDown | tiny | 40 | yes | 100 | 1 | 9c0cc96 | mask 1 |
| 1489 | pausewin.c | pausewinCheckMoveLeft | tiny | 40 | yes | 100 | 1 | 9aab0ec | mask 8 |
| 1490 | pausewin.c | pausewinCheckMoveRight | tiny | 40 | yes | 100 | 1 | 03fd4bd | mask 4 |
| 1491 | pausewin.c | pausewinCheckMoveUp | tiny | 40 | yes | 100 | 1 | ba2cfa9 | mask 2 |
| 1492 | pausewin.c | pausewinCheckPressBack | tiny | 40 | yes | 100 | 1 | ff1c80b | mask 0x200 |
| 1493 | pausewin.c | pausewinCheckPressOk | tiny | 40 | yes | 100 | 1 | 9128a29 | mask 0x100 |
| 1494 | pausewin.c | pausewinGetEntry | tiny | 20 | yes | 100 | 1 | 078c172 | trivial |
| 1495 | pausewin.c | pausewinMsgBoxInit | tiny | 28 | yes | 100 | 3 | 300e72d | header caller passes no args; renamed hdr decl via define |
| 1496 | pausewin.c | func_8019345c | tiny | 60 | yes | 100 | 2 | 7b60af0 | reload global each use |
| 1497 | pausewin.c | pausewinAppear | tiny | 56 | yes | 100 | 2 | c2b0a4e | simple |
| 1498 | pausewin.c | pausewinCheckHavePixls | tiny | 44 | yes | 100 | 1 | ab0d085 | simple |
| 1499 | pausewin.c | pausewinCheckHaveRecipes | tiny | 44 | yes | 100 | 1 | c4940bd | simple |
| 1500 | pausewin.c | pausewinDisappear | tiny | 56 | yes | 100 | 1 | d747e75 | simple |
| 1501 | pausewin.c | pausewinHide | tiny | 60 | yes | 100 | 1 | 589ac37 | simple |
| 1502 | pausewin.c | pausewinGoNeutral | small | 72 | yes | 100 | 2 | 49236f4 | simple |
| 1503 | pausewin.c | pluswinIsChapter1Unlocked | small | 68 | yes | 100 | 1 | 1703ace | simple |
| 1504 | pausewin.c | pluswinIsChapter2Unlocked | small | 72 | yes | 100 | 1 | a3eb3ac | simple |
| 1505 | pausewin.c | pluswinIsChapter3Unlocked | small | 72 | yes | 100 | 1 | a55f0a9 | simple |
| 1506 | pausewin.c | pluswinIsChapter4Unlocked | small | 72 | yes | 100 | 1 | 22d7f38 | simple |
| 1507 | pausewin.c | func_8018d1ac | small | 76 | yes | 100 | 1 | 7e65238 | trivial |
| 1508 | pausewin.c | pluswinIsChapter5Unlocked | small | 72 | yes | 100 | 2 | fe0ab77 | trivial |
| 1509 | pausewin.c | pluswinIsChapter6Unlocked | small | 72 | yes | 100 | 1 | 9c11920 | trivial |
| 1510 | pausewin.c | pluswinIsChapter7Unlocked | small | 72 | yes | 100 | 1 | 42200f1 | trivial |
| 1511 | pausewin.c | pluswinIsChapter8Unlocked | small | 72 | yes | 100 | 1 | 6e0ea29 | trivial |
| 1512 | pausewin.c | pausewinCheckVisible | small | 84 | yes | 100 | 1 | 1f3d357 | straightforward |
| 1513 | pausewin.c | pausewinDelete | small | 84 | yes | 100 | 1 | 1dab28e | straightforward |
| 1514 | pausewin.c | pausewinMoveTo | small | 80 | yes | 100 | 2 | 63f8924 | straightforward |
| 1515 | pausewin.c | pausewinReInit | small | 116 | yes | 100 | 1 | 2a0a006 | straightforward |
| 1516 | pausewin.c | pluswinCursorDisp | small | 108 | yes | 100 | 3 | 0a991e9 | static const zero Vec3 copy, u16 cast |
| 1517 | pausewin.c | func_8018c7dc | small | 128 | incomplete | 86.25 | 4 | wip/func_8018c7dc f308d89 | register numbering only (param/counter regs swapped) |
| 1518 | pausewin.c | func_8018c85c | small | 128 | incomplete | 86.25 | 3 | wip/func_8018c85c a5fee44 | gave up at 3/4: register numbering only |
| 1519 | pausewin.c | func_8018c8dc | small | 128 | incomplete | 86.25 | 1 | wip/func_8018c8dc 53806b6 | gave up at 1/4: register numbering only |
| 1520 | pausewin.c | func_8018c95c | small | 128 | incomplete | 86.25 | 1 | wip/func_8018c95c 586daa7 | gave up at 1/4: register numbering only |
| 1521 | pausewin.c | func_8018e9cc | small | 128 | yes | 100 | 1 | 21c17ad | straightforward |
| 1522 | pausewin.c | pausewinMsgBoxMain | medium | 144 | functionally complete | 99.97 | 3 | wip/pausewinMsgBoxMain 2933d90 | only string pool offset differs |
| 1523 | pausewin.c | pausewinEntryDisp | medium | 148 | yes | 100 | 1 | 02fdaba | matched first try |
| 1524 | pausewin.c | pausewinUnpauseGame | medium | 172 | yes | 100 | 1 | 8499c67 | matched first try; local protos for arg-taking unknown funcs |
| 1525 | pausewin.c | pluswinChapterLevelPreviewDisp | medium | 184 | incomplete | 70.59 | 6 | wip/pluswinChapterLevelPreviewDisp 7942bc6 | gxsubDrawLine header takes Mtx34, cast to Vec3 args; register/order diffs remain |
| 1526 | pausewin.c | pluswinCloseFromSubmenu | medium | 196 | functionally complete | 99.98 | 4 | wip/pluswinCloseFromSubmenu 8216698 | only label/pool diffs; loop bound needed (u32)i<11 cast |
| 1527 | pausewin.c | pausewinInit | medium | 228 | yes | 100 | 2 | 3b150e4 | label-only diffs, matched first try |
| 1528 | pausewin.c | pausewinSetMessageCard | medium | 228 | yes | 100 | 6 | 4318583 | u16 tribe local via cast, store order; only bss/sdata2 symbol names differ |
| 1529 | pausewin.c | evt_pluswin_get_return_pipe_msg | medium | 252 | functionally complete | 99.90 | 3 | wip/evt_pluswin_get_return_pipe_msg 56fb121 | string pool only; GSWF(431) |
| 1530 | pausewin.c | pausewinSetMessage | medium | 288 | functionally complete | 99.99 | 3 | wip/pausewinSetMessage da8446d | two separate u16 width locals; only pool/label diffs |
| 1531 | pausewin.c | pluswinChapterLevelDisp | medium | 300 | incomplete | 99.72 | 6 | wip/pluswinChapterLevelDisp c2bab42 | fmadds operand order (f3,f4 vs f4,f3) never matched; guessed format string |
| 1532 | pausewin.c | minuswinOpen | medium | 304 | functionally complete | 98.55 | 3 | wip/minuswinOpen 878a383 | only register numbering/pool label diffs; reordered locals and init order |
| 1533 | pausewin.c | pausewinPauseGame | medium | 324 | yes | 100 | 2 | 3ada54d | only string pool label diffs; needed motionId + 0xffe1 for addis |
| 1534 | pausewin.c | _pausewinDelete | medium | 344 | yes | 100 | 1 | e108dff | matched first build |
| 1535 | pausewin.c | func_80193888 | medium | 380 | yes | 100 | 2 | 5dc3b30 | scissor; header signature needed |
| 1536 | pausewin.c | func_80191350 | medium | 384 | functionally complete | 99.47 | 3 | wip/func_80191350 079b057 | mtx stack order and fmadd operand order differ; header rename trick |
| 1537 | pausewin.c | pluswinClose | medium | 404 | functionally complete | 99.99 | 3 | wip/pluswinClose f5eecfa | only symbol names/string pool differ |
| 1538 | pausewin.c | func_801936b8 | medium | 424 | incomplete | 99.54 | 6 | wip/func_801936b8 f44358d | fmadds/fnmsubs operand order of 0.5f product not matched; buf[0x100], header decl removed |
| 1539 | pausewin.c | pausewinNumberToString | medium | 460 | functionally complete | 99.95 | 3 | wip/pausewinNumberToString 290cdf8 | only string pool/label differences |
| 1540 | pausewin.c | pluswinChapterButtonDisp | medium | 488 | incomplete | 77.26 | 6 | wip/pluswinChapterButtonDisp bf6d364 | colour const pool bytes and alpha store order differ |
| 1541 | pausewin.c | func_80193498 | medium | 544 | incomplete | 64.61 | 6 | wip/func_80193498 4d6f161 | color bytes const copy from sdata2 not matched; hard |
| 1542 | pausewin.c | func_80193a04 | medium | 544 | functionally complete | 99.51 | 3 | wip/func_80193a04 008bdd7 | register r0/r6 for mulli, string/pool offsets only |
| 1543 | pausewin.c | func_80191128 | medium | 552 | incomplete | - | 6 | wip/func_80191128 04f7a30 | cap reached; alpha u8 kept in saved reg, extra GPR saves, colour byte loads |
| 1544 | pausewin.c | pluswinCardCtrlDisp | medium | 588 | functionally complete | 99.71 | 3 | wip/pluswinCardCtrlDisp 0479419 | operand order of fmadd only; header signature changed |
| 1545 | pausewin.c | func_80190eb8 | medium | 624 | incomplete | 96.32 | 6 | wip/func_80190eb8 d63f18b | frame size/mtx slots, color pool differ |
| 1546 | pausewin.c | func_8018cf18 | large | 660 | functionally complete | 99.99 | 3 | wip/func_8018cf18 cc633dd | 99.99%, only string pool offset differs |
| 1547 | pausewin.c | func_801901b0 | large | 660 | functionally complete | 99.99 | 3 | wip/func_801901b0 cca54ad | only labels/string pool offset differ |
| 1548 | pausewin.c | func_80191ac0 | large | 660 | functionally complete | 99.99 | 3 | wip/func_80191ac0 0df1707 | unrolled loop with i!=7 skip; symbol/pool diffs only |
| 1549 | pausewin.c | pausewinMain | large | 660 | yes | 100 | 3 | 263d819 | switch needed case 0 for table from 0; decl order i before entry |
| 1550 | pausewin.c | pluswinCloseChapters | large | 660 | functionally complete | 99.99 | 5 | wip/pluswinCloseChapters 9e333b0 | float consts 22/24 guessed (pool only); buf 0x40 fixed frame; sprintf after cursor stores |
| 1551 | pausewin.c | pluswinBgDispSub | large | 676 | functionally complete | 98.88 | 3 | wip/pluswinBgDispSub 1f71a76 | register numbering only, 4.0 scale pool |
| 1552 | pausewin.c | pluswinChapterTitleDisp | large | 680 | incomplete | 77.11 | 8 | wip/pluswinChapterTitleDisp 10041bf | table base register sharing and color struct copy order not matched |
| 1553 | pausewin.c | pausewinMsgBoxDisp | large | 696 | incomplete | - | 8 | wip/pausewinMsgBoxDisp b9a1c81 | float compare operand order/regs vs orig; header protos added for GXGetScissor |
| 1554 | pausewin.c | func_80192a98 | large | 736 | incomplete | 88.98 | 8 | wip/func_80192a98 59b3766 | cap already reached by earlier stalled attempt; filed leftover edits as-is |
| 1555 | pausewin.c | minuswinMain | large | 836 | incomplete | 98.96 | 7 | wip/minuswinMain a70f39a | gave up at 7/8: large; 98.96, 2 extra instrs unresolved, header sig changed to s32(void) |
| 1556 | pausewin.c | pluswinKeyItemWinOpen | large | 856 | incomplete | 97.47 | 7 | wip/pluswinKeyItemWinOpen a3e8274 | gave up at 7/8: large; only register/float-pool order diffs left |
| 1557 | pausewin.c | pluswinKeyItemDisp | large | 1276 | incomplete | 95.92 | 8 | wip/pluswinKeyItemDisp 57b606f | register numbering of scissor temps (r21 vs r24), pool symbols; header protos fixed for GXGetScissor/pluswinKeyItemDisp |
| 1558 | pausewin.c | pluswinCardsWinOpen | large | 1340 | incomplete | 97.38 | 8 | wip/pluswinCardsWinOpen 0c38ba7 | sort loop reg numbering and 8 other lines unresolved; entry pointer locals fixed size |
| 1559 | pausewin.c | func_8018ea4c | large | 1380 | incomplete | 94.10 | 8 | wip/func_8018ea4c 4aefa5e | large GX render-to-texture fn; local layout fixed, remaining diffs pool labels, fmuls operand order, eye.z store order |
| 1560 | pausewin.c | pluswinBgDisp | large | 1488 | incomplete | 58.62 | 8 | wip/pluswinBgDisp 17c63dd | register allocation too many saved regs, constants/pool, ran out of builds |
| 1561 | pausewin.c | pluswinMapsWinOpen | large | 1520 | incomplete | 80.82 | 7 | wip/pluswinMapsWinOpen d4d1bcb | gave up at 7/8: fmadds operand order and extra lines unresolved |
| 1562 | pausewin.c | pluswinOpen | large | 1560 | incomplete | 93.21 | 8 | wip/pluswinOpen 32a39bc | table-driven button setup; bool cast of boxOnly adds neg/or, pluswinWp symbol naming |
| 1563 | pausewin.c | pausewinUpdate | large | 1684 | yes | 100 | 6 | 7199bf0 | casts for pouchGetCurPixl s32 return and pluswinOpen r3 passthrough; remaining diffs are wp symbol name and string base |
| 1564 | pausewin.c | pausewinDisp | large | 1744 | incomplete | 86.85 | 6 | wip/pausewinDisp c552766 | gave up at 6/8: large; compiles, stack layout fixed, ~115 differing lines left (fmadds operand order, colour copy scheduling, extra instrs) |
| 1565 | pausewin.c | func_80192d78 | large | 1764 | incomplete | 96.23 | 7 | wip/func_80192d78 22d50c8 | gave up at 7/8: scheduling of tex-width conversion and fog colour byte loads differ; rest matches |
| 1566 | pausewin.c | pluswinRecipesWinOpen | large | 1840 | incomplete | 95.30 | 7 | wip/pluswinRecipesWinOpen 58c6bd8 | gave up at 7/8: register numbering of bg/i and sort-loop regs differ; bool arg 3 needed fn-pointer cast |
| 1567 | pausewin.c | pluswinMain | large | 2016 | incomplete | 98.11 | 8 | wip/pluswinMain 02dc9f3 | large switch; matched structure via inlined pausewinCheck* helpers and ternary for close check; cap reached with symbol-name diffs only visible |
| 1568 | sptexture.c | sptextureInit | tiny | 64 | yes | 100 | 1 | 4070ad8 | trivial |
| 1569 | sptexture.c | sptextureIsLoaded | tiny | 12 | yes | 100 | 2 | 191a53e | bool field avoids neg/or/srwi |
| 1570 | sptexture.c | sptextureSetUnusedBool | tiny | 16 | yes | 100 | 1 | e8350a1 | trivial |
| 1571 | sptexture.c | sptextureGet | small | 72 | yes | 100 | 4 | 5681b05 | sbss 8-byte dummy needs pragma sdata_threshold 8 |
| 1572 | sptexture.c | sptextureMain | medium | 172 | yes | 100 | 2 | a557463 | tpl field as s32 so -1 compare uses cmpwi |
| 1573 | treasuremap.c | func_8019c33c | small | 116 | yes | 100 | 4 | f135eae | needed 0x30 struct stride |
| 1574 | treasuremap.c | func_8019c234 | medium | 264 | incomplete | 94.23 | 6 | wip/func_8019c234 ff44a0b | loop index/strength reduction and reg order not matched |
| 1575 | treasuremap.c | func_8019beb4 | medium | 360 | yes | 100 | 1 | 121ccd8 | matched first build; only string pool label differs |
| 1576 | treasuremap.c | func_8019c01c | medium | 536 | incomplete | 95.85 | 6 | wip/func_8019c01c c467864 | register numbering differs (entry r28 vs r27, word/bit); locals order did not help |
| 1577 | levelupwindow.c | func_80180cd0 | tiny | 32 | yes | 100 | 2 | affbe13 | needed prototype |
| 1578 | levelupwindow.c | func_801818e8 | tiny | 60 | yes | 100 | 1 | 7c7d31a | pool labels only |
| 1579 | levelupwindow.c | func_801817b8 | medium | 304 | incomplete | 97.37 | 6 | wip/func_801817b8 f2fd2e1 | only r3/r4 numbering of motionId differs |
| 1580 | levelupwindow.c | func_80180cf0 | medium | 316 | functionally complete | 99.87 | 3 | wip/func_80180cf0 a4ea65c | guessed struct/consts; only pool labels and fmadds operand order differ |
| 1581 | levelupwindow.c | func_80180e2c | medium | 320 | incomplete | 98.62 | 6 | wip/func_80180e2c 4984105 | only fmadds operand order differs |
| 1582 | levelupwindow.c | func_80180f6c | large | 732 | incomplete | 96.11 | 8 | wip/func_80180f6c 3f26488 | large; color struct stack order and loop register alloc unresolved |
| 1583 | levelupwindow.c | func_80181248 | large | 1392 | yes | 100 | 2 | 9dc233f | pool label only diffs; func_801528d4 takes no args |
| 1584 | charmwindow.c | func_80181924 | tiny | 16 | yes | 100 | 2 | 8e1c16f | symbol name only |
| 1585 | charmwindow.c | func_8018261c | tiny | 40 | incomplete | 97.00 | 3 | wip/func_8018261c e667872 | register numbering only |
| 1586 | charmwindow.c | func_80182ba0 | tiny | 60 | yes | 100 | 1 | cd44d57 | labels only; 60.0f guessed |
| 1587 | charmwindow.c | func_80182644 | medium | 192 | yes | 100 | 3 | 09b9cea | pool label only differs |
| 1588 | charmwindow.c | func_80181c00 | medium | 296 | functionally complete | 99.73 | 3 | wip/func_80181c00 b8f60b0 | only operand order of fmadds/fnmsubs and pool labels differ |
| 1589 | charmwindow.c | func_80182a74 | medium | 300 | yes | 100 | 2 | dd9a48f | addis form needed u32 local + (u16)(st+0xFFB9) |
| 1590 | charmwindow.c | func_80181934 | large | 716 | incomplete | 92.12 | 8 | wip/func_80181934 f37b522 | frame/stack layout and reg numbering off; color struct copies optimised away |
| 1591 | charmwindow.c | func_801822c8 | large | 852 | incomplete | 98.76 | 7 | wip/func_801822c8 8feb6c9 | gave up at 7/8: only lis/addi table pointer scheduling differs |
| 1592 | charmwindow.c | func_80182704 | large | 880 | yes | 100 | 3 | c450363 | only wp symbol name differs; wrote directly from asm |
| 1593 | charmwindow.c | func_80181d28 | large | 1440 | incomplete | 95.22 | 8 | wip/func_80181d28 f33fbd7 | loop reg alloc and color pool load differ |
| 1594 | nameent.c | func_80182cc8 | huge | 2964 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1595 | nameent.c | func_80182bdc | tiny | 12 | yes | 100 | 2 | 5eddfb8 | trivial |
| 1596 | nameent.c | func_80182cbc | tiny | 12 | yes | 100 | 1 | 5885a93 | static wp |
| 1597 | nameent.c | func_80182be8 | medium | 212 | yes | 100 | 3 | d3ac255 | first build matched apart from symbol names |
| 1598 | nameent.c | func_8018385c | large | 1876 | incomplete | 97.48 | 8 | wip/func_8018385c 4e69e33 | register allocation/IV differences in loops; (k+4)*14+10 helped |
| 1599 | evt_msg.c | evtMsgFmtStr | huge | 3920 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1600 | evt_msg.c | evtMsgFmtInt | huge | 2648 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1601 | evt_msg.c | evt_msg_close | tiny | 48 | yes | 100 | 2 | e4658b9 | needs (void)isFirstCall |
| 1602 | evt_msg.c | evt_msg_init | tiny | 4 | yes | 100 | 1 | dee6c71 | empty |
| 1603 | evt_msg.c | evt_msg_pri | tiny | 60 | yes | 100 | 1 | 3f80864 | simple |
| 1604 | evt_msg.c | evt_msg_continue | small | 84 | yes | 100 | 3 | 2022d25 | easy |
| 1605 | evt_msg.c | evt_msg_repeat | small | 84 | yes | 100 | 1 | d57b59b | easy |
| 1606 | evt_msg.c | evt_msg_toge | small | 128 | yes | 100 | 3 | c748ee6 | cast to u32 for mask |
| 1607 | evt_msg.c | func_800fdc6c | small | 84 | yes | 100 | 1 | 915ae00 | easy |
| 1608 | evt_msg.c | evt_msg_print | medium | 132 | yes | 100 | 2 | 7103de9 | easy, cast flags to u32 |
| 1609 | evt_msg.c | evt_msg_togelr | medium | 140 | yes | 100 | 2 | f27a873 | switch with separate oris cases; header decl fixed |
| 1610 | evt_msg.c | evt_msg_print_add | medium | 156 | yes | 100 | 2 | 4f5915a | dup Add call per branch; ternary return idiom |
| 1611 | evt_msg.c | evt_msg_fmt_int | medium | 168 | yes | 100 | 2 | e2bdcf2 | uninit src switch, buffer extern |
| 1612 | evt_msg.c | evt_msg_fmt_str | medium | 168 | yes | 100 | 1 | cf5e133 | copy of fmt_int pattern |
| 1613 | evt_msg.c | evt_msg_select | medium | 224 | yes | 100 | 4 | ea68449 | msg stored differs from msg passed to Entry (raw msg in lbl path) |
| 1614 | evt_msg.c | evt_msg_print_add_insert | medium | 372 | incomplete | 85.62 | 6 | wip/evt_msg_print_add_insert d9079ed | branch layout of flags test/switch differs |
| 1615 | evt_msg.c | evt_msg_print_insert | medium | 396 | incomplete | 95.68 | 6 | wip/evt_msg_print_insert 2fc869e | arg pointer/reg numbering and switch layout differ |
| 1616 | evt_msg.c | _evt_msg_print | large | 2004 | incomplete | 97.41 | 7 | wip/_evt_msg_print efbc0d9 | gave up at 7/8: large; frame/regs matched, residual fadds operand order and dead itemPos stores |
| 1617 | fontmgr.c | FontDrawMessage | huge | 2100 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1618 | fontmgr.c | FontDrawEdge | tiny | 12 | yes | 100 | 2 | 57c635b | static defs added |
| 1619 | fontmgr.c | FontDrawEdgeOff | tiny | 12 | yes | 100 | 1 | 6bc6d0b | simple |
| 1620 | fontmgr.c | FontDrawNoiseOff | tiny | 44 | yes | 100 | 1 | 84633c5 | simple |
| 1621 | fontmgr.c | FontDrawRainbowColorOff | tiny | 8 | yes | 100 | 1 | 8a2b306 | simple |
| 1622 | fontmgr.c | FontDrawScale | tiny | 24 | yes | 100 | 1 | 5f32c22 | simple |
| 1623 | fontmgr.c | FontGetDrawColor | tiny | 8 | yes | 100 | 1 | d39aca3 | simple |
| 1624 | fontmgr.c | FontGetMessageWidth | tiny | 8 | yes | 100 | 1 | 1f45cf6 | simple |
| 1625 | fontmgr.c | func_801a2ebc | tiny | 8 | yes | 100 | 1 | 7c24ab4 | simple |
| 1626 | fontmgr.c | hankakuSearch | tiny | 8 | yes | 100 | 1 | d679929 | simple |
| 1627 | fontmgr.c | kanjiSearch | tiny | 4 | yes | 100 | 1 | e4c3bcc | simple |
| 1628 | fontmgr.c | func_801a2ec4 | tiny | 48 | incomplete | - | 4 | wip/func_801a2ec4 ea58669 | compile errors (DVDEntry namespace, unused arg) ate the cap |
| 1629 | fontmgr.c | FontDrawString | small | 68 | yes | 100 | 4 | b4cee24 | Vec3 by value copy; header changed to Vec3 * |
| 1630 | fontmgr.c | kanjiGetWidth | small | 120 | incomplete | 75.83 | 4 | wip/kanjiGetWidth d2fb001 | magic const folded vs hoisted; unmatched |
| 1631 | fontmgr.c | FontDrawColor_ | medium | 136 | incomplete | 79.29 | 6 | wip/FontDrawColor_ a070ed6 | register allocation only differs |
| 1632 | fontmgr.c | FontDrawColorIDX | medium | 152 | functionally complete | 99.21 | 3 | wip/FontDrawColorIDX 67814b3 | register numbering only; table symbol extern |
| 1633 | fontmgr.c | FontDrawColor | medium | 156 | incomplete | 38.15 | 6 | wip/FontDrawColor e119d0f | needs extra saved reg r31; could not reproduce load order |
| 1634 | fontmgr.c | FontDrawRainbowColor | medium | 160 | yes | 100 | 1 | b6d29dd | raw int GX args matched first try |
| 1635 | fontmgr.c | fontmgrInit | medium | 184 | yes | 100 | 6 | 2497e7d | only label diffs; load lang before DVD root call |
| 1636 | fontmgr.c | FontDrawStart_alpha | medium | 216 | incomplete | 57.83 | 6 | wip/FontDrawStart_alpha 3008e64 | color/scale locals and register pressure never matched; orig keeps red in r31 |
| 1637 | fontmgr.c | FontDrawStart | medium | 224 | incomplete | 72.55 | 6 | wip/FontDrawStart 4c29cd1 | register/schedule diffs, stack frame 0x20 vs 0x30 |
| 1638 | fontmgr.c | FontDrawNoise | medium | 268 | yes | 100 | 1 | 15c12fb | matched first build; fixed GXSetTevKAlphaSel header signature |
| 1639 | fontmgr.c | JUTFont_CodeToGlyph | medium | 368 | incomplete | 96.01 | 6 | wip/JUTFont_CodeToGlyph 29f1d6b | register allocation of blk/glyph/hi never matched |
| 1640 | fontmgr.c | FontDrawCodeMtx | medium | 448 | incomplete | 79.55 | 6 | wip/FontDrawCodeMtx 72a1156 | GXColor copy scheduling/register numbering not matched |
| 1641 | fontmgr.c | HSV2RGB | medium | 496 | incomplete | 65.36 | 6 | wip/HSV2RGB 468ab99 | float reg numbering (f29/f31 swap) and load order unresolved |
| 1642 | fontmgr.c | FontDrawCode | medium | 536 | incomplete | 84.70 | 6 | wip/FontDrawCode c37fee6 | register pressure: 5 saved regs vs 4, edge color/fontColor copy order |
| 1643 | fontmgr.c | JUTFont_DrawStart | large | 680 | yes | 100 | 5 | ceaa233 | GXColor by value param (passed by address); only pool labels differ |
| 1644 | fontmgr.c | FontDrawStringCenterMtx | large | 828 | incomplete | 81.91 | 8 | wip/FontDrawStringCenterMtx 2aaa708 | register pressure: 12 saved regs vs 9, edge color copy and width walk |
| 1645 | fontmgr.c | FontGetMessageWidthLine | large | 848 | incomplete | 93.29 | 8 | wip/FontGetMessageWidthLine 1adebeb | needed inline glyph-width helper with switch (hoists magic), decl order for regs; clrlwi compare differences remain |
| 1646 | fontmgr.c | FontDrawStringVecPitch | large | 968 | incomplete | 84.12 | 8 | wip/FontDrawStringVecPitch d6fd154 | large; register allocation (saved regs start r16 vs r18) and color copies differ |
| 1647 | fontmgr.c | FontDrawStringMtx | large | 1024 | incomplete | 92.30 | 8 | wip/FontDrawStringMtx 9caa5c0 | inline setColor/glyphWidth helpers; register hoisting not matched |
| 1648 | fontmgr.c | JUTFontSetup | large | 1048 | yes | 100 | 3 | e7a0648 | inline width lookup via static inline with single-case switch; u32 language cast |
| 1649 | fontmgr.c | _JUTFont_DrawPos | large | 1192 | incomplete | 51.50 | 6 | wip/_JUTFont_DrawPos 86501a7 | gave up at 6/8: reg alloc differs (16 vs 17 saved GPRs), logic reconstructed |
| 1650 | fontmgr.c | FontDrawMessageMtx | large | 1928 | incomplete | 79.92 | 7 | wip/FontDrawMessageMtx c2523bc | gave up at 7/8: large; structure and frame match, register allocation differs (inlined color/start helpers, hoisted consts) |
| 1651 | casedrv.c | caseMain | huge | 5640 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1652 | casedrv.c | caseIdToPtr | tiny | 32 | yes | 100 | 1 | 08490b6 | simple |
| 1653 | casedrv.c | func_8005adec | tiny | 28 | yes | 100 | 1 | a80760a | simple |
| 1654 | casedrv.c | func_8005ae08 | tiny | 28 | yes | 100 | 1 | b43bc4c | simple |
| 1655 | casedrv.c | func_8005ae24 | tiny | 64 | yes | 100 | 1 | 5b6fe9e | simple |
| 1656 | casedrv.c | func_8005ae64 | tiny | 64 | yes | 100 | 1 | 7cb9962 | simple |
| 1657 | casedrv.c | caseInit | small | 80 | yes | 100 | 2 | 6b03bc7 | label-only diffs (wp symbol name) |
| 1658 | casedrv.c | caseCheckHitObj2 | medium | 212 | yes | 100 | 1 | d89b2e0 | straightforward |
| 1659 | casedrv.c | caseCheckHitObj | medium | 276 | yes | 100 | 1 | 7727281 | switch on marioGetGravity flag masks; matched first build |
| 1660 | casedrv.c | caseDelete | medium | 352 | functionally complete | 98.92 | 3 | wip/caseDelete e098b78 | register numbering only; inlined loops |
| 1661 | casedrv.c | caseEntry | large | 800 | yes | 100 | 4 | da775ca | only symbol-name differences; mask needed signed constant -0xC701 |
| 1662 | casedrv.c | func_80059268 | large | 884 | yes | 100 | 2 | b31e826 | recursive, direct field refs instead of local |
| 1663 | mobjdrv.c | mobjHitEntry | huge | 3800 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1664 | mobjdrv.c | mobjMain | huge | 4104 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1665 | mobjdrv.c | func_8002d890 | tiny | 12 | yes | 100 | 1 | 818a184 | trivial |
| 1666 | mobjdrv.c | func_8002d89c | tiny | 12 | yes | 100 | 1 | 906d6cf | trivial |
| 1667 | mobjdrv.c | func_8002e940 | tiny | 20 | yes | 100 | 1 | fa1d5d9 | trivial |
| 1668 | mobjdrv.c | func_8002e968 | tiny | 24 | yes | 100 | 1 | 15adbb4 | trivial |
| 1669 | mobjdrv.c | func_8002e980 | tiny | 60 | yes | 100 | 1 | 0fada9b | trivial |
| 1670 | mobjdrv.c | func_8002eb0c | tiny | 44 | yes | 100 | 1 | da061bc | trivial |
| 1671 | mobjdrv.c | func_8002ed80 | tiny | 16 | yes | 100 | 1 | bcd0611 | trivial |
| 1672 | mobjdrv.c | func_8002ed90 | tiny | 16 | yes | 100 | 1 | a4801ae | trivial |
| 1673 | mobjdrv.c | mobjDropFromCatch | tiny | 20 | yes | 100 | 1 | 2217a29 | trivial |
| 1674 | mobjdrv.c | mobjGetModelName | tiny | 40 | yes | 100 | 1 | bbaedfb | trivial |
| 1675 | mobjdrv.c | func_8002a03c | small | 128 | incomplete | 63.28 | 4 | wip/func_8002a03c 93344c2 | struct copy via stack not reproduced |
| 1676 | mobjdrv.c | func_8002d8a8 | small | 108 | yes | 100 | 1 | f933bb2 | easy |
| 1677 | mobjdrv.c | func_8002e9bc | small | 80 | yes | 100 | 1 | 0a5224e | easy |
| 1678 | mobjdrv.c | func_8002ea0c | small | 72 | yes | 100 | 3 | ab0de23 | fabsf |
| 1679 | mobjdrv.c | mobjInit | small | 120 | yes | 100 | 1 | fc35c23 | easy |
| 1680 | mobjdrv.c | func_8002a150 | medium | 132 | yes | 100 | 2 | 779bdf3 | stack u16 order matched first try; header cast for 0x20c |
| 1681 | mobjdrv.c | func_8002a1d4 | medium | 132 | yes | 100 | 2 | a509d00 | same as func_8002a150; header signature fixed |
| 1682 | mobjdrv.c | mobjRunEvent | medium | 132 | yes | 100 | 1 | 8d518f3 | simple |
| 1683 | mobjdrv.c | func_8002a0bc | medium | 148 | incomplete | 95.54 | 6 | wip/func_8002a0bc 7d8cc46 | register numbering and branch shape only |
| 1684 | mobjdrv.c | mobjNameToPtrNoAssert | medium | 152 | yes | 100 | 1 | 69ec2c1 | matched first build |
| 1685 | mobjdrv.c | func_8002d914 | medium | 168 | incomplete | 84.98 | 3 | wip/func_8002d914 0b6edd7 | gave up at 3/6: code matches; only string pool base/offsets differ (other functions' strings missing) |
| 1686 | mobjdrv.c | mobjNameToPtr | medium | 180 | incomplete | 96.96 | 4 | wip/mobjNameToPtr c766d11 | gave up at 4/6: only string pool base reg differs |
| 1687 | mobjdrv.c | func_8002d720 | medium | 184 | functionally complete | 99.57 | 3 | wip/func_8002d720 e583955 | inner loop counter r31 vs r30; entry cast by 0x88 |
| 1688 | mobjdrv.c | func_8002d7d8 | medium | 184 | functionally complete | 99.57 | 4 | wip/func_8002d7d8 f290d6c | second loop counter lands in r31 instead of r30; only numbering differs |
| 1689 | mobjdrv.c | func_8002ea54 | medium | 184 | incomplete | 93.04 | 4 | wip/func_8002ea54 d25654e | gave up at 4/6: register numbering differs due to string pool bases |
| 1690 | mobjdrv.c | func_8002cf0c | medium | 192 | yes | 100 | 3 | 51846e1 | fabsf, flag 0x80000000, include camdrv.h |
| 1691 | mobjdrv.c | func_8002a258 | medium | 196 | incomplete | 76.06 | 6 | wip/func_8002a258 45696a5 | GXColor struct copy codegen differs (bytewise vs word copy) |
| 1692 | mobjdrv.c | mobjDelete | medium | 200 | functionally complete | 99.60 | 6 | wip/mobjDelete bae1896 | reuse of entry pointer as joint stride pointer; only instruction order differs |
| 1693 | mobjdrv.c | func_8002a31c | medium | 216 | incomplete | 84.83 | 6 | wip/func_8002a31c 8ef6db6 | color copy via word load not reproduced; unions/u32 casts tried |
| 1694 | mobjdrv.c | mobjHitOff | medium | 224 | yes | 100 | 3 | 4ff01f5 | inlined name lookup; decl order entry,count,i; count loaded before entries |
| 1695 | mobjdrv.c | mobjHitOn | medium | 224 | yes | 100 | 2 | 8f24dd7 | mirror of mobjHitOff, &= ~1 |
| 1696 | mobjdrv.c | mobjSetPosition | medium | 256 | incomplete | 97.86 | 3 | wip/mobjSetPosition b115921 | gave up at 3/6: only string/float pool symbol diffs remain |
| 1697 | mobjdrv.c | mobjCalcMtx2 | medium | 280 | yes | 100 | 2 | 29b9bc1 | stack order: declare Mtx locals in reverse |
| 1698 | mobjdrv.c | func_8002de94 | medium | 304 | yes | 100 | 1 | 2f9b3a4 | matched first build; raw offset casts |
| 1699 | mobjdrv.c | func_80029e50 | medium | 492 | incomplete | 90.15 | 6 | wip/func_80029e50 de523d7 | color init copied via temp (lwz/stw) instead of bytewise from pool; otherwise matched |
| 1700 | mobjdrv.c | func_80029c34 | medium | 540 | yes | 100 | 4 | d2b1036 | color init directly from getter; z/x locals for fcmp; mtx declared first |
| 1701 | mobjdrv.c | func_8002eb60 | medium | 544 | incomplete | 98.59 | 6 | wip/func_8002eb60 ffe6c52 | register numbering in sort loop, string pool |
| 1702 | mobjdrv.c | func_8002e278 | medium | 592 | incomplete | 80.94 | 6 | wip/func_8002e278 8af3eb2 | Vec3 temps/saved regs and loop counters not matched |
| 1703 | mobjdrv.c | func_8002d2c0 | large | 672 | incomplete | 96.85 | 8 | wip/func_8002d2c0 889f1a6 | gave up at 8/8: scheduling/fp reg numbering off |
| 1704 | mobjdrv.c | func_8002dfc4 | large | 692 | incomplete | 94.90 | 8 | wip/func_8002dfc4 b02af28 | structure matches, saved reg count 11 vs 9 (frame 0x40 vs 0x30) |
| 1705 | mobjdrv.c | mobjEntry | large | 724 | incomplete | 84.39 | 8 | wip/mobjEntry 835135e | only Vec3 init scheduling and pool offsets differ; static const scale vec, split loop vars |
| 1706 | mobjdrv.c | func_8002cfcc | large | 756 | incomplete | 84.14 | 8 | wip/func_8002cfcc 0b75e04 | local order, per-branch hit locals, dt reuse |
| 1707 | mobjdrv.c | mobjCalcMtx | large | 1008 | incomplete | 99.97 | 5 | wip/mobjCalcMtx 27f5d3e | gave up at 5/8: 99.97%, only pool/reloc diffs visible; fabsf(max.y) without min.y was key |
| 1708 | mobjdrv.c | func_800297c0 | large | 1140 | functionally complete | 98.70 | 4 | wip/func_800297c0 8f42eb8 | bbox box draw; only fp register/scheduling diffs in vertex stores |
| 1709 | mobjdrv.c | func_8002e4c8 | large | 1144 | functionally complete | 99.90 | 4 | wip/func_8002e4c8 9d0a78c | bbox line-box draw like mapdrv; only reg numbering differs |
| 1710 | mobjdrv.c | func_8002d9bc | large | 1240 | incomplete | 92.97 | 8 | wip/func_8002d9bc bec709d | TEV setup; stack layout of GXColor temps, savegpr count, cmplw order unresolved |
| 1711 | setup_data.c | setupReadItemInfo | medium | 144 | yes | 100 | 4 | 1aa3f5c | switch breaks for 0-4, __assert2 with SJIS message |
| 1712 | setup_data.c | setupSpawnItems | medium | 176 | functionally complete | 99.55 | 6 | wip/setupSpawnItems f7413a6 | inline template lookup; only li order of two template regs differs |
| 1713 | map_data.c | mapDataPtr | medium | 200 | functionally complete | 99.00 | 3 | wip/mapDataPtr 2b57a5e | assert2 SJIS msg; ptr/counter register swap only |
| 1714 | map_data.c | mapDataEvtPtr | medium | 216 | functionally complete | 99.17 | 4 | wip/mapDataEvtPtr 78d3cb8 | inlined mapDataPtr helper; only r30/r31 swap |
| 1715 | parse.c | parseInit | tiny | 32 | yes | 100 | 2 | 76e1e41 | tiny, only static symbol name differs |
| 1716 | parse.c | parsePop | tiny | 24 | yes | 100 | 1 | cc2c159 | tiny |
| 1717 | parse.c | parsePopNext | tiny | 52 | yes | 100 | 2 | e9585f1 | needed separate d and d+1 locals |
| 1718 | parse.c | parseTagGet1 | small | 104 | yes | 100 | 1 | 80ea3f9 | simple; only work symbol name differs |
| 1719 | parse.c | getTag | medium | 132 | functionally complete | 99.55 | 5 | wip/getTag de92a81 | only c in r4 vs r0 differs |
| 1720 | parse.c | parsePush | medium | 436 | functionally complete | 99.68 | 4 | wip/parsePush 17ad4f3 | register numbering only at end; decl order i,n,text,state,start,level |
| 1721 | parse.c | parseGet1Next | large | 840 | functionally complete | 99.71 | 3 | wip/parseGet1Next-2 4b5e5d1 | restored from wip; header returns s32; only out/j register swap in string loops |
| 1722 | cam_shift.c | func_80054784 | tiny | 28 | incomplete | 92.86 | 3 | wip/func_80054784 f108925 | register numbering only |
| 1723 | cam_shift.c | func_8005401c | small | 100 | yes | 100 | 2 | a25086f | simple struct stores |
| 1724 | cam_shift.c | func_800547a0 | small | 100 | yes | 100 | 1 | 9b2b206 | same as first |
| 1725 | cam_shift.c | func_80054080 | large | 1796 | incomplete | 84.23 | 6 | wip/func_80054080 c4d0217 | gave up at 6/8: u64 time diff idiom (compare + a-b-1 branch before __cvt_ull_flt) not reproduced |
| 1726 | himo.c | func_801a5418 | large | 1052 | incomplete | 85.49 | 7 | wip/func_801a5418 a6c8c54 | gave up at 7/8: frame size/unused stack locals and reg order unresolved; spline table sizes guessed |
| 1727 | himo.c | func_801a5834 | large | 1432 | incomplete | 94.06 | 8 | wip/func_801a5834 8eb4ff1 | register allocation near; n/i regs and mtx pointer hoist; 157 differing lines at last build |
| 1728 | evt_cam.c | func_800e08f8 | tiny | 52 | yes | 100 | 1 | 925c5b8 | trivial |
| 1729 | evt_cam.c | func_800e0b58 | tiny | 52 | yes | 100 | 1 | b15a259 | trivial |
| 1730 | evt_cam.c | func_800e0b8c | tiny | 48 | yes | 100 | 1 | ce85340 | trivial |
| 1731 | evt_cam.c | evt_cam_check_dimension | small | 128 | yes | 100 | 1 | 47dd479 | easy |
| 1732 | evt_cam.c | func_800e0890 | small | 104 | yes | 100 | 1 | e1082bf | easy |
| 1733 | evt_cam.c | func_800e092c | small | 104 | yes | 100 | 2 | e096d7c | local for y |
| 1734 | evt_cam.c | func_800e0a14 | small | 112 | yes | 100 | 1 | e360218 | easy |
| 1735 | evt_cam.c | func_800e0c40 | small | 100 | yes | 100 | 1 | d02747f | easy |
| 1736 | evt_cam.c | evt_cam_get_at | small | 128 | yes | 100 | 1 | 7c63bde | simple |
| 1737 | evt_cam.c | evt_cam_get_pos | small | 128 | yes | 100 | 1 | ebecb86 | simple |
| 1738 | evt_cam.c | func_800e0bbc | medium | 132 | yes | 100 | 1 | 2d77233 | matched first build |
| 1739 | evt_cam.c | evt_cam_flag_onoff | medium | 136 | yes | 100 | 2 | f004773 | args[2] raw flag, cast u32 |
| 1740 | evt_cam.c | func_800e0720 | medium | 156 | yes | 100 | 1 | 0731171 | matched first try |
| 1741 | evt_cam.c | func_800e01f8 | medium | 196 | yes | 100 | 1 | 23bd6a1 | straight struct copies, matched first build |
| 1742 | evt_cam.c | evt_cam_zoom_to_coords | medium | 204 | yes | 100 | 1 | d4b339c | straightforward |
| 1743 | evt_cam.c | func_800e07bc | medium | 212 | incomplete | 82.55 | 6 | wip/func_800e07bc 0518e3d | dead Vec3 local stores and frsp placement not matched; frame too large |
| 1744 | evt_cam.c | func_800e0a84 | medium | 212 | incomplete | 97.42 | 3 | wip/func_800e0a84 61bc79d | gave up at 3/6: only string pool base differs (other stubs share pool) |
| 1745 | evt_cam.c | evt_cam_shake | medium | 280 | yes | 100 | 1 | b191034 | matched first try |
| 1746 | evt_cam.c | func_800e02bc | medium | 372 | yes | 100 | 1 | f198c67 | matched first build; Vec3 locals b,a,in |
| 1747 | evt_cam.c | evt_cam_look_at_door | medium | 548 | yes | 100 | 6 | 8ca9ccb | frsp needed (f32)(f64) cast; branch order via if/else returns |
| 1748 | evt_cam.c | evt_cam3d_evt_zoom_in | large | 728 | functionally complete | 99.84 | 3 | wip/evt_cam3d_evt_zoom_in 732ee39 | register numbering a5/a6 swap only |
| 1749 | evt_hit.c | evt_hit_bind_update | small | 100 | yes | 100 | 2 | 39dd1f5 | assert string |
| 1750 | evt_hit.c | func_800eb564 | small | 120 | yes | 100 | 1 | 9805928 | straightforward |
| 1751 | evt_hit.c | func_800eb5dc | small | 120 | yes | 100 | 1 | cccd7ab | straightforward |
| 1752 | evt_hit.c | func_800eab1c | medium | 156 | yes | 100 | 2 | 82ffda0 | needed EVT_DECLARE_USER_FUNC in header |
| 1753 | evt_hit.c | func_800eabb8 | medium | 156 | yes | 100 | 2 | 43dec71 | twin of func_800eab1c, calls func_8006f884; header decl changed to EVT_DECLARE_USER_FUNC |
| 1754 | evt_hit.c | evt_hit_bind_mapobj | medium | 168 | yes | 100 | 2 | 26445f1 | string typo in assert message fixed pool offset |
| 1755 | evt_hit.c | evt_hitobj_attr_onoff | medium | 200 | yes | 100 | 2 | edf1ebc | needed u32 cast of args[3] |
| 1756 | evt_hit.c | func_800eb7f4 | medium | 200 | yes | 100 | 2 | 63f5a2c | copy of attr_onoff with allowSubName true; header needed EVT_DECLARE_USER_FUNC |
| 1757 | evt_hit.c | evt_hitobj_onoff | medium | 204 | yes | 100 | 2 | 4bf2a88 | flipped if order (off != 0 first) |
| 1758 | evt_hit.c | func_800ead20 | medium | 204 | yes | 100 | 2 | aefa4fe | like evt_hitobj_onoff with true flag arg |
| 1759 | evt_hit.c | func_800eb654 | medium | 216 | yes | 100 | 3 | 636e9ae | mask u32 with u16 cast at call |
| 1760 | evt_hit.c | func_800eadec | medium | 228 | functionally complete | 98.74 | 4 | wip/func_800eadec 1845704 | register numbering only; header sig fixed to EVT_DECLARE_USER_FUNC |
| 1761 | evt_hit.c | func_800eaed0 | large | 652 | yes | 100 | 2 | 7ea416b | recursive tree walk, auto-inlined; HitObj 0xe2 field |
| 1762 | evt_hit.c | func_800eb15c | large | 764 | incomplete | 91.75 | 8 | wip/func_800eb15c f51729a | inlined func_800eaed0 chain; register numbering of val/name differs |
| 1763 | evt_hit.c | func_800eb8bc | large | 1208 | yes | 100 | 2 | d28a003 | recursive hit tree search, self-inlined by MWCC |
| 1764 | evt_hit.c | func_800ebd74 | large | 1364 | yes | 100 | 3 | a0296dc | recursive func_800eb8bc inlined; only r27/r28 numbering differs |
| 1765 | evt_door.c | func_800e47a8 | huge | 3852 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1766 | evt_door.c | evtDoorInit | tiny | 16 | yes | 100 | 2 | 480273a | static wp |
| 1767 | evt_door.c | evt_door_get_dokan_desc_num | tiny | 12 | yes | 100 | 1 | e42bf24 | getter |
| 1768 | evt_door.c | evt_door_get_dokan_descs | tiny | 12 | yes | 100 | 1 | de94640 | getter |
| 1769 | evt_door.c | evt_door_get_map_door_desc_num | tiny | 12 | yes | 100 | 1 | 02ebdfe | getter |
| 1770 | evt_door.c | evt_door_get_map_door_descs | tiny | 12 | yes | 100 | 1 | 8c7e867 | getter |
| 1771 | evt_door.c | func_800e1070 | tiny | 16 | yes | 100 | 2 | a9cad27 | u32 cast |
| 1772 | evt_door.c | func_800e11d0 | tiny | 16 | yes | 100 | 1 | f3a07e9 | same |
| 1773 | evt_door.c | func_800e21d0 | tiny | 8 | yes | 100 | 1 | d65c788 | trivial |
| 1774 | evt_door.c | func_800e21d8 | tiny | 8 | yes | 100 | 1 | b98ecbb | trivial |
| 1775 | evt_door.c | roomBottomlesssCb | tiny | 4 | yes | 100 | 1 | cfeb370 | trivial |
| 1776 | evt_door.c | evtDoorGetActiveDoorDesc | tiny | 32 | yes | 100 | 1 | 7f741c5 | trivial |
| 1777 | evt_door.c | evt_door_set_active_door_desc | tiny | 52 | yes | 100 | 1 | fe52801 | trivial |
| 1778 | evt_door.c | evt_door_wait_flag | tiny | 44 | yes | 100 | 1 | 5eb2fb9 | trivial |
| 1779 | evt_door.c | func_800e1040 | tiny | 24 | yes | 100 | 1 | 6bb4d00 | trivial |
| 1780 | evt_door.c | func_800e1058 | tiny | 24 | yes | 100 | 1 | 74668e3 | trivial |
| 1781 | evt_door.c | func_800e3ad4 | tiny | 52 | yes | 100 | 1 | 3b80642 | trivial |
| 1782 | evt_door.c | func_800e40e0 | tiny | 56 | yes | 100 | 1 | 61291d1 | trivial |
| 1783 | evt_door.c | evt_door_flag_onoff | small | 128 | incomplete | 97.03 | 3 | wip/evt_door_flag_onoff 646fb8e | register numbering only |
| 1784 | evt_door.c | func_800e186c | small | 100 | yes | 100 | 1 | 42fe3fc | label only |
| 1785 | evt_door.c | func_800e18d0 | small | 100 | yes | 100 | 1 | ba37b80 | label only |
| 1786 | evt_door.c | func_800e3b08 | small | 88 | yes | 100 | 1 | be6757d | label only |
| 1787 | evt_door.c | func_800e468c | small | 88 | yes | 100 | 1 | 1457b5b | label only |
| 1788 | evt_door.c | func_800e3ef4 | small | 128 | yes | 100 | 3 | 3af0c46 | needed header decl fix; color const label only diff |
| 1789 | evt_door.c | evtDoorCheckMapDoorDescExists | medium | 152 | functionally complete | 99.08 | 3 | wip/evtDoorCheckMapDoorDescExists f53d9f3 | register numbering wp/n swapped only |
| 1790 | evt_door.c | evtDoorCheckMapDoorDescInUnkMask | medium | 152 | functionally complete | 99.08 | 3 | wip/evtDoorCheckMapDoorDescInUnkMask 251f9b6 | sibling of DescExists; only wp/n register swap remains |
| 1791 | evt_door.c | func_800e34f0 | medium | 152 | yes | 100 | 2 | f29b0f7 | user func w/ header decl fix |
| 1792 | evt_door.c | func_800e32a0 | medium | 156 | incomplete | 97.18 | 6 | wip/func_800e32a0 43b6118 | branch layout of early return not matched |
| 1793 | evt_door.c | func_800e3f74 | medium | 160 | incomplete | 79.75 | 6 | wip/func_800e3f74 5dffc1a | table as s32 array; register allocation differs, original keeps table base+byte offset regs |
| 1794 | evt_door.c | evt_door_get_desc | medium | 176 | functionally complete | 99.32 | 3 | wip/evt_door_get_desc 5ec40a4 | only wp/num register swap remains |
| 1795 | evt_door.c | evt_door_get_map_door_desc | medium | 196 | functionally complete | 99.96 | 4 | wip/evt_door_get_map_door_desc d117ac2 | loop bound must be re-read from wp in for header so assert reloads |
| 1796 | evt_door.c | func_800e45c8 | medium | 196 | incomplete | 93.73 | 6 | wip/func_800e45c8 84524c3 | register numbering only (wp/n/off regs) |
| 1797 | evt_door.c | func_800e1c6c | medium | 200 | yes | 100 | 3 | 2e47867 | hoist 0x44 load before branch |
| 1798 | evt_door.c | func_800e4014 | medium | 204 | incomplete | 34.67 | 6 | wip/func_800e4014 4767534 | loop strength reduction differs, not matched |
| 1799 | evt_door.c | evt_door_add_map_door_desc_to_unk_mask | medium | 212 | incomplete | 97.92 | 3 | wip/evt_door_add_map_door_desc_to_unk_mask d507c0b | register numbering only |
| 1800 | evt_door.c | func_800e1f34 | medium | 216 | yes | 100 | 2 | e864f36 | mirror of func_800e1c6c; needed header decl |
| 1801 | evt_door.c | func_800e56b4 | medium | 216 | yes | 100 | 2 | 00178f9 | straightforward; needed header decl change |
| 1802 | evt_door.c | func_800e1e38 | medium | 252 | incomplete | 82.52 | 6 | wip/func_800e1e38 23ffbe7 | gave up at 6/6: unroll tail differs (ours rem loop), not solved |
| 1803 | evt_door.c | func_800e1d34 | medium | 260 | functionally complete | 99.54 | 3 | wip/func_800e1d34 801a83e | wp/count regs swapped only |
| 1804 | evt_door.c | func_800e2500 | medium | 268 | incomplete | 93.54 | 4 | wip/func_800e2500 ea865f5 | gave up at 4/6: only string-pool offset differences (earlier stub strings missing) |
| 1805 | evt_door.c | func_800e200c | medium | 400 | yes | 100 | 3 | 0f27494 | register order fixed with separate inner names var |
| 1806 | evt_door.c | func_800e333c | medium | 436 | yes | 100 | 4 | af7728c | case order, header proto, cmp via !(<) |
| 1807 | evt_door.c | evt_door_enable_disable_map_door_desc | medium | 492 | incomplete | 94.42 | 6 | wip/evt_door_enable_disable_map_door_desc eb1bd80 | register numbering only; frame via padded struct local |
| 1808 | evt_door.c | evt_door_set_map_door_descs | medium | 496 | incomplete | 96.77 | 5 | wip/evt_door_set_map_door_descs 347743d | gave up at 5/6: reg alloc and frame size not matched |
| 1809 | evt_door.c | func_800e3050 | medium | 592 | yes | 100 | 3 | ac16f64 | Vec3 decl order; header sig |
| 1810 | evt_door.c | evt_door_enable_disable_door_desc | medium | 624 | incomplete | 97.85 | 3 | wip/evt_door_enable_disable_door_desc 70fe94e | register numbering only; sibling-style raw offsets |
| 1811 | evt_door.c | func_800e21e0 | medium | 624 | yes | 100 | 3 | 5e8765c | matrix decl order reversed; only pool labels differ |
| 1812 | evt_door.c | evt_door_set_dokan_descs | medium | 636 | incomplete | 99.96 | 6 | wip/evt_door_set_dokan_descs 8c43b5b | gave up at 6/6: only frame size 0x70 vs 0x40 differs |
| 1813 | evt_door.c | evt_door_enable_disable_dokan_desc | large | 720 | incomplete | 96.67 | 7 | wip/evt_door_enable_disable_dokan_desc c01adfb | gave up at 7/8: register numbering of wp/i/off/jt differs; frame matched with 0x40 struct |
| 1814 | evt_door.c | evt_door_cmd | large | 748 | yes | 100 | 5 | 280540b | jump table switch; diffs are labels only; header signatures for evt_door_cmd and func_800e120c |
| 1815 | evt_door.c | evt_door_set_door_descs | large | 760 | yes | 100 | 2 | 686faba | func_800e0d78 takes a 16-word args array; declaring n before caseFlags fixed r24/r25 |
| 1816 | evt_door.c | func_800e1934 | large | 824 | yes | 100 | 8 | 33125a6 | block-scoped locals per loop; separate function-level counter for off-branch mario loop; header decl changed to EVT_DECLARE_USER_FUNC |
| 1817 | evt_door.c | func_800e120c | large | 884 | yes | 100 | 1 | 7287df0 | switch cases 0/1, 2, 3 from m2c draft; matched on first build |
| 1818 | evt_door.c | func_800e3b60 | large | 916 | incomplete | 96.72 | 8 | wip/func_800e3b60 1ef4f07 | switch matches; wp/i/num register order and final table index differ; last edit (no wp local) unverified by diff |
| 1819 | evt_door.c | func_800e2b78 | large | 1240 | yes | 100 | 8 | 3582d64 | if-chain on dokan type; local order hit,i,wp; volatile reload of dokanDescNum after search loop |
| 1820 | cam_road.c | func_8004fa9c | huge | 3048 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1821 | cam_road.c | func_80050684 | huge | 3172 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1822 | cam_road.c | func_800513d0 | huge | 3464 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1823 | cam_road.c | func_80052734 | huge | 2660 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1824 | cam_road.c | func_800533cc | huge | 2300 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1825 | cam_road.c | func_80053198 | tiny | 8 | yes | 100 | 2 | 23af2d7 | simple global getter; needed a prototype |
| 1826 | cam_road.c | func_800531a0 | small | 116 | yes | 100 | 1 | 30b0263 | save/restore four fields around call |
| 1827 | cam_road.c | func_8005333c | small | 72 | yes | 100 | 1 | c824bbd | plain for loop reloading global |
| 1828 | cam_road.c | func_80053384 | small | 72 | yes | 100 | 1 | 8a9c6cf | same shape as func_8005333c |
| 1829 | cam_road.c | func_80053cc8 | small | 84 | yes | 100 | 3 | 5f5c18c | extern C angleABf, Vec3 out params |
| 1830 | cam_road.c | func_80053214 | medium | 148 | yes | 100 | 2 | 3b4143a | declare count before entry pointer to fix register order |
| 1831 | cam_road.c | func_800532a8 | medium | 148 | yes | 100 | 1 | ddaa936 | Twin of func_80053214 storing 1; matched first build |
| 1832 | cam_road.c | func_8004f654 | medium | 208 | yes | 100 | 1 | 4cd0c03 | straightforward field stores via global work pointer; first build |
| 1833 | cam_road.c | func_800512e8 | medium | 232 | yes | 100 | 1 | 1401e7f | straight translation; matched first build apart from pool labels |
| 1834 | cam_road.c | func_8004f724 | medium | 360 | yes | 100 | 3 | 655e94d | string literals 1.02/1.01; static inline version helper fixed r29/r30 order |
| 1835 | cam_road.c | func_8004f88c | medium | 528 | yes | 100 | 2 | 6652c25 | locals for camera fields declared in register order with separate x/y/z matched all registers |
| 1836 | cam_road.c | func_800524d0 | medium | 612 | incomplete | 98.80 | 6 | wip/func_800524d0 324d390 | reusing the rate variable stops 0.0f constant folding; left: fmadds fusion of 1+scale*x, atan2 arg load order (f32 prototype applied, unbuilt at cap) |
| 1837 | cam_road.c | func_80053d1c | large | 768 | functionally complete | 98.26 | 3 | wip/func_80053d1c 7667a9d | functionally complete: only register numbering differs; Vec3 by-value args, divide params in place, hit struct 0x30 |
| 1838 | cam_road.c | func_80052158 | large | 888 | functionally complete | 99.05 | 6 | wip/func_80052158 00eac66 | register/label differences only; __fabsf removed extra frsp, inline helpers for near and distance, segment locals |
| 1839 | evt_mobj.c | mobj_blk | huge | 2384 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1840 | evt_mobj.c | evt_mobj_blk | huge | 2072 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1841 | evt_mobj.c | evt_mobj_delete | tiny | 48 | yes | 100 | 1 | 60e9a78 | straightforward from m2c draft |
| 1842 | evt_mobj.c | func_800f8214 | tiny | 8 | yes | 100 | 2 | 30f5515 | trivial return 0; needed prototype |
| 1843 | evt_mobj.c | mobj_arrow | tiny | 8 | yes | 100 | 2 | f1d3de7 | trivial return 0; header prototype |
| 1844 | evt_mobj.c | evt_mobj_check | small | 112 | yes | 100 | 1 | f121117 | header declared UNKNOWN_FUNCTION; changed to user func |
| 1845 | evt_mobj.c | evt_mobj_hit_onoff | small | 100 | yes | 100 | 1 | 2e4e993 | straightforward |
| 1846 | evt_mobj.c | func_800f3980 | small | 100 | yes | 100 | 2 | 682c033 | header declared UNKNOWN_FUNCTION; changed to user func |
| 1847 | evt_mobj.c | func_800fab28 | small | 96 | yes | 100 | 2 | 47b1216 | needed a prototype |
| 1848 | evt_mobj.c | func_800fac0c | small | 104 | yes | 100 | 2 | 7cdb49b | u32 sentinel compare for addis/cmplwi |
| 1849 | evt_mobj.c | evt_mobj_set_interact_script | small | 112 | yes | 100 | 2 | fc55007 | standard two-arg setter; header decl typed |
| 1850 | evt_mobj.c | evt_mobj_set_item | small | 112 | yes | 100 | 1 | 0a0c341 | two-arg setter; header decl typed |
| 1851 | evt_mobj.c | func_800f379c | small | 112 | yes | 100 | 2 | 363a944 | joint name getter; local prototype |
| 1852 | evt_mobj.c | func_800f3fa8 | small | 112 | yes | 100 | 1 | a24cc70 | two-arg setter at 0x21c |
| 1853 | evt_mobj.c | func_800f429c | small | 112 | yes | 100 | 1 | 1dbb34b | two-arg setter at 0x54 |
| 1854 | evt_mobj.c | evt_mobj_entry | small | 124 | yes | 100 | 1 | ec0b0f2 | matched first build; header declared as user func |
| 1855 | evt_mobj.c | evt_mobj_exec_cancel | small | 120 | yes | 100 | 1 | 1dceab8 | string literal "me" via strcmp |
| 1856 | evt_mobj.c | func_800fab88 | medium | 132 | yes | 100 | 1 | 25a27ee | f32 params with initialised local Vec3, stored via (f32)(f64) casts |
| 1857 | evt_mobj.c | func_800f3714 | medium | 136 | yes | 100 | 2 | f431afc | header declared UNKNOWN_FUNCTION; changed to EVT_DECLARE_USER_FUNC with 3 args |
| 1858 | evt_mobj.c | func_800f5a48 | medium | 144 | functionally complete | 99.97 | 2 | wip/func_800f5a48 75f9cce | gave up at 2/6: only string-pool offset differs (earlier functions still stubs); header signature changed to evt user func |
| 1859 | evt_mobj.c | evt_mobj_set_anim | medium | 148 | yes | 100 | 1 | 6fe164a | same shape as exec_cancel with me string compare; matched first try apart from string label |
| 1860 | evt_mobj.c | evt_mobj_wait_animation_end | medium | 148 | yes | 100 | 1 | 4609e5b | m2c draft plus 'me' compare and 1.0f loop-times check; matched on first build |
| 1861 | evt_mobj.c | evt_mobj_get_position | medium | 164 | yes | 100 | 1 | a7d0ca6 | matched first build; same me-or-name pattern as neighbours |
| 1862 | evt_mobj.c | func_800f38d8 | medium | 168 | yes | 100 | 2 | 71e9d7d | plain evt user func; header changed from UNKNOWN_FUNCTION to EVT_DECLARE_USER_FUNC |
| 1863 | evt_mobj.c | mobj_hunmer_blk | medium | 168 | yes | 100 | 2 | 18b6b0a | switch with fallthrough 0 into 99; header UNKNOWN_FUNCTION replaced with real prototype |
| 1864 | evt_mobj.c | mobj_kan | medium | 176 | yes | 100 | 2 | 313a1b2 | signed (s32) cast on evtCheckID result; header prototype fixed |
| 1865 | evt_mobj.c | evt_mobj_flag_onoff | medium | 204 | yes | 100 | 2 | f13dc44 | m2c draft matched after u32 cast on mask |
| 1866 | evt_mobj.c | mobj_jump_kumo | medium | 212 | functionally complete | 99.92 | 3 | wip/mobj_jump_kumo 1b006e1 | only string-pool offsets differ (earlier strings in the file not yet decompiled); switch with single case, extern C for func_80142c90 |
| 1867 | evt_mobj.c | func_800f7ac0 | medium | 236 | functionally complete | 99.95 | 3 | wip/func_800f7ac0 e51279a | only string-pool offsets differ (pool lacks earlier stubbed strings); !(x<1.0f) and flags temp fixed the rest |
| 1868 | evt_mobj.c | evt_mobj_set_position | medium | 264 | yes | 100 | 1 | 6ea18b5 | initialised Vec3 local with (f32)(f64) stores; matched first build |
| 1869 | evt_mobj.c | evt_mobj_set_rotation | medium | 264 | yes | 100 | 1 | 87e5466 | same shape as set_position (initialised Vec3 with (f32)(f64) stores); first build |
| 1870 | evt_mobj.c | evt_mobj_set_scale | medium | 264 | yes | 100 | 1 | bde5213 | same shape as set_position: initialised Vec3 with (f32)(f64) stores |
| 1871 | evt_mobj.c | mobj_big_jump_kumo | medium | 300 | functionally complete | 99.96 | 3 | wip/mobj_big_jump_kumo cace080 | functionally complete; only string-pool offsets differ (A_1, S_1) |
| 1872 | evt_mobj.c | mobj_blk_decideItem | medium | 308 | incomplete | 84.34 | 6 | wip/mobj_blk_decideItem de9d148 | logic complete; branchless 0x226 select, head branch shape and table-sum loop induction not reproduced |
| 1873 | evt_mobj.c | evt_mobj_jumpstand | medium | 320 | yes | 100 | 2 | c74c2e5 | two separate flag /= statements gave the ori/oris order |
| 1874 | evt_mobj.c | evt_mobj_arrow | medium | 324 | yes | 100 | 2 | e04e4bd | string pool offsets: used extern lbl_803303e0 + offset since earlier file strings are not emitted yet |
| 1875 | evt_mobj.c | evt_mobj_save_blk | medium | 356 | yes | 100 | 1 | 29464e8 | matched first build; separate flag0 ORs, string pool offsets |
| 1876 | evt_mobj.c | evt_mobj_eria_block | medium | 360 | yes | 100 | 3 | 5edc18e | separate flag0 /= statements interleaved with field stores |
| 1877 | evt_mobj.c | evt_mobj_hunmer_blk | medium | 380 | yes | 100 | 1 | 7c98855 | matched first build: Vec3 initialised local with (f32)(f64) stores, like jumpstand family |
| 1878 | evt_mobj.c | mobj_kaze | medium | 380 | yes | 100 | 5 | d7e8e0c | u32 sfx handle for addis/cmplwi -1 compare; (f32)(f64) on second scale store gives the frsp |
| 1879 | evt_mobj.c | evt_mobj_zyo | medium | 416 | yes | 100 | 2 | 7b8db0d | m2c draft; separate /= statements for flag0 gave exact match |
| 1880 | evt_mobj.c | mobj_jumpstand | medium | 424 | yes | 100 | 1 | d032532 | m2c draft plus early-break shape; header signature changed to s32(MobjEntry*); matched first build |
| 1881 | evt_mobj.c | evt_mobj_kan | medium | 456 | yes | 100 | 3 | 6c81117 | declaring mobj first fixed registers; only float pool label differs (270.0f) |
| 1882 | evt_mobj.c | func_800f7bac | medium | 464 | yes | 100 | 3 | 2de358e | flag0 clear before state=99 fixed register order; !(x<1.0f) avoided cror |
| 1883 | evt_mobj.c | mobj_save_blk | medium | 468 | yes | 100 | 1 | 5d3c63a | m2c draft plus header prototype; matched first build |
| 1884 | evt_mobj.c | func_800f8a08 | medium | 480 | yes | 100 | 2 | bc438f1 | m2c draft; nested switches; flag0 clear before state=0 |
| 1885 | evt_mobj.c | evt_mobj_thako | medium | 484 | incomplete | 96.24 | 6 | wip/evt_mobj_thako edaa2b3 | table struct copy + names pointer + 'type += 2' + declaration order; left: entry/names register swap |
| 1886 | evt_mobj.c | func_800f8030 | medium | 484 | yes | 100 | 3 | 868fa7e | used !(x < 1.0f) for blt; clear flag before setting state |
| 1887 | evt_mobj.c | func_800f821c | medium | 492 | yes | 100 | 2 | 840fa7a | flag clear before state=0 fixed register order |
| 1888 | evt_mobj.c | func_800f4018 | medium | 532 | yes | 100 | 1 | ec07a8e | same shape as the npc jump function; matched first build |
| 1889 | evt_mobj.c | mobj_fire_block | medium | 564 | functionally complete | 99.93 | 4 | wip/mobj_fire_block 04515c1 | functionally complete: only fmuls operand order for 0.5*func_801318bc() left; header prototype changed to s32(MobjEntry*) |
| 1890 | evt_mobj.c | evt_mobj_hip_kui | medium | 592 | yes | 100 | 2 | af7d425 | straight from m2c draft; header already declares mobj_hip_kui; float literals 50/75/10 |
| 1891 | evt_mobj.c | evt_mobj_jump_kumo | medium | 616 | yes | 100 | 3 | 2089e35 | split flag0 ORs for order; mobj declared first for r30 |
| 1892 | evt_mobj.c | mobj_eria_block | large | 648 | yes | 100 | 6 | f8d2fb1 | empty case 4 plus default gave the switch tree |
| 1893 | evt_mobj.c | func_800f7d7c | large | 692 | functionally complete | 99.74 | 8 | wip/func_800f7d7c a1f689f | static inline body fixed mobj/string registers, pointer step fixed loop regs; left: flag r28 vs r27, order of final flag clear |
| 1894 | evt_mobj.c | evt_mobj_kaze | large | 720 | incomplete | 98.89 | 8 | wip/evt_mobj_kaze 2e3e033 | work must be read back from mobj->userWork to share r31; only one stack store (stw 0x28) scheduled differently; header decl changed to EVT_DECLARE_USER_FUNC |
| 1895 | evt_mobj.c | evt_mobj_sui | large | 728 | yes | 100 | 2 | fd46e52 | switch statements for type dispatch; two separate flag0 /= for ori/oris order |
| 1896 | evt_mobj.c | func_800f9b14 | large | 732 | incomplete | 99.96 | 8 | wip/func_800f9b14 581b320 | only the stack slots of the per-iteration GXColor and its by-value copy are swapped (0xc/0x10); local f32 scale=1.0f and float/GPR declaration order fixed the rest |
| 1897 | evt_mobj.c | mobj_sui_15 | large | 788 | incomplete | 99.57 | 8 | wip/mobj_sui_15 4c2bad9 | only string-pool base register r29/r30 differs; model declared at function top and (s32) cast on evtCheckID helped |
| 1898 | evt_mobj.c | func_800f97f0 | large | 804 | yes | 100 | 4 | 3da07b5 | m2c draft; work struct, header prototype; flip via s32 temp != 0 |
| 1899 | evt_mobj.c | mobj_hip_kui | large | 896 | yes | 100 | 3 | 3a6cb48 | m2c draft worked; (s32) cast on evtCheckID; swapped final flag/state statement order |
| 1900 | evt_mobj.c | mobj_sui | large | 924 | yes | 100 | 2 | 212ff86 | m2c draft; (s32) cast on evtCheckID and flag clear before state=0 |
| 1901 | evt_mobj.c | evt_mobj_fire_block | large | 952 | yes | 100 | 3 | f580191 | inline set-position helper fixed Vec3 stack order; only label differences left |
| 1902 | evt_mobj.c | func_800f7680 | large | 1088 | yes | 100 | 8 | 558be1f | float setup: count computed before half = width / 2.0f; flag clear before state store |
| 1903 | evt_mobj.c | mobj_zyo | large | 1088 | yes | 100 | 4 | f9bd019 | jumptable switch written from asm; u16 range check as motion + 0xffe5 |
| 1904 | evt_mobj.c | func_800f71d8 | large | 1192 | yes | 100 | 2 | 1eba84d | m2c draft nearly exact; case 91 needed flag0 clear before state store |
| 1905 | evt_mobj.c | mobj_thako | large | 1332 | yes | 100 | 5 | 98d8c39 | data base via local scripts pointer; hitObj clear is a for loop; reload userWork via evt local |
| 1906 | evt_mobj.c | func_800f8408 | large | 1536 | yes | 100 | 4 | 5880006 | jumptable switch; /2.0f gives the fmuls operand order; remaining diffs look like jumptable label numbering only |
| 1907 | seq_game.c | seq_gameExit | tiny | 4 | yes | 100 | 1 | 1ebaed1 | tail call to wpadCursorOff |
| 1908 | seq_game.c | loadMapdataBin | small | 80 | yes | 100 | 4 | e16bb6d | only string-pool offset differs: needs p_wii_ before the format string (earlier undecompiled function); pad helper added, last prototype fix unbuilt before finish |
| 1909 | seq_game.c | seq_gameInit | medium | 196 | functionally complete | 98.98 | 3 | wip/seq_gameInit d20baee | register numbering only (r28-r30 for globals/flag/mapName); functionally complete |
| 1910 | seq_game.c | seqGameReadConnectedMapNames | medium | 516 | incomplete | 97.83 | 3 | wip/seqGameReadConnectedMapNames a017289 | functionally complete; static inline add-name helper; only register numbering differs |
| 1911 | seq_game.c | seqGamePreloadScriptsSpawnedNpcs | medium | 520 | functionally complete | 99.46 | 3 | wip/seqGamePreloadScriptsSpawnedNpcs 3149007 | functionally complete: only register numbering and string-pool label differ; inline name-add helper; removed string pool pad |
| 1912 | seq_game.c | seqGamePreloadConnectedMaps | large | 972 | incomplete | 97.74 | 8 | wip/seqGamePreloadConnectedMaps bb5ed87 | structure matches (271 vs 269 lines); remaining diffs mostly loop counter/work-pointer register numbering |
| 1913 | wpadmgr.c | wpadMain | huge | 2848 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1914 | seq_mapchange.c | seq_mapChangeMain | huge | 2868 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1915 | seq_mapchange.c | seq_mapChangeExit | tiny | 4 | yes | 100 | 1 | 7e70b55 | tail call to GXResetOverflowCount |
| 1916 | seq_mapchange.c | _unload | medium | 408 | functionally complete | 99.98 | 1 | wip/_unload 4fa68bf | gave up at 1/6: only string-pool offset differs (bos sits after seq_mapChangeMain's not-yet-decompiled strings); should resolve once Main is written |
| 1917 | seq_logo.c | seq_logoDisp | huge | 3136 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1918 | seq_logo.c | seq_logoExit | small | 72 | yes | 100 | 1 | 48e88b6 | label-only difference is wp symbol name |
| 1919 | seq_logo.c | seq_logoInit | medium | 296 | yes | 100 | 3 | 6edd963 | only symbol-name diffs (wp vs lbl_805ae0a0); reusing one file pointer for holdSidewaysTpl fixed register hold |
| 1920 | spmario.c | viPostCallback | medium | 408 | yes | 100 | 3 | b468bcb | static dropped (unused statics get stripped); added deltaTime field; time cap is 359999999 s in ticks |
| 1921 | spmario.c | spmarioMain | medium | 624 | yes | 100 | 4 | 11b6c13 | static inline shutdown helper; casts for header prototypes (DVDGetDriveStatus, wpadAllRumbleOff) |
| 1922 | spmario.c | wiiRumbleCheck | large | 692 | yes | 100 | 3 | 4f41f5f | overlay struct for rumble fields; (s32)gp + i cast fixes add operand order; flag store before time store |
| 1923 | spmario.c | wiiDvdCheckThread | large | 1064 | incomplete | 99.96 | 8 | wip/wiiDvdCheckThread 2609847 | store discIsEjected before messageId fixed constant reuse; non-static because unreferenced static is dropped until spmarioInit exists |
| 1924 | spmario.c | spmarioInit | large | 1788 | incomplete | 98.69 | 8 | wip/spmarioInit 1d023fe | only r30/r31 swap (mode table base vs wide flag) left; table is likely file-local .data (pooled base), declared extern here; unusedZero is a byte |
| 1925 | evt_nand.c | func_802416e8 | tiny | 64 | yes | 100 | 1 | a7fdd43 | straightforward |
| 1926 | evt_nand.c | func_80241728 | tiny | 36 | yes | 100 | 3 | 62d85c7 | prototype; no spm:: namespace |
| 1927 | evt_nand.c | func_8024174c | tiny | 44 | yes | 100 | 1 | 30b2460 | straightforward |
| 1928 | evt_nand.c | func_80241778 | tiny | 48 | yes | 100 | 1 | 2a8622d | straightforward |
| 1929 | evt_nand.c | func_80241804 | tiny | 4 | yes | 100 | 2 | 283d187 | self-branch: recursive call with prototype |
| 1930 | evt_nand.c | func_80241408 | small | 108 | yes | 100 | 1 | 5fb9410 | straightforward |
| 1931 | evt_nand.c | func_80241474 | small | 108 | yes | 100 | 1 | 795eb1f | straightforward |
| 1932 | evt_nand.c | func_802414e0 | small | 108 | yes | 100 | 1 | f9ef6d9 | straightforward |
| 1933 | evt_nand.c | func_802415e4 | small | 108 | yes | 100 | 1 | e3acf21 | straightforward |
| 1934 | evt_nand.c | func_802417a8 | small | 92 | yes | 100 | 1 | af49acb | straightforward |
| 1935 | evt_nand.c | func_8024154c | medium | 152 | yes | 100 | 1 | 8d1a76f | m2c draft matched on first build |
| 1936 | evt_nand.c | func_80241650 | medium | 152 | yes | 100 | 1 | bb74386 | same shape as func_8024154c; matched first build |
| 1937 | seq_load.c | seq_loadExit | tiny | 4 | yes | 100 | 1 | acd62fb | tail call to loadExit |
| 1938 | seq_load.c | seq_loadInit | tiny | 44 | yes | 100 | 1 | 0a380e7 | three calls; casts for unknown prototypes |
| 1939 | seq_load.c | initNewSaveFile | small | 108 | yes | 100 | 1 | cad956d | straightforward from m2c draft; matched first build |
| 1940 | seq_load.c | seq_loadMain | large | 1248 | yes | 100 | 1 | fa960f1 | m2c no draft (external jump table); nested switches, map-name cases written individually |
| 1941 | seq_gameover.c | seq_gameOverExit | small | 116 | yes | 100 | 2 | af61412 | straightforward; no namespaces in src |
| 1942 | seq_gameover.c | seq_gameOverInit | medium | 256 | yes | 100 | 1 | 2eaa94a | first build; only pool/string label names differ |
| 1943 | seq_gameover.c | seq_gameOverMain | large | 1128 | yes | 100 | 5 | c3d5b56 | jump-table switch; height term written as func_801318f8() / 2.0f to get fmadds operand order |
| 1944 | homebuttondrv.c | homebuttonMain | huge | 2180 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 1945 | homebuttondrv.c | func_80242198 | tiny | 28 | yes | 100 | 1 | 3a485c5 | simple flag access on work struct |
| 1946 | homebuttondrv.c | func_802421dc | tiny | 20 | yes | 100 | 2 | 5ea117a | simple flag access on work struct |
| 1947 | homebuttondrv.c | func_802421f0 | tiny | 20 | yes | 100 | 2 | d8a7e46 | simple flag access on work struct |
| 1948 | homebuttondrv.c | homebuttonAllowOpen | tiny | 20 | yes | 100 | 1 | 61bb17e | simple flag access on work struct |
| 1949 | homebuttondrv.c | homebuttonForbidOpen | tiny | 20 | yes | 100 | 1 | 5c63e94 | simple flag access on work struct |
| 1950 | homebuttondrv.c | func_802418c8 | small | 76 | yes | 100 | 2 | e296bd9 | callback s32(s32); one-case switch gives beq/b |
| 1951 | homebuttondrv.c | homebuttonDumpEfb | small | 120 | functionally complete | 99.00 | 3 | wip/homebuttonDumpEfb ef69bad | functionally complete; r30/r31 swapped, try declaring width first |
| 1952 | homebuttondrv.c | homebuttonInit | medium | 192 | yes | 100 | 1 | 085b5a5 | m2c draft; local overlay struct for work fields; matched first build |
| 1953 | homebuttondrv.c | homebuttonDisp | large | 1724 | yes | 100 | 6 | f6748fc | all remaining differences are pool labels; named GXColor copy for stack order, /2.0f for fmuls operand order |
| 1954 | evt_snd.c | evt_snd_bgmoff | tiny | 44 | yes | 100 | 2 | dcbbede | straightforward evt wrapper |
| 1955 | evt_snd.c | evt_snd_envon | tiny | 52 | yes | 100 | 1 | 5b629f2 | straightforward evt wrapper |
| 1956 | evt_snd.c | evt_snd_flag_off | tiny | 52 | yes | 100 | 2 | bf90534 | u16 cast; header return type fixed |
| 1957 | evt_snd.c | evt_snd_get_last_sfx_id | tiny | 48 | yes | 100 | 1 | cbafafe | straightforward evt wrapper |
| 1958 | evt_snd.c | evt_snd_set_sfx_reverb_mode | tiny | 48 | yes | 100 | 1 | 9d54776 | straightforward evt wrapper |
| 1959 | evt_snd.c | evt_snd_sfxoff | tiny | 48 | yes | 100 | 1 | 193923f | straightforward evt wrapper |
| 1960 | evt_snd.c | func_800d2268 | tiny | 44 | yes | 100 | 1 | 43456ff | straightforward evt wrapper |
| 1961 | evt_snd.c | func_800d3000 | tiny | 48 | yes | 100 | 1 | b0bec68 | straightforward evt wrapper |
| 1962 | evt_snd.c | func_800d31a0 | tiny | 48 | yes | 100 | 1 | c8e57ce | straightforward evt wrapper |
| 1963 | evt_snd.c | func_800d34b8 | tiny | 44 | yes | 100 | 2 | 630fcda | straightforward evt wrapper |
| 1964 | evt_snd.c | evt_snd_flag_on | tiny | 52 | yes | 100 | 3 | b9cadd1 | header decl changed to user func; u16 cast to spsndSetFlag |
| 1965 | evt_snd.c | evt_snd_sfx_wait | tiny | 64 | yes | 100 | 1 | 972e2f6 | return x ? 0 : 2 |
| 1966 | evt_snd.c | evt_snd_sfx_wait_name | tiny | 64 | yes | 100 | 1 | bd65198 | return x ? 0 : 2 |
| 1967 | evt_snd.c | evt_snd_sfxon | tiny | 52 | yes | 100 | 1 | ebf1d7b | cast spsndSFXOn to return s32 |
| 1968 | evt_snd.c | func_800d247c | tiny | 60 | yes | 100 | 1 | 2c92e3e | return x ? 0 : 2, s32 cast of callee |
| 1969 | evt_snd.c | evt_snd_bgmoff_f_d | small | 68 | yes | 100 | 1 | 351b862 | straight match: load arg0 before evtGetValue |
| 1970 | evt_snd.c | evt_snd_bgmon | small | 68 | yes | 100 | 3 | beb10ed | explicit u32 cast for flags (-W error) |
| 1971 | evt_snd.c | evt_snd_channel_fadeout | small | 68 | yes | 100 | 1 | 387325d | straight match |
| 1972 | evt_snd.c | func_800d22d8 | small | 68 | yes | 100 | 1 | c22d395 | straight match |
| 1973 | evt_snd.c | func_800d2388 | small | 68 | yes | 100 | 3 | 20ac471 | header declared it UNKNOWN_FUNCTION; changed to EVT_UNKNOWN_USER_FUNC |
| 1974 | evt_snd.c | evt_snd_envon_f | small | 84 | yes | 100 | 1 | 9968cb1 | int args read to locals, cast callee |
| 1975 | evt_snd.c | func_800d2438 | small | 68 | yes | 100 | 2 | ed004e9 | header decl changed to EVT_UNKNOWN_USER_FUNC |
| 1976 | evt_snd.c | func_800d34e4 | small | 68 | yes | 100 | 1 | fd61b46 | int args read to locals, cast callee |
| 1977 | evt_snd.c | func_800d3594 | small | 68 | yes | 100 | 1 | b4e0770 | int args read to locals, cast callee |
| 1978 | evt_snd.c | func_800d3644 | small | 68 | yes | 100 | 1 | 7cbeedb | int args read to locals, cast callee |
| 1979 | evt_snd.c | evt_snd_sfx_flag_off | small | 92 | yes | 100 | 1 | 1923f87 | direct match |
| 1980 | evt_snd.c | evt_snd_sfx_flag_on | small | 92 | yes | 100 | 1 | 7bb7158 | direct match |
| 1981 | evt_snd.c | evt_snd_sfxon_3d_player | small | 88 | yes | 100 | 1 | ea88c66 | direct match |
| 1982 | evt_snd.c | func_800d2fa4 | small | 92 | yes | 100 | 3 | 1a1ccc3 | needed local prototype and u32 casts |
| 1983 | evt_snd.c | func_800d33dc | small | 84 | yes | 100 | 1 | 2edea74 | direct match |
| 1984 | evt_snd.c | func_800d2834 | small | 96 | yes | 100 | 1 | 7d2e5f5 | header decl changed to evt user func |
| 1985 | evt_snd.c | func_800d2894 | small | 104 | yes | 100 | 1 | 455a179 | header decl changed to evt user func |
| 1986 | evt_snd.c | func_800d30e8 | small | 92 | yes | 100 | 2 | 9ecf604 | header decl changed to evt user func; s8 volume cast |
| 1987 | evt_snd.c | func_800d3144 | small | 92 | yes | 100 | 1 | 82ccff7 | straightforward |
| 1988 | evt_snd.c | func_800d3248 | small | 92 | yes | 100 | 1 | d7b348c | header decl changed to evt user func |
| 1989 | evt_snd.c | evt_snd_bgmon_f_d | small | 108 | yes | 100 | 1 | e8baaf6 | straightforward, cast unknown callee |
| 1990 | evt_snd.c | evt_snd_get_bgm_name | small | 108 | yes | 100 | 2 | 5dc9765 | header decl changed to user func |
| 1991 | evt_snd.c | func_800d231c | small | 108 | yes | 100 | 1 | 4b57731 | straightforward |
| 1992 | evt_snd.c | func_800d23cc | small | 108 | yes | 100 | 1 | 0534f38 | straightforward |
| 1993 | evt_snd.c | func_800d3528 | small | 108 | yes | 100 | 1 | 8472113 | straightforward |
| 1994 | evt_snd.c | evt_snd_sfxon_npc | small | 112 | yes | 100 | 1 | 80ff2eb | plain evt wrapper from asm |
| 1995 | evt_snd.c | func_800d2c58 | small | 128 | yes | 100 | 1 | c1780cd | plain evt wrapper from asm |
| 1996 | evt_snd.c | func_800d31d0 | small | 120 | yes | 100 | 1 | cad46cc | plain evt wrapper from asm |
| 1997 | evt_snd.c | func_800d35d8 | small | 108 | yes | 100 | 1 | 8b46b48 | plain evt wrapper from asm |
| 1998 | evt_snd.c | func_800d3688 | small | 108 | yes | 100 | 2 | c86f1fc | plain evt wrapper from asm |
| 1999 | evt_snd.c | func_800d3060 | medium | 136 | yes | 100 | 3 | 3dbedb5 | Vec3 filled directly by evtGetFloat; header changed to EVT_UNKNOWN_USER_FUNC |
| 2000 | evt_snd.c | evt_snd_sfxon_3d | medium | 140 | yes | 100 | 2 | 63d3e42 | Straightforward: three evtGetFloat into a stack Vec3, then spsndSFXOn_3D |
| 2001 | evt_snd.c | evt_snd_sfxon_npc_delay | medium | 156 | yes | 100 | 1 | 867048d | matched first build: three evtGetValue locals, then npc lookup; id passed to cast spsndSFX_delay |
| 2002 | evt_snd.c | func_800d2a58 | medium | 156 | yes | 100 | 2 | 32119e6 | modelled on evt_snd_sfxon_3d; header decl changed to EVT_UNKNOWN_USER_FUNC, s32/u32 casts |
| 2003 | evt_snd.c | func_800d2ed0 | medium | 164 | yes | 100 | 2 | e7b2721 | delay pattern like func_800d2c58; header UNKNOWN_FUNCTION changed to EVT_UNKNOWN_USER_FUNC |
| 2004 | evt_snd.c | evt_snd_sfxon_character | medium | 208 | yes | 100 | 1 | e0687cb | switch on (s8) mario character; matched first try |
| 2005 | evt_snd.c | evt_snd_sfxon_3d_player_character | medium | 224 | yes | 100 | 1 | 41c247d | same switch shape as evt_snd_sfxon_character; matched first build |
| 2006 | evt_snd.c | func_800d2db8 | medium | 280 | yes | 100 | 2 | f30dc7b | switch on character as in sibling; header declaration changed to evt user func |
| 2007 | evt_snd.c | evt_snd_get_bgm_wait_time | large | 732 | functionally complete | 98.44 | 3 | wip/evt_snd_get_bgm_wait_time 930aa1c | only r29/r30 swap between args pointer and BgmEntry; 13 strcmp chain over BGM FF names |
| 2008 | gxsub.c | gxsubEnableTexAlpha | tiny | 16 | yes | 100 | 2 | f46fbc2 | tiny setter; work struct pointer lbl_805ae138 |
| 2009 | gxsub.c | gxsubInit_Cam | tiny | 52 | yes | 100 | 1 | 07509b3 | tiny; calls gxsubInit then stores camera |
| 2010 | gxsub.c | gxsubGetTexHeight | small | 88 | yes | 100 | 1 | 4eba922 | straight from m2c draft |
| 2011 | gxsub.c | gxsubGetTexWidth | small | 88 | yes | 100 | 1 | e236443 | straight from m2c draft |
| 2012 | gxsub.c | gxsubInit | medium | 276 | yes | 100 | 1 | f2917e8 | m2c draft plus local GXColor initializer; matched first build |
| 2013 | gxsub.c | gxsubDrawSphere | medium | 312 | yes | 100 | 1 | 6f63968 | m2c draft; GXColor initializer from fields, matched first build |
| 2014 | gxsub.c | gxsubInit_Colour | medium | 312 | yes | 100 | 1 | 7193ff3 | same shape as gxsubInit with colour vtx attr; matched first build |
| 2015 | gxsub.c | gxsubInit_Tpl | medium | 320 | yes | 100 | 1 | befb062 | same shape as gxsubInit with tpl and UV attributes; only pool labels differ |
| 2016 | gxsub.c | gxsubDrawLine | medium | 428 | yes | 100 | 4 | 71de06c | header signature was wrong (two Vec3 pointers, width, colour); non-const Vec3 pointers stopped load hoisting into prologue and fixed FIFO load order |
| 2017 | gxsub.c | gxsubDrawQuad | medium | 460 | yes | 100 | 1 | fbce9f0 | first try; early return on zero width/height, GXColor by value copied to local |
| 2018 | gxsub.c | gxsubDrawQuadMtx | medium | 468 | yes | 100 | 3 | dfdcfd3 | same shape as gxsubDrawQuad plus PSMTXConcat; inline expressions width / 2.0f give var-first fmuls order; only pool labels differ |
| 2019 | gxsub.c | gxsubDrawLineSquare | medium | 500 | yes | 100 | 2 | b0244c5 | closed line strip like DrawQuad; GXSetLineWidth called via u32 cast to avoid clrlwi |
| 2020 | gxsub.c | gxsubDrawQuadGradient | medium | 536 | incomplete | 89.03 | 6 | wip/gxsubDrawQuadGradient 31cc864 | colour load / FIFO base scheduling: 48 variants (pipe type, geometry locals, colour locals) all stayed at 44 differing |
| 2021 | gxsub.c | gxsubDrawLineSquareMtx | medium | 544 | yes | 100 | 1 | 2f67869 | matched first try, pattern from DrawQuadMtx plus camCheck3d zmode |
| 2022 | gxsub.c | gxsubDrawTextureMtx | large | 820 | yes | 100 | 1 | 364f523 | matched first build; only pool labels differ in fdiff |
| 2023 | gxsub.c | gxsubDrawTexture | large | 880 | yes | 100 | 1 | 4502226 | Followed gxsubDrawTextureMtx shape; __fabsf scale; first build only pool labels |
| 2024 | gxsub.c | gxsubDrawDottedLine | large | 1168 | yes | 100 | 3 | 8a0289e | dotted line via u16 texcoords, ends with inlined gxsubInit_Cam; width / 8.0f gives the fmuls operand order |
| 2025 | seq_load_sub.c | loadMain | huge | 4468 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2026 | seq_load_sub.c | func_8017e880 | huge | 9296 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2027 | seq_load_sub.c | loadExit | tiny | 12 | yes | 100 | 3 | b81d0b9 | fileFree of wp->fileselTpl via lbl_805ae0d0 |
| 2028 | seq_load_sub.c | loadInit | medium | 408 | yes | 100 | 3 | fb9ebf7 | static inline byte-wise GXColor copy gave the per-colour address reuse |
| 2029 | seq_load_sub.c | func_8017e5f8 | large | 648 | yes | 100 | 4 | 0274a7f | signed loop counter with unsigned bound (i < 8u) keeps add r4 instead of an induction variable |
| 2030 | seq_load_sub.c | func_8017e320 | large | 728 | functionally complete | 99.78 | 4 | wip/func_8017e320 0498a08 | w/h assigned then *=4.0f separately fixed conversion order; remaining: pool labels and fmuls operand order on the half-size products (try constant order e.g. 0.5f*w vs w*0.5f) |
| 2031 | spmario_snd.c | spsndSFXMain | huge | 5960 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2032 | spmario_snd.c | __spsndSFXOn | huge | 2264 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2033 | spmario_snd.c | spsndBGMMain | huge | 2052 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2034 | spmario_snd.c | func_8023cc90 | tiny | 8 | yes | 100 | 1 | bf01d20 | tail-call thunk |
| 2035 | spmario_snd.c | func_8023cc98 | tiny | 4 | yes | 100 | 1 | b57839b | tail-call thunk |
| 2036 | spmario_snd.c | func_8023ce1c | tiny | 4 | yes | 100 | 1 | c2a1b1b | tail-call thunk |
| 2037 | spmario_snd.c | func_8023dc88 | tiny | 8 | yes | 100 | 1 | dabb5e7 | tail-call thunk |
| 2038 | spmario_snd.c | func_8023dc90 | tiny | 4 | yes | 100 | 1 | 8f78b86 | tail-call thunk |
| 2039 | spmario_snd.c | spsndBGMOff | tiny | 8 | yes | 100 | 1 | a2b8777 | tail-call thunk |
| 2040 | spmario_snd.c | spsndBGMOff_f_d_alt | tiny | 4 | yes | 100 | 2 | 05ea023 | tail-call thunk |
| 2041 | spmario_snd.c | spsndBGMOn | tiny | 8 | yes | 100 | 1 | 139cdb9 | tail-call thunk |
| 2042 | spmario_snd.c | spsndBGMOn_f_d_alt | tiny | 4 | yes | 100 | 1 | 46d7c11 | tail-call thunk |
| 2043 | spmario_snd.c | spsndENVOn | tiny | 4 | yes | 100 | 1 | 983c292 | tail-call thunk |
| 2044 | spmario_snd.c | func_8023e2a0 | tiny | 12 | yes | 100 | 2 | e6f32f3 | straightforward tiny function |
| 2045 | spmario_snd.c | func_8023e324 | tiny | 16 | yes | 100 | 1 | 9cef262 | straightforward tiny function |
| 2046 | spmario_snd.c | spsndClearFlag | tiny | 24 | yes | 100 | 1 | d8047f6 | straightforward tiny function |
| 2047 | spmario_snd.c | spsndGetFlag | tiny | 16 | yes | 100 | 1 | ea21021 | straightforward tiny function |
| 2048 | spmario_snd.c | spsndSFXOn | tiny | 24 | yes | 100 | 1 | 3ef111d | straightforward tiny function |
| 2049 | spmario_snd.c | spsndSFXOnVol | tiny | 24 | yes | 100 | 2 | 80cf09c | straightforward tiny function |
| 2050 | spmario_snd.c | spsndSFXOn_3D | tiny | 8 | yes | 100 | 2 | 72a3ba1 | straightforward tiny function |
| 2051 | spmario_snd.c | spsndSFXOn_UnkEffect | tiny | 24 | yes | 100 | 1 | c8a3da6 | straightforward tiny function |
| 2052 | spmario_snd.c | spsndSetFlag | tiny | 24 | yes | 100 | 1 | 1f4f7c9 | straightforward tiny function |
| 2053 | spmario_snd.c | spsndSetSFXReverbMode | tiny | 16 | yes | 100 | 1 | 16ef14c | straightforward tiny function |
| 2054 | spmario_snd.c | __arraydtor_spsndSfxPlayers | tiny | 28 | yes | 100 | 1 | 974cd9c | straightforward |
| 2055 | spmario_snd.c | func_80237a10 | tiny | 56 | incomplete | 85.71 | 4 | wip/func_80237a10 6100d01 | 3-way return fixed branches; prologue lwz/stw order remains |
| 2056 | spmario_snd.c | func_80237b94 | tiny | 60 | yes | 100 | 3 | 1acbc92 | static inline compare helper with const void* params fixed prologue order |
| 2057 | spmario_snd.c | func_8023d1f8 | tiny | 32 | yes | 100 | 2 | d065045 | local element pointer gives lwzux |
| 2058 | spmario_snd.c | func_8023e308 | tiny | 28 | yes | 100 | 1 | a91f882 | straightforward |
| 2059 | spmario_snd.c | spsndCheckBgmPlaying | tiny | 32 | yes | 100 | 1 | 93b4128 | straightforward |
| 2060 | spmario_snd.c | spsndGetBgmName | tiny | 40 | yes | 100 | 1 | cdd9432 | straightforward |
| 2061 | spmario_snd.c | spsndGetSFXEntry | tiny | 32 | yes | 100 | 1 | 6310111 | straightforward |
| 2062 | spmario_snd.c | spsndSetPosDirListener | tiny | 64 | yes | 100 | 1 | eec110c | straightforward |
| 2063 | spmario_snd.c | func_80238868 | small | 76 | yes | 100 | 2 | 326c409 | plain loop; u32 param |
| 2064 | spmario_snd.c | spsndMain | small | 80 | yes | 100 | 1 | a84ae95 | flags cached in u16 local |
| 2065 | spmario_snd.c | spsndSFX_flagOff | small | 80 | yes | 100 | 1 | f84a37a | same guard as vol |
| 2066 | spmario_snd.c | spsndSFX_flagOn | small | 80 | yes | 100 | 1 | 96d59f0 | same guard as vol |
| 2067 | spmario_snd.c | spsndSFX_vol | small | 72 | yes | 100 | 1 | cc4706a | SFX player struct, direct guard |
| 2068 | spmario_snd.c | func_8023c484 | small | 84 | yes | 100 | 2 | 4f497e5 | C++ destructor shape |
| 2069 | spmario_snd.c | func_8023e2ac | small | 92 | yes | 100 | 1 | 322d092 | destructor with member null check |
| 2070 | spmario_snd.c | spsndExit | small | 84 | yes | 100 | 3 | b317fb8 | needed OSInterrupt.h; != 0 into u32 |
| 2071 | spmario_snd.c | spsndSFX_chk | small | 96 | yes | 100 | 1 | b9c1326 | typed header prototype |
| 2072 | spmario_snd.c | spsndSetSfxPlayerPos | small | 92 | yes | 100 | 1 | 2992f2f | added position field to SpsndSfx |
| 2073 | spmario_snd.c | func_8023824c | small | 100 | yes | 100 | 2 | f3f50f9 | nested call chain |
| 2074 | spmario_snd.c | func_80238804 | small | 100 | yes | 100 | 1 | 7c960c8 | straightforward |
| 2075 | spmario_snd.c | func_8023e334 | small | 104 | yes | 100 | 1 | c813fd8 | two member destructors |
| 2076 | spmario_snd.c | func_8023e3b8 | small | 124 | yes | 100 | 2 | a7f040b | needed class with virtuals for r12 dispatch |
| 2077 | spmario_snd.c | spsndSFX_pit | small | 96 | yes | 100 | 3 | 01cb723 | clamp, s16 cast |
| 2078 | spmario_snd.c | spsndSFX_chkName | small | 128 | yes | 100 | 1 | 63f66aa | matched first build: loop over SpsndSfx array, strcmp on entry name |
| 2079 | spmario_snd.c | func_8023872c | medium | 136 | yes | 100 | 1 | 3812c0a | straight calls plus a for loop; matched first build |
| 2080 | spmario_snd.c | spsndSFX_getIdPlayingName | medium | 136 | yes | 100 | 1 | 57db0c3 | matched first build; same loop shape as chkName, header signature given s32(const char*) |
| 2081 | spmario_snd.c | spsndUnpause | medium | 144 | incomplete | 86.67 | 6 | wip/spsndUnpause f3e73db | logic complete; original keeps separate base pointers (r31=voices, r3=work) from TU-pooled bss that an extern overlay struct folds away |
| 2082 | spmario_snd.c | func_80237a48 | medium | 160 | yes | 100 | 3 | ac9ce18 | unsigned literals (0xdu) give cmplwi; copy branch first in if/else |
| 2083 | spmario_snd.c | func_8023d218 | medium | 160 | yes | 100 | 4 | d718052 | virtual SetPitch via local class; f32 pitch local before inline null check fixed order |
| 2084 | spmario_snd.c | spsndSFX_delay | medium | 168 | yes | 100 | 1 | 13afe71 | matched first build; header signature set to (u32 id, s32 delay) |
| 2085 | spmario_snd.c | func_80237ae8 | medium | 172 | yes | 100 | 3 | f0863ae | declare value before sign, assign separately; one transient OSError writing attempts.json in build.py, rerun worked |
| 2086 | spmario_snd.c | spsndPause | medium | 176 | yes | 100 | 2 | 43879f4 | count read via overlay struct; cast func_802f4d0c to return pointer (header declares it) |
| 2087 | spmario_snd.c | func_8023cf14 | medium | 212 | yes | 100 | 1 | 12aa75d | first build matched; header prototype changed from unknown to (s32 player, s32 fadeMsec), overlay struct for fade fields |
| 2088 | spmario_snd.c | func_8023d0dc | medium | 212 | yes | 100 | 1 | 894c14e | same shape as func_8023cf14 on second fade fields at 0x20; header signature declared |
| 2089 | spmario_snd.c | func_8023b77c | medium | 220 | yes | 100 | 1 | 83fa27c | matched first build; fade fields added to SpsndSfx, header prototype takes s32 time |
| 2090 | spmario_snd.c | func_8023b974 | medium | 228 | yes | 100 | 2 | 0b43d5f | same shape as func_8023d0dc; header prototype added |
| 2091 | spmario_snd.c | func_8023dda4 | medium | 236 | yes | 100 | 2 | 2d613e8 | fade-in loop like func_8023b77c over 10 ENV entries; header prototype replaced UNKNOWN_FUNCTION |
| 2092 | spmario_snd.c | func_8023dfa0 | medium | 236 | yes | 100 | 2 | 4e0f9ef | same shape as func_8023dda4 on second fade field set; gave header real signature |
| 2093 | spmario_snd.c | spsndSFXOff | medium | 236 | yes | 100 | 2 | 7fc0826 | inline handle IsAttached/Stop gives double beq; declare entry before sfx pointer for r31/r30 |
| 2094 | spmario_snd.c | func_8023ce20 | medium | 244 | functionally complete | 98.61 | 3 | wip/func_8023ce20 d06a303 | functionally complete: only r8/r9 swap and pool labels; s32 target with (s16) casts at uses |
| 2095 | spmario_snd.c | func_8023cfe8 | medium | 244 | functionally complete | 98.61 | 4 | wip/func_8023cfe8 73966bd | only r8/r9 swapped (pointer vs shifted target); s32 target with (s16) casts fixed shape |
| 2096 | spmario_snd.c | func_8023b680 | medium | 252 | yes | 100 | 5 | 379e1b7 | s32 shifted target with (s16) casts at each use; header signature (s32 volume, s32 time) |
| 2097 | spmario_snd.c | __sinit_spmario_snd_c | medium | 260 | yes | 100 | 5 | 11efe04 | hand-written sinit; separate static bss objects give the pooled base; only the bss anchor label differs |
| 2098 | spmario_snd.c | func_8023dc94 | medium | 272 | yes | 100 | 3 | d58fdf4 | s32 target = volume<<8 with (s16) casts at each use |
| 2099 | spmario_snd.c | func_8023de90 | medium | 272 | yes | 100 | 2 | 4c03bed | fade2 twin of func_8023dc94; header signature added |
| 2100 | spmario_snd.c | func_8023e08c | medium | 272 | yes | 100 | 1 | d11d974 | same shape as func_8023de90 with third fade fields at 0x2c; header prototype added |
| 2101 | spmario_snd.c | func_8023b858 | medium | 284 | yes | 100 | 3 | 5e7cdf5 | declaring target before p fixed r8/r9 swap; header UNKNOWN_FUNCTION replaced with prototype |
| 2102 | spmario_snd.c | func_8023d2b8 | medium | 300 | yes | 100 | 3 | 64c3102 | u8 volume chain; /127 then (u16)(v*fade/100)>>8; header prototype added |
| 2103 | spmario_snd.c | func_8023db5c | medium | 300 | yes | 100 | 1 | f8297b6 | matched first build; separate fade fields at 0xc-0x12, constant -0x6400 else branch kept |
| 2104 | spmario_snd.c | func_8023b38c | medium | 328 | yes | 100 | 1 | 3ce78f8 | first build matched; named 0x2c-0x33 as second fade fields, same shape as other fades |
| 2105 | spmario_snd.c | _spsndSFXOn | medium | 352 | yes | 100 | 4 | e54ddaf | bubble strings referenced via lbl_80344238+offset to match addi pair; only float pool label differs |
| 2106 | spmario_snd.c | spsndBGMOff_f_d | medium | 352 | yes | 100 | 2 | 251c609 | m2c draft plus overlay struct at 0x10; only pool labels differed on build 2 |
| 2107 | spmario_snd.c | func_8023cc9c | medium | 384 | yes | 100 | 1 | 1b63b4d | fade-in twin of spsndBGMOff_f_d using SpsndBgmOff; matched first build |
| 2108 | spmario_snd.c | func_802380b8 | medium | 404 | incomplete | 97.57 | 6 | wip/func_802380b8 1344b58 | file-static bss objects (moved decls up) give right structure and no offset folding; left: register order of base/str/archive and memSize/strmSize |
| 2109 | spmario_snd.c | func_8023cab4 | medium | 476 | yes | 100 | 2 | b57bc7e | same shape as spsndBGMOff_f_d; zero-fade branch needs literal -0x6400 store |
| 2110 | spmario_snd.c | func_802388f4 | medium | 528 | functionally complete | 99.73 | 4 | wip/func_802388f4 254017c | only r27/r28 swap (counter vs entry); volatile read of sfx->entry stopped loop hoisting |
| 2111 | spmario_snd.c | spsndInit | large | 664 | incomplete | 99.85 | 8 | wip/spsndInit a577658 | bss objects defined locally gives pooled base; param init register order (r0/r4) unresolved |
| 2112 | spmario_snd.c | spsndENVMain | large | 836 | incomplete | 94.26 | 8 | wip/spsndENVMain da8794d | logic complete; original addresses sfx/env/work from one anchor lbl_80532d10 (ours separate externs), register order and a clrlwi differ; dont_inline on func_8023d2b8 |
| 2113 | spmario_snd.c | spsndENVOn_f_d | large | 1072 | incomplete | 97.17 | 8 | wip/spsndENVOn_f_d e59b2a1 | overlay struct on lbl_80532d10 and inline name search got most; left: base+0xce0 not hoisted into r17 and one slot-search first load |
| 2114 | spmario_snd.c | spsndBGMOn_f_d | large | 1124 | incomplete | 95.96 | 8 | wip/spsndBGMOn_f_d 16eb2e2 | static bss pooling (statics moved above function, work split out) gave the base register; left: register order of type/fade/p; last goto/slot edits made after cap, unbuilt before finish |
| 2115 | spmario_snd.c | func_80237bd0 | large | 1256 | incomplete | 97.72 | 8 | wip/func_80237bd0 2938148 | only diff left: findName inline loop is rotated (needs while(true) with break at top, as in main loop) and p/name registers r26/r27 swapped; switch needed an empty case 3 |
| 2116 | spmario_snd.c | func_80238b04 | large | 1484 | incomplete | 95.83 | 8 | wip/func_80238b04 9d8bb8e | logic complete, same line count; remaining: FPR scheduling in listener midpoint/width block and cascading registers |
| 2117 | lightdrv.c | _sort | tiny | 48 | yes | 100 | 2 | 791fbc0 | one failed build for missing prototype |
| 2118 | lightdrv.c | lightGetPaper | tiny | 56 | yes | 100 | 2 | f8656f1 | call before pointer init |
| 2119 | lightdrv.c | lightReInit | tiny | 24 | yes | 100 | 1 | 0beaa82 | work struct {num, entries} |
| 2120 | lightdrv.c | lightCheckCharaLight | small | 68 | yes | 100 | 1 | fc820d3 | simple for loop over entries |
| 2121 | lightdrv.c | lightGetAmbient | small | 68 | yes | 100 | 1 | 3b88a48 | simple loop; header return type fixed |
| 2122 | lightdrv.c | lightGetCharaAmbient | small | 68 | yes | 100 | 1 | 26209b0 | simple loop |
| 2123 | lightdrv.c | lightNameToPtr | medium | 144 | yes | 100 | 3 | 4ac9b00 | register order: declare num before entries pointer, assign entries first |
| 2124 | lightdrv.c | lightInit | medium | 436 | incomplete | 97.94 | 6 | wip/lightInit 2f2f4a8 | straight field stores to static LightEntry; Vec3 locals after strcpy; only argument setup order (addi r3/r4/sth) and pool labels differ |
| 2125 | lightdrv.c | lightGetNearObj | large | 676 | functionally complete | 99.08 | 5 | wip/lightGetNearObj 40795f3 | register swaps only: sort-pointer vs index in both fill loops and in the output loop; wp local needed for r7 reuse |
| 2126 | lightdrv.c | lightEntry | large | 816 | incomplete | 90.45 | 7 | wip/lightEntry d6afeeb | gave up at 7/8: saved-register allocation (savegpr_18 vs 19) not matched; attn table copy needs a 3-step loop; dummy static puts PAPER/PAPERI first in string pool |
| 2127 | offscreen.c | func_800352b4 | tiny | 24 | yes | 100 | 1 | c6b1a21 | entry pointer plus 4; header signature fixed |
| 2128 | offscreen.c | offscreenReset | tiny | 24 | yes | 100 | 1 | f270b98 | memset of entries array |
| 2129 | offscreen.c | func_800350a0 | small | 92 | yes | 100 | 1 | 22fce54 | flags word at entry start, four u16 outputs |
| 2130 | offscreen.c | func_800350fc | small | 112 | yes | 100 | 3 | 3a2fa89 | re-read flags through pointer instead of local to get add+lwzx |
| 2131 | offscreen.c | func_80035478 | small | 96 | yes | 100 | 1 | d498d2e | flag check then u16 range compare, four u16 outputs |
| 2132 | offscreen.c | offscreenMain | medium | 136 | yes | 100 | 3 | fad84df | m2c draft; caching count in a local gave the ctr loop |
| 2133 | offscreen.c | func_8003521c | medium | 152 | yes | 100 | 2 | a419a73 | declaring i = 0 first fixed register numbering; header signature s32(const char *) |
| 2134 | offscreen.c | offscreenNameToId | medium | 176 | functionally complete | 99.95 | 3 | wip/offscreenNameToId f627e33 | only string-pool offsets differ (earlier assert strings belong to undecompiled offscreenEntry) |
| 2135 | offscreen.c | func_800353c4 | medium | 180 | yes | 100 | 3 | 1e232a1 | assert strings referenced via lbl_803245c8 pool base so offsets match; needed spm/system.h |
| 2136 | offscreen.c | func_800352cc | medium | 248 | yes | 100 | 2 | acc91b4 | linear name search then __assert2 with marioGetPtr fields; gave header a real signature |
| 2137 | offscreen.c | func_800354d8 | medium | 252 | yes | 100 | 3 | 43caa40 | same lookup as func_800352cc; declaring count before i fixed register swap |
| 2138 | offscreen.c | offscreenDisp | medium | 340 | yes | 100 | 2 | 9a1c10d | typed entry overlay, u16 width/height; header signature fixed to DispCallback, unknown GX calls via casts |
| 2139 | offscreen.c | offscreenEntry | medium | 396 | functionally complete | 98.89 | 4 | wip/offscreenEntry 6ced1f2 | second free-slot loop j/entry registers swapped (r29/r30); header signature set to s32(const char*) |
| 2140 | offscreen.c | offscreenAddBoundingBox | medium | 408 | yes | 100 | 2 | 3f4c4e1 | bool-flag assert, u16 casts on parity rounding; only wp symbol name differs in diff |
| 2141 | dispdrv.c | _sort | tiny | 48 | yes | 100 | 3 | d6ea0b7 | unused static is stripped, so non-static until dispSort references it |
| 2142 | dispdrv.c | dispGetCurWork | tiny | 8 | yes | 100 | 1 | 5f00b10 | trivial getter |
| 2143 | dispdrv.c | dispReInit | tiny | 16 | yes | 100 | 1 | bfca12f | trivial |
| 2144 | dispdrv.c | dispSort | tiny | 24 | yes | 100 | 2 | 5f7eef3 | tail call to qqsort; _sort static again |
| 2145 | dispdrv.c | func_8005b52c | tiny | 8 | yes | 100 | 1 | 1d75456 | returns last callback; header return type |
| 2146 | dispdrv.c | func_8005bed8 | tiny | 48 | yes | 100 | 1 | 50493f7 | call then clear byte at 0xe9 |
| 2147 | dispdrv.c | func_8005bf5c | tiny | 44 | yes | 100 | 2 | 80a46dc | overlay struct for lbl_805ae7e4 |
| 2148 | dispdrv.c | dispSetCurScissor | small | 84 | yes | 100 | 1 | 5224d3f | assert strings referenced via extern rodata lbl_80327220 |
| 2149 | dispdrv.c | dispSetScissor | small | 124 | yes | 100 | 1 | ae32bdf | straightforward; assert strings via extern lbl_80327220 |
| 2150 | dispdrv.c | func_8005bf08 | small | 84 | incomplete | 89.29 | 4 | wip/func_8005bf08 c92715a | zero loaded before the field compare; register allocation differs |
| 2151 | dispdrv.c | dispCalcZ | medium | 184 | yes | 100 | 3 | 0044990 | compound assignments (half *= 0.5f, z *= -1.0f) fixed fmuls operand order |
| 2152 | dispdrv.c | func_8005b534 | medium | 216 | yes | 100 | 2 | 6772ab0 | plain 0.0f == row checks with if/else; needed prototype |
| 2153 | dispdrv.c | dispEntry | medium | 388 | yes | 100 | 4 | 80f8650 | no extsb: renderMode is s32 in definition (header name renamed via define); fp_contract off; (f32)__fabs for frsp |
| 2154 | dispdrv.c | func_8005bd04 | medium | 468 | incomplete | 89.87 | 6 | wip/func_8005bd04 296b698 | colour init needs dead stack copies of two RGBA constants that MWCC elides; rest matches apart from registers |
| 2155 | dispdrv.c | func_8005b60c | large | 1784 | incomplete | 99.22 | 8 | wip/func_8005b60c b2d1a1d | switch over 6 tex matrix types; case 5 stack order fixed with inline pos/target helpers; left: one scheduling spot there, registers/pool labels |
| 2156 | envdrv.c | envInit | tiny | 16 | yes | 100 | 1 | ba82f4c | memset tail call |
| 2157 | envdrv.c | envReInit | tiny | 16 | yes | 100 | 1 | a5a8241 | memset tail call |
| 2158 | envdrv.c | func_80064004 | tiny | 16 | yes | 100 | 1 | adf146a | flag bit extract |
| 2159 | envdrv.c | func_800646b8 | tiny | 32 | yes | 100 | 1 | 9e449b5 | store and flag set |
| 2160 | envdrv.c | func_80064a58 | tiny | 4 | yes | 100 | 2 | 0c97633 | added missing prototype |
| 2161 | envdrv.c | func_80064a5c | tiny | 12 | yes | 100 | 1 | 45949e7 | byte store to work struct |
| 2162 | envdrv.c | func_80064af8 | small | 96 | yes | 100 | 2 | cf6cb3a | added SmartAllocation fields at 0xe0/0xe4 to EnvWork; straightforward |
| 2163 | envdrv.c | func_80064a68 | medium | 144 | functionally complete | 99.44 | 3 | wip/func_80064a68 678631f | u32 shift into u16 locals before the branch; remaining: store/li scheduling after first smartAlloc |
| 2164 | envdrv.c | func_80063f20 | medium | 228 | yes | 100 | 4 | 8a646c5 | capture work struct at 0x88 with OSTime; (u16)((u32)x >> 1) gives extrwi |
| 2165 | envdrv.c | envCapture2 | medium | 316 | yes | 100 | 1 | 82f237e | GX copy calls via function-pointer casts; matched first build |
| 2166 | envdrv.c | envCapture | medium | 496 | yes | 100 | 2 | b7caa8d | register order fixed by declaring fbHeight before fbWidth |
| 2167 | envdrv.c | envMain | large | 760 | functionally complete | 98.61 | 5 | wip/envMain 44c74f3 | x/32.0f division, j/4 and j%4 as inner-loop locals; only saved register numbering differs |
| 2168 | envdrv.c | func_800646d8 | large | 896 | functionally complete | 99.87 | 4 | wip/func_800646d8 52a9ee9 | good-enough: only register numbering in final increments; GXColor via two u32 locals fixed stack order; header now takes a void * param |
| 2169 | envdrv.c | func_80063aa4 | large | 1148 | incomplete | 99.98 | 8 | wip/func_80063aa4 b6a5c39 | all code matches except two stack slots swapped (if-branch GXColor 0xc vs its by-value copy 0x10); try makeColor() return into color in the if branch with setKColor0 helper kept in else |
| 2170 | envdrv.c | func_80064014 | large | 1700 | incomplete | 98.24 | 7 | wip/func_80064014 b670850 | gave up at 7/8: all 432 lines align; remaining diffs are saved GPR/FPR numbering and constant hoist order in the 32x32 texture loop |
| 2171 | fadedrv.c | fadeMain | huge | 2272 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2172 | fadedrv.c | fadeIsFinish | tiny | 44 | yes | 100 | 1 | 46d0951 | early return for -1 |
| 2173 | fadedrv.c | fadeSetMapChangeTransition | tiny | 20 | yes | 100 | 1 | 3c52c6d | plain stores |
| 2174 | fadedrv.c | func_80066558 | tiny | 20 | yes | 100 | 2 | 5cf7299 | local FadeWork pointer avoids reloading wp |
| 2175 | fadedrv.c | func_80067824 | tiny | 24 | yes | 100 | 1 | 611679f | flag bit test |
| 2176 | fadedrv.c | func_800679d0 | tiny | 8 | yes | 100 | 1 | 385cad2 | sbss store |
| 2177 | fadedrv.c | fadeGetFadeInLength | tiny | 12 | yes | 100 | 1 | 4d328b4 | trivial getter |
| 2178 | fadedrv.c | fadeGetFadeOutLength | tiny | 12 | yes | 100 | 1 | b3125cf | trivial getter |
| 2179 | fadedrv.c | fadeGetMapChangeInTransition | tiny | 12 | yes | 100 | 1 | 0485c57 | trivial getter |
| 2180 | fadedrv.c | fadeGetMapChangeOutTransition | tiny | 12 | yes | 100 | 1 | 3dd609d | trivial getter |
| 2181 | fadedrv.c | fadeSetTransitionLengths | tiny | 20 | yes | 100 | 1 | 1189c45 | trivial setter |
| 2182 | fadedrv.c | func_8006783c | medium | 148 | yes | 100 | 1 | f179da9 | matched first build; typed signature s32 id, cast func_80077188 |
| 2183 | fadedrv.c | func_80067928 | medium | 168 | yes | 100 | 2 | 8d94687 | callback returns s32; string referenced as pool label + 0x18a (an2) since earlier strings not yet decompiled |
| 2184 | fadedrv.c | func_800679d8 | medium | 224 | yes | 100 | 1 | 10ea16d | loop calling inlined func_8006783c; matched first build |
| 2185 | fadedrv.c | func_80067588 | medium | 624 | yes | 100 | 1 | aaff210 | m2c draft plus inline GXPosition3f32 and local GXColor initialisers matched first build |
| 2186 | fadedrv.c | func_80066e4c | large | 1852 | yes | 100 | 8 | d0579d8 | no m2c draft (jumptable); fixed assert arg via u32 pointer, sdata section attr, /2.0f, repeated progress access |
| 2187 | fadedrv.c | fadeEntry | large | 2040 | incomplete | 99.58 | 8 | wip/fadeEntry 6c33d01 | jump-table switches matched; only case 1-8 differs: original keeps wp->entries base in r3 for entries[1]/[0]/[2], ours folds offsets |
| 2188 | imgdrv.c | func_80075b40 | huge | 2060 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2189 | imgdrv.c | func_80075530 | tiny | 36 | yes | 100 | 2 | 2fbbfe2 | tan wrapper; explicit f32 cast |
| 2190 | imgdrv.c | func_80077178 | tiny | 16 | yes | 100 | 1 | 1050a65 | flag set |
| 2191 | imgdrv.c | func_8007711c | small | 92 | yes | 100 | 1 | 5a47e09 | matched first build; 0x44-stride sub-entry struct, smartFree tail call |
| 2192 | imgdrv.c | func_8007706c | medium | 176 | yes | 100 | 1 | 995b24f | matched first build; local overlay for type/name, own __assert2 prototype (no NORETURN) |
| 2193 | imgdrv.c | func_80076abc | medium | 180 | yes | 100 | 2 | 0cfd565 | declaration order count before entry pointer |
| 2194 | imgdrv.c | func_80077188 | medium | 184 | yes | 100 | 1 | e2b1105 | loop calls func_8007711c which auto-inlines; matched first build |
| 2195 | imgdrv.c | func_80076bb4 | medium | 216 | yes | 100 | 2 | f1050a2 | inlined sub-entry free loop; declaration order j,e,i,count,entry fixed registers |
| 2196 | imgdrv.c | func_80076620 | medium | 304 | yes | 100 | 3 | 82fd2ab | straightforward; real prototype in imgdrv.h, local sysWaitDrawSync decl (system.h clashes with file's __assert2) |
| 2197 | imgdrv.c | imgMain | medium | 460 | yes | 100 | 1 | 057d9cb | for-loop with break over 3 sub-entries; label/pool-only diffs on first build |
| 2198 | imgdrv.c | func_8007508c | medium | 516 | yes | 100 | 2 | 40d830b | matched on first compile after adding header prototype and overlay structs |
| 2199 | imgdrv.c | func_80076c8c | medium | 532 | yes | 100 | 3 | ad3a159 | local declaration order (id, newEntry, count, i, entry) fixed registers; only label names differ |
| 2200 | imgdrv.c | func_80075290 | large | 672 | yes | 100 | 3 | 9968dde | tan wrapper inline fixed shape; FPR numbering of z/w/bottom/left and pool labels remained; last edit (decl order) not diffed |
| 2201 | imgdrv.c | func_8007634c | large | 724 | yes | 100 | 3 | 94cacc8 | switch with case 0 return; local GXColor/Vec3 initialisers; header signature set |
| 2202 | imgdrv.c | func_80076750 | large | 876 | yes | 100 | 5 | 4ac25da | dont_inline around func_80076620 keeps the call; GXTexObj copied via u32[8] struct |
| 2203 | imgdrv.c | func_80077240 | large | 1056 | incomplete | 99.95 | 8 | wip/func_80077240 7088803 | only diff: evaluation order of the two sub[].0x10 != -1 flag args to animSetPaperTexObj (original loads sub1 first) |
| 2204 | imgdrv.c | func_80075554 | large | 1516 | incomplete | 99.88 | 8 | wip/func_80075554 eea0966 | only diff besides labels: load order of the two offscreenId != -1 args (sub1 loaded first in original) |
| 2205 | icondrv.c | iconGX | huge | 3344 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2206 | icondrv.c | iconDispGx | tiny | 8 | yes | 100 | 1 | 6efab85 | thin wrapper from m2c draft |
| 2207 | icondrv.c | iconReInit | tiny | 24 | yes | 100 | 1 | e5670fd | memset of entries; only wp label name differs |
| 2208 | icondrv.c | func_80074f80 | small | 104 | yes | 100 | 1 | f15ddb3 | header prototype takes name |
| 2209 | icondrv.c | iconGetTexObj2 | small | 84 | yes | 100 | 1 | 79a1f8e | cast GXInitTexObjWrapMode call |
| 2210 | icondrv.c | iconInit | small | 84 | yes | 100 | 2 | ab21879 | only static symbol name differs |
| 2211 | icondrv.c | iconSetAlpha | medium | 132 | yes | 100 | 3 | 4477d57 | inline name lookup helper with cached num; declare num, entry, i for register order |
| 2212 | icondrv.c | iconFlagOff | medium | 140 | yes | 100 | 1 | 87916d5 | matched first build using the existing iconFindEntry inline (moved above) |
| 2213 | icondrv.c | iconFlagOn | medium | 140 | yes | 100 | 1 | 233ac7d | reused iconFindEntry inline like iconFlagOff |
| 2214 | icondrv.c | iconDelete | medium | 148 | yes | 100 | 1 | 70f7b3a | matched first build; same find loop as iconFlagOff, clearing flag 1 |
| 2215 | icondrv.c | func_80074fe8 | medium | 164 | functionally complete | 99.95 | 2 | wip/func_80074fe8 b08b433 | gave up at 2/6: declare i before entry pointer fixed registers; functionally complete, only string-pool offsets differ (undecompiled earlier functions) |
| 2216 | icondrv.c | iconSetScale | medium | 164 | yes | 100 | 1 | f692b45 | reused iconFindEntry inline, matched first build |
| 2217 | icondrv.c | iconDisp | medium | 196 | yes | 100 | 3 | c6e2789 | header cameraId s8 changed to s32 to remove extsb |
| 2218 | icondrv.c | iconGetWidthHight | medium | 232 | yes | 100 | 2 | 1245bbe | own s32-id copy of the bin-entry inline, (u16) cast only at the index |
| 2219 | icondrv.c | func_80072da0 | medium | 264 | yes | 100 | 2 | 51c9184 | iconDisp body plus offscreen bounding box; header void * param kept |
| 2220 | icondrv.c | iconGetTexObj | medium | 400 | incomplete | 88.23 | 6 | wip/iconGetTexObj 8f2567c | inline bin lookup reloads wp (forced with volatile cast); volatile stageCount stops loop unroll; register numbering still differs |
| 2221 | icondrv.c | iconDispGxCol | medium | 624 | yes | 100 | 5 | f9380a4 | IconEntry pointer local gave the saved r31; helper iconGetBinEntryInt moved above |
| 2222 | icondrv.c | iconDispGx2 | large | 652 | yes | 100 | 1 | 5506a5d | copy of iconDispGxCol body with local white GXColor; first build |
| 2223 | icondrv.c | iconEntry | large | 668 | incomplete | 99.58 | 8 | wip/iconEntry f01db2e | first duplicate-name search is a static inline; saved-register order depends on its local declaration order |
| 2224 | icondrv.c | iconEntry2D | large | 668 | incomplete | 99.82 | 8 | wip/iconEntry2D 00ce4f8 | only first search loop register numbering differs (work/num swapped r31/r28); written in body, inline helper was worse |
| 2225 | icondrv.c | iconDispGxAlpha | large | 776 | yes | 100 | 5 | 5a38d11 | like iconDispGxCol plus matrix setup; declaring s32 i before total fixed registers |
| 2226 | icondrv.c | iconNumberDispGx | large | 1324 | incomplete | 92.48 | 8 | wip/iconNumberDispGx c0690d5 | full body, right length (354 lines); returns s32 x offset (header changed from void), leftover is saved-register allocation |
| 2227 | eff_zunbaba.c | func_80093408 | medium | 280 | yes | 100 | 3 | 0bf9768 | only pool label names differ; needed own prototype and unqualified header names |
| 2228 | eff_zunbaba.c | func_800930d4 | medium | 300 | incomplete | 94.40 | 6 | wip/func_800930d4 66d4832 | only diff: flags /= 2 scheduling/register (orig lhz into r6 amid call arg setup, ours r3 before it); statement-order, inline and prototype variants did not change it |
| 2229 | eff_zunbaba.c | func_80093200 | medium | 520 | yes | 100 | 3 | 186cddd | only pool labels differ; Vec3 locals declared at function top fixed stack layout |
| 2230 | eff_spm_use.c | func_8009365c | medium | 172 | yes | 100 | 3 | 51b9fff | two Vec3 locals copied memberwise (tmp then pos); callback takes s32 cameraId |
| 2231 | eff_spm_use.c | func_80093520 | medium | 316 | yes | 100 | 3 | f7a7d29 | string literals pooled; matched on first successful compile |
| 2232 | eff_spm_use.c | func_80093708 | large | 728 | yes | 100 | 6 | 6c27c3c | grey from static const GXColor, colour pair as static const array; colours passed by value |
| 2233 | eff_cheri_shell.c | func_802554ec | tiny | 12 | yes | 100 | 2 | cfd70db | tail call, userWork+0x58 |
| 2234 | eff_cheri_shell.c | func_802554f8 | tiny | 16 | yes | 100 | 1 | d182f27 | userWork+0x24 store |
| 2235 | eff_cheri_shell.c | func_802556f0 | medium | 328 | yes | 100 | 1 | a9affb1 | m2c draft with work struct matched first build; only pool labels differ |
| 2236 | eff_cheri_shell.c | func_80255334 | medium | 440 | yes | 100 | 1 | 66c94f0 | first build; string literals and ternary names, anim struct array |
| 2237 | eff_cheri_shell.c | func_80255508 | medium | 488 | yes | 100 | 4 | aa2b0ca | stack layout: pos2 declared before initialised pos, member copy |
| 2238 | eff_map_bubble.c | func_80096714 | tiny | 12 | functionally complete | 98.33 | 3 | wip/func_80096714 ad55a7b | 2 builds lost to compile errors; remaining diff: original loads from r4, so pointer is the second argument (add an unused first parameter) |
| 2239 | eff_map_bubble.c | func_80096b64 | medium | 524 | yes | 100 | 2 | d568479 | GXColor by value, two initialised white GXColor locals after the loop; only pool labels differed |
| 2240 | eff_map_bubble.c | func_80096948 | medium | 540 | functionally complete | 99.63 | 4 | wip/func_80096948 ef7e749 | near: only f0/f1 swap in the three scale <= 0 compares (local zero); Vec3 pair order and (f32)(f64) copy fixed frame; functionally complete |
| 2241 | eff_map_bubble.c | func_80096720 | medium | 552 | yes | 100 | 4 | 5ced826 | local stack order reversed for hit outputs; ternary for groundY |
| 2242 | eff_map_water.c | func_80094810 | medium | 228 | yes | 100 | 3 | deaa3e5 | stack locals declared in reverse address order; header funcs cast; only pool labels differ |
| 2243 | eff_map_water.c | func_800948f4 | medium | 232 | yes | 100 | 6 | 1f47657 | two member-wise Vec3 copies; isMaMap result stored before render mode; dispEntry cast to s32 mode |
| 2244 | eff_map_water.c | func_8009461c | medium | 500 | yes | 100 | 2 | 8367520 | m2c draft; string literals for map_water names; only string-base label differs |
| 2245 | eff_map_water.c | func_800949dc | large | 1128 | yes | 100 | 2 | 41d9306 | GXColor by-value args; merged byte symbols lbl_805ae880/884 into 4-byte objects in symbols.txt |
| 2246 | eff_score.c | func_800d1a54 | medium | 556 | yes | 100 | 3 | 60da1b1 | m2c draft with struct overlay; matched on first successful compile, only pool labels differ |
| 2247 | eff_score.c | func_800d17c8 | large | 652 | functionally complete | 99.14 | 4 | wip/func_800d17c8 772a343 | first compile near-exact; only float register numbering in second loop differs |
| 2248 | eff_score.c | func_800d1c80 | large | 1224 | yes | 100 | 4 | 357a7cc | byte-wise GXColor copies from initialised locals; GXColor by-value cast for GXSetChanMatColor; size/2.0f for fmuls operand order |
| 2249 | eff_spm_get.c | func_800941a4 | tiny | 12 | yes | 100 | 2 | ef5ef9b | userWork+0x2c setter; needed a prototype |
| 2250 | eff_spm_get.c | func_800941b0 | medium | 196 | yes | 100 | 3 | 4de5675 | two Vec3 locals copied member by member, found with variants |
| 2251 | eff_spm_get.c | func_80093b28 | medium | 268 | yes | 100 | 1 | 0aa405d | matched first build; switch for cameraId, Vec3 double copy like sibling |
| 2252 | eff_spm_get.c | func_800939e0 | medium | 328 | yes | 100 | 1 | 5e9e68c | matched first build: string literals pooled, work struct extended |
| 2253 | eff_spm_get.c | func_80094020 | medium | 388 | incomplete | 97.16 | 3 | wip/func_80094020 ec7c420 | register numbering only (entry/work/pointer saved regs); 2 builds lost to s16 cast errors |
| 2254 | eff_spm_get.c | func_80094274 | large | 936 | incomplete | 92.45 | 8 | wip/func_80094274 eb9fcc3 | loop1 keeps pair pointer (add r27,r29,r30) in original, ours strength-reduces it; byte color symbols lbl_805b02e4..e7 emitted as e4+n |
| 2255 | eff_spm_get.c | func_80093c34 | large | 1004 | incomplete | 84.60 | 8 | wip/func_80093c34 72c1ed3 | gray GXColor temporaries via inline getter: frame 8 bytes short, final gray stored late |
| 2256 | extdrv.c | compare | tiny | 40 | yes | 100 | 2 | 1ff2066 | float compare, -(a<b) |
| 2257 | extdrv.c | extGetPosePtr | tiny | 12 | yes | 100 | 2 | bf57561 | getter; header return type |
| 2258 | extdrv.c | extInit | tiny | 24 | yes | 100 | 1 | 5466b67 | work struct pointer |
| 2259 | extdrv.c | extLoadTextureExit | tiny | 4 | yes | 100 | 1 | e0554f1 | tail call |
| 2260 | extdrv.c | func_80065848 | tiny | 12 | yes | 100 | 1 | 508a0f2 | getter |
| 2261 | extdrv.c | extLoadRenderMode | small | 96 | yes | 100 | 1 | 84142cd | straight GX calls, matched first build |
| 2262 | extdrv.c | extLoadVertex | medium | 152 | yes | 100 | 1 | 62bfb4f | straightforward GX setup; added ExtWork fields at 0x14 and 0x20 |
| 2263 | extdrv.c | extReset | medium | 212 | yes | 100 | 2 | a083d0d | free-if-nonnull chain; added ExtWork fields; __memFree is not namespaced here |
| 2264 | extdrv.c | extDraw | medium | 236 | yes | 100 | 1 | 3a81578 | matched first build; local struct overlay for ext work |
| 2265 | extdrv.c | extLoadTev | medium | 276 | yes | 100 | 1 | 8f246ee | white GXColor initialised local; matched first build |
| 2266 | extdrv.c | extLoadTexture | medium | 296 | incomplete | 93.22 | 3 | wip/extLoadTexture 2042906 | gave up at 3/6: registers fixed by decl order; only string pool base differs (earlier pool strings belong to undecompiled extEntry/extMakeTexture) |
| 2267 | extdrv.c | extMakeTexture | large | 928 | yes | 100 | 8 | 8d0d813 | indices i*12 then n++, local v=i*4 for FIFO; strings via lbl_80328120 offsets; second assert passes lbl_805ae7b0 as vararg |
| 2268 | extdrv.c | extEntry | large | 1032 | yes | 100 | 5 | a594425 | signed id for sort index, 4-byte sdata extern for lbl_805adfa4, param used directly (not cast local) fixed registers |
| 2269 | extdrv.c | extMain | large | 1064 | yes | 100 | 6 | 8514467 | inline cam-angle and revise helpers; sin table lookup, sin local before cos fixed load order |
| 2270 | bgdrv.c | func_8004ec64 | huge | 2264 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2271 | bgdrv.c | bgInit | tiny | 56 | yes | 100 | 1 | 0c41fc9 | memset work then id -1 |
| 2272 | bgdrv.c | func_8004e0d4 | tiny | 56 | yes | 100 | 1 | 68bcedf | same body as bgInit |
| 2273 | bgdrv.c | func_8004e710 | tiny | 40 | yes | 100 | 2 | e703c6b | local work pointer avoids reloads |
| 2274 | bgdrv.c | func_8004e77c | tiny | 20 | yes | 100 | 2 | ee414d3 | plain or into u16 flags |
| 2275 | bgdrv.c | func_8004e790 | tiny | 20 | yes | 100 | 1 | b7ecd10 | andc on u16 flags |
| 2276 | bgdrv.c | func_8004e7a4 | tiny | 28 | yes | 100 | 1 | b96d875 | clear bit in flags8 |
| 2277 | bgdrv.c | func_8004e7c0 | tiny | 28 | yes | 100 | 1 | c6663ee | set bit in flags8 |
| 2278 | bgdrv.c | func_8004f5c8 | tiny | 40 | yes | 100 | 2 | d129b32 | store offscreenNameToId result |
| 2279 | bgdrv.c | func_8004e738 | small | 68 | yes | 100 | 2 | 12e7772 | gave real signature in bgdrv.h; entry array stride 0x18 |
| 2280 | bgdrv.c | func_8004f5f0 | small | 100 | incomplete | 94.52 | 1 | wip/func_8004f5f0 408d668 | gave up at 1/4: only string-pool offset: strings of undecompiled earlier functions (0x18 bytes) missing; rematch after bgMain etc. |
| 2281 | bgdrv.c | func_8004f53c | medium | 140 | yes | 100 | 2 | 4c99adb | draft matched; replaced UNKNOWN_FUNCTION prototypes with (s32, s32) in bgdrv.h |
| 2282 | bgdrv.c | func_8004e608 | medium | 264 | functionally complete | 99.02 | 3 | wip/func_8004e608 6f61c2f | recursive self-inlining source works; only saved-register numbering of bit/image/offset left |
| 2283 | bgdrv.c | func_8004e4b0 | medium | 344 | incomplete | 96.16 | 6 | wip/func_8004e4b0 9df894e | same length, mostly register numbering in colour/rect copy; union for zeroed rect, GXColor locals copied bytewise |
| 2284 | bgdrv.c | func_8004e10c | large | 932 | incomplete | 97.34 | 8 | wip/func_8004e10c c5d485c | structure and size match (239 lines); register allocation differs in the colour/rect blocks (wp/zero/colour regs); header signature added |
| 2285 | bgdrv.c | bgMain | large | 1160 | incomplete | 99.19 | 8 | wip/bgMain c916243 | functionally complete; one extra saved register (string pool base hi not coalesced, likely because func_8004e10c's earlier string is missing); retry after that function is decompiled |
| 2286 | eff_pure_heart.c | func_80095cf0 | huge | 2596 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2287 | eff_pure_heart.c | func_80095244 | tiny | 20 | yes | 100 | 1 | f2ceca3 | position setter |
| 2288 | eff_pure_heart.c | func_80095258 | tiny | 32 | yes | 100 | 1 | 85fd4c1 | position getter |
| 2289 | eff_pure_heart.c | func_80095278 | tiny | 16 | yes | 100 | 1 | 0d6def2 | simple getter |
| 2290 | eff_pure_heart.c | func_800952d8 | tiny | 12 | yes | 100 | 2 | 1399e94 | simple setter; needed prototype |
| 2291 | eff_pure_heart.c | func_800952e4 | tiny | 24 | yes | 100 | 1 | afbcbd7 | simple setter |
| 2292 | eff_pure_heart.c | func_800952fc | tiny | 16 | yes | 100 | 1 | 247c3ea | chained assignment |
| 2293 | eff_pure_heart.c | func_8009530c | tiny | 12 | yes | 100 | 1 | fbab47e | simple setter |
| 2294 | eff_pure_heart.c | func_800953a8 | tiny | 12 | yes | 100 | 1 | a2c9d5e | simple setter |
| 2295 | eff_pure_heart.c | func_800953b4 | tiny | 12 | yes | 100 | 1 | 29a1f3b | simple setter |
| 2296 | eff_pure_heart.c | func_800953c0 | tiny | 32 | yes | 100 | 1 | 371d8e4 | ternary |
| 2297 | eff_pure_heart.c | func_80095288 | small | 80 | yes | 100 | 2 | 6ee0901 | two separate u32/255.0f divisions |
| 2298 | eff_pure_heart.c | func_800953e0 | small | 100 | yes | 100 | 1 | d66b4c4 | matched first try; chained 0.0f assignment |
| 2299 | eff_pure_heart.c | func_80095318 | medium | 144 | yes | 100 | 1 | 6a89a4b | Straightforward from m2c draft; first build had only label differences |
| 2300 | eff_pure_heart.c | func_80095444 | medium | 292 | yes | 100 | 3 | 10e4bb2 | switch with jump table; case 5 returns early, cases 3 and 2/4 written separately |
| 2301 | eff_pure_heart.c | func_80094e44 | large | 1024 | functionally complete | 99.80 | 4 | wip/func_80094e44 1ab0ac9 | functionally complete: only fmuls operand order (4) and labels differ |
| 2302 | eff_pure_heart.c | func_80095568 | large | 1928 | yes | 100 | 4 | a951073 | jumptable switch; Vec3 pos2 initialiser plus (f32)(f64) copy fixed frame; local radius var fixed fmuls order |
| 2303 | eff_spm_recovery.c | func_80091788 | tiny | 12 | yes | 100 | 2 | a746f38 | tail call via cast |
| 2304 | eff_spm_recovery.c | func_80091794 | tiny | 12 | yes | 100 | 1 | 5da7da2 | tail call via cast |
| 2305 | eff_spm_recovery.c | func_800928f8 | medium | 156 | yes | 100 | 2 | 6eaa8de | straightforward; Mtx34 declaration order fixed stack slots |
| 2306 | eff_spm_recovery.c | func_80092994 | medium | 304 | yes | 100 | 2 | cf0f1d5 | matched from m2c draft; work struct, three Mtx34 locals; only pool labels differ |
| 2307 | eff_spm_recovery.c | func_80091654 | medium | 308 | yes | 100 | 1 | 5328b63 | Vec3 local init with (f32)(f64) store; first build matched |
| 2308 | eff_spm_recovery.c | func_800921cc | medium | 376 | yes | 100 | 1 | f79a46d | cast func_80061eb8 signature; pos copy via initialised Vec3 temp and (f32)(f64) |
| 2309 | eff_spm_recovery.c | func_80092c88 | medium | 384 | yes | 100 | 1 | 1a0bf15 | matched first build: digit array struct, same shape as func_80092994 |
| 2310 | eff_spm_recovery.c | func_800917a0 | medium | 396 | yes | 100 | 2 | 6d899ed | by-value 0x1c struct parameter gave the early copy loads |
| 2311 | eff_spm_recovery.c | func_80092344 | medium | 408 | yes | 100 | 1 | 1ff968d | followed sibling func_800921cc; matched first build |
| 2312 | eff_spm_recovery.c | func_800924dc | medium | 408 | yes | 100 | 1 | 952f567 | like func_800921cc; digit array x,y,vx,vy with anim at 0x22c; matched first build |
| 2313 | eff_spm_recovery.c | func_80092ac4 | medium | 452 | yes | 100 | 1 | 199d6ef | matched first build, same shape as func_80092994 |
| 2314 | eff_spm_recovery.c | func_80091be0 | medium | 484 | functionally complete | 99.98 | 3 | wip/func_80091be0 3bb2735 | functionally complete; only string-pool offsets differ ("C"/"B" literals come from not-yet-decompiled func_8009192c) |
| 2315 | eff_spm_recovery.c | func_80092674 | large | 644 | incomplete | 99.08 | 8 | wip/func_80092674 d47b4b8 | only diff: digit-timer loop (5, unrolled) uses r4=work+0x18 base for last 3 in original; loop/pointer/inline forms all give r31 offsets |
| 2316 | eff_spm_recovery.c | func_8009192c | large | 692 | functionally complete | 99.99 | 6 | wip/func_8009192c 0e2dc62 | range as in-loop f32 local avoids folding 0.5*4.5; only string-pool offset of "B" differs ("C" literal not yet in file) |
| 2317 | eff_spm_recovery.c | func_80092e08 | large | 716 | yes | 100 | 1 | 24561d6 | matched first build; star overlay struct, 4 Mtx34 locals |
| 2318 | eff_spm_recovery.c | func_80091dc4 | large | 1032 | incomplete | 94.95 | 8 | wip/func_80091dc4 4c15c1f | code and registers match; only string-pool offsets differ until func_8009192c/func_80091be0 (strings C,B,D,E) are decompiled; icon creation hand-inlined, dead Vec3 inline for stack layout |
| 2319 | effdrv.c | func_800623f8 | huge | 2316 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2320 | effdrv.c | effEntry | tiny | 8 | yes | 100 | 1 | 59c1435 | plain tail call |
| 2321 | effdrv.c | func_800615cc | tiny | 20 | yes | 100 | 1 | c765841 | two out params |
| 2322 | effdrv.c | func_80061a34 | tiny | 16 | incomplete | 97.50 | 3 | wip/func_80061a34 fedac2d | unused first param puts base in r4 |
| 2323 | effdrv.c | func_80063198 | tiny | 12 | yes | 100 | 1 | 512d983 | int setter |
| 2324 | effdrv.c | func_800631a4 | tiny | 8 | yes | 100 | 1 | 54a933c | int getter |
| 2325 | effdrv.c | func_800631ac | tiny | 12 | yes | 100 | 1 | c22b979 | int setter |
| 2326 | effdrv.c | func_800632ec | tiny | 16 | yes | 100 | 1 | 91193ac | two stores |
| 2327 | effdrv.c | func_800632fc | tiny | 12 | yes | 100 | 1 | 504cb9c | int setter |
| 2328 | effdrv.c | func_80063374 | tiny | 40 | yes | 100 | 1 | 45e71e5 | r3 passthrough via cast, header kept for mario_sbr |
| 2329 | effdrv.c | func_800633fc | tiny | 12 | yes | 100 | 1 | c86f5de | work global getter |
| 2330 | effdrv.c | func_80061a44 | tiny | 48 | yes | 100 | 2 | 4e4f6aa | tail call to func_8005bf5c; header prototype changed from UNKNOWN_FUNCTION to s32 |
| 2331 | effdrv.c | effGetTexObj | small | 68 | yes | 100 | 2 | 155d58c | cast id to u32; matched |
| 2332 | effdrv.c | effGetTexObjN64 | small | 68 | yes | 100 | 1 | c069222 | same as effGetTexObj |
| 2333 | effdrv.c | func_80063130 | small | 104 | yes | 100 | 1 | d0a8004 | struct copy; header prototype added |
| 2334 | effdrv.c | func_80063290 | small | 92 | yes | 100 | 2 | 6fbe245 | local Vec3s with (f32)(f64) stores |
| 2335 | effdrv.c | func_8006339c | small | 96 | yes | 100 | 2 | ed3e8a4 | cast offscreenNameToId; assert strings from pool label |
| 2336 | effdrv.c | effDelete | small | 128 | yes | 100 | 1 | 3680151 | straightforward |
| 2337 | effdrv.c | func_800630b8 | small | 120 | yes | 100 | 1 | 82c8b44 | struct copy, early return 0 |
| 2338 | effdrv.c | func_80063308 | small | 108 | yes | 100 | 2 | c7f3162 | static inline validity getter with if/else return |
| 2339 | effdrv.c | effNameToPtr | medium | 152 | yes | 100 | 1 | 5bb065d | for loop with break; matched first build |
| 2340 | effdrv.c | effSoftDelete | medium | 156 | yes | 100 | 1 | 56878a6 | first build; calls effDelete, which MWCC auto-inlines |
| 2341 | effdrv.c | func_80061d78 | medium | 160 | yes | 100 | 2 | 5a8edc4 | reversed local declaration order fixed register numbering |
| 2342 | effdrv.c | func_80061e18 | medium | 160 | yes | 100 | 2 | 9c993a7 | declare entry, i, max; init i in for header; typed prototype in header |
| 2343 | effdrv.c | effInit | medium | 168 | yes | 100 | 1 | d6e1318 | matched first build from m2c draft with EffWork fields; func_8005bd04 takes one pointer arg |
| 2344 | effdrv.c | func_80061c28 | medium | 168 | yes | 100 | 2 | 8ee2220 | table search loop; replaced UNKNOWN_FUNCTION in header with prototype |
| 2345 | effdrv.c | func_80061cd0 | medium | 168 | yes | 100 | 2 | 58512f1 | declaration order entry, i, n set registers |
| 2346 | effdrv.c | effSetName | medium | 180 | yes | 100 | 1 | 83c50c0 | same search loop as effNameToPtr, assert via lbl_80327fd8 offsets; matched first build |
| 2347 | effdrv.c | effAutoRelease | medium | 184 | yes | 100 | 1 | ae09e1c | plain loop calling effDelete (auto-inlined); first build |
| 2348 | effdrv.c | func_800631b8 | medium | 216 | yes | 100 | 5 | 123f3e0 | header signature replaced UNKNOWN_FUNCTION; store order type then unk10, ok/evt set after stores |
| 2349 | effdrv.c | effEntryType | medium | 280 | functionally complete | 98.43 | 3 | wip/effEntryType 2c64e11 | only register numbering differs (count/index/entry); 2 of 3 builds were compile errors |
| 2350 | effdrv.c | func_80062f9c | medium | 284 | yes | 100 | 5 | 402b26e | if-chain on type; static const GXColor white per return gives direct lwz; ternary for npc validity |
| 2351 | effdrv.c | effMain | medium | 388 | yes | 100 | 3 | 30b3556 | nested if with continue for releaseType filter |
| 2352 | effdrv.c | func_80062d04 | large | 664 | yes | 100 | 8 | de05577 | inline joint-mtx helper, real m_Anim/animPoseId fields, const param fixed prologue scheduling |
| 2353 | effdrv.c | func_80061eb8 | large | 1344 | incomplete | 94.68 | 8 | wip/func_80061eb8 3786ae1 | if-chain on type, inline angle/npc-validate helpers; remaining diffs in npc bounds FP scheduling and pool labels; header prototype added |
| 2354 | shadowdrv.c | shadowDepthShadowDrawCountUp | tiny | 20 | yes | 100 | 1 | a17e202 | trivial increment |
| 2355 | shadowdrv.c | shadowGetCharShadowColor | tiny | 12 | yes | 100 | 1 | 3c0eb0e | trivial getter |
| 2356 | shadowdrv.c | shadowGetCharShadowProjTexMtx | tiny | 12 | yes | 100 | 1 | 63d58e7 | trivial getter |
| 2357 | shadowdrv.c | shadowGetCharShadowProjection | tiny | 12 | yes | 100 | 1 | dc4d499 | trivial getter; header return type s32 |
| 2358 | shadowdrv.c | shadowGetDepthShadowDepthMtx | tiny | 12 | yes | 100 | 1 | 120e6fa | trivial getter |
| 2359 | shadowdrv.c | shadowGetDepthShadowProjTexMtx | tiny | 12 | yes | 100 | 1 | d5b94a4 | trivial getter |
| 2360 | shadowdrv.c | shadowGetProjShadowColor | tiny | 12 | yes | 100 | 1 | 0df8574 | trivial getter |
| 2361 | shadowdrv.c | shadowGetProjShadowProjTexMtx | tiny | 12 | yes | 100 | 1 | 4439ecd | trivial getter |
| 2362 | shadowdrv.c | shadowGetRamp16TexObj | tiny | 12 | yes | 100 | 1 | 6e8c80a | trivial getter |
| 2363 | shadowdrv.c | shadowGetRamp8TexObj | tiny | 12 | yes | 100 | 1 | 3cd5b31 | trivial getter |
| 2364 | shadowdrv.c | func_800375e4 | tiny | 24 | yes | 100 | 1 | b1b1afb | entry array at 0x108, stride 0x60 |
| 2365 | shadowdrv.c | func_8003763c | tiny | 32 | yes | 100 | 1 | cd775d0 | three float setters |
| 2366 | shadowdrv.c | func_8003765c | tiny | 28 | yes | 100 | 1 | 2d113d4 | entry field copy |
| 2367 | shadowdrv.c | shadowFlagOff | tiny | 28 | yes | 100 | 1 | 430afbb | u16 flags and-not |
| 2368 | shadowdrv.c | shadowGetDepthShadowConfig | tiny | 28 | yes | 100 | 1 | e855bf0 | config table, stride 0x48 |
| 2369 | shadowdrv.c | shadowGetProjShadowConfig | tiny | 28 | yes | 100 | 1 | 6f212c3 | config table, stride 0x48 |
| 2370 | shadowdrv.c | shadowProjShadowDrawCountUp | tiny | 20 | yes | 100 | 1 | 2d0fdce | simple counter |
| 2371 | shadowdrv.c | shadowSetSize | tiny | 24 | yes | 100 | 1 | cbaacc8 | entry field setter |
| 2372 | shadowdrv.c | shadowSetType | tiny | 24 | yes | 100 | 1 | 074c845 | entry field setter |
| 2373 | shadowdrv.c | shadowSetVolumeDecay | tiny | 28 | yes | 100 | 1 | 6813cd5 | two float setters |
| 2374 | shadowdrv.c | func_800375fc | tiny | 64 | yes | 100 | 1 | c86783f | initialised Vec3 local, (f32)(f64) stores |
| 2375 | shadowdrv.c | shadowGetCharShadowTexObj | tiny | 36 | yes | 100 | 1 | bda633e | flag test then tail call smartTexObj |
| 2376 | shadowdrv.c | shadowGetDepthShadowTexObj | tiny | 36 | yes | 100 | 1 | 9517c29 | same pattern as char variant |
| 2377 | shadowdrv.c | shadowGetProjShadowTexObj | tiny | 36 | yes | 100 | 1 | 4759f4a | same pattern as char variant |
| 2378 | shadowdrv.c | shadowSetCollision | tiny | 52 | yes | 100 | 4 | 78a13b7 | explicit byte offset local to hoist mulli before branch |
| 2379 | shadowdrv.c | shadowGetDepthShadowColor | medium | 148 | incomplete | 94.32 | 3 | wip/shadowGetDepthShadowColor 4c401b4 | register numbering only: divisor constant and zero land in different registers; u8 pointer and GXColor pointer give same code |
| 2380 | shadowdrv.c | _filter | medium | 164 | yes | 100 | 5 | 83ef2be | bool query filter; __fabsf avoids frsp; removed UNKNOWN_FUNCTION(_filter) from shadowdrv.h |
| 2381 | shadowdrv.c | shadowInit | medium | 192 | yes | 100 | 1 | 635430a | two local GXColor {0,0,0,0x40} initialisers give the byte-wise copy |
| 2382 | shadowdrv.c | shadowCharShadowInit | medium | 232 | incomplete | 0 | 2 | wip/shadowCharShadowInit | matches alone, but the compiler inlines it into shadowInit and dont_inline/never_inline all failed; moved to wip |
| 2383 | shadowdrv.c | shadowCharShadowDisp_Polygon | medium | 348 | yes | 100 | 2 | 82169f2 | m2c draft, struct fields added; matched first compile after header fix |
| 2384 | shadowdrv.c | shadowEntry | medium | 364 | incomplete | 88.69 | 6 | wip/shadowEntry b6a30c3 | frame 0x80 vs 0x60, r30/r31 and frsp pattern not reproduced |
| 2385 | shadowdrv.c | shadowEntryMode | medium | 368 | incomplete | 85.18 | 6 | wip/shadowEntryMode 8caff71 | agent stalled after its 6 builds; filed from the saved leftover edits |
| 2386 | shadowdrv.c | cylinder | medium | 424 | incomplete | 99.98 | 6 | wip/cylinder 4eba399 | stack slot for fctiwz differs; cror dead compare reproduced |
| 2387 | shadowdrv.c | shadowMain | medium | 428 | yes | 100 | 1 | a3ca2c2 | pool-label only diff, first build |
| 2388 | shadowdrv.c | polygonInit | medium | 436 | yes | 100 | 1 | 0331e7e | straight GX sequence; only pool label differs |
| 2389 | shadowdrv.c | func_800378c8 | medium | 452 | yes | 100 | 6 | f60e669 | mode idiom is unsigned >2; ortho branch leaves [2][2] zero; only pool labels differ |
| 2390 | shadowdrv.c | shadowCharShadowDisp_Texture | medium | 480 | yes | 100 | 3 | 540a0ca | pool-only diffs; declare z,a,b order |
| 2391 | shadowdrv.c | depthShadowEnd | medium | 492 | incomplete | 94.60 | 6 | wip/depthShadowEnd 34c4b38 | base reg r30 and addi-hoisted viewport/scissor ptrs not reproduced |
| 2392 | shadowdrv.c | textureInit | medium | 504 | yes | 100 | 1 | 4d365a2 | copy of polygonInit pattern |
| 2393 | shadowdrv.c | projShadowEnd | medium | 564 | incomplete | 93.56 | 6 | wip/projShadowEnd 86e69b2 | r4 param; viewport/scissor base-pointer folding and TexObj arg order unmatched |
| 2394 | shadowdrv.c | shadowCharShadowDisp_Collision | medium | 628 | incomplete | 88.99 | 5 | wip/shadowCharShadowDisp_Collision 01250b4 | gave up at 5/6: extra saved reg r26 for query addr and dir temp stack layout not matched |
| 2395 | shadowdrv.c | cylinderShadowDraw | large | 860 | incomplete | 95.47 | 7 | wip/cylinderShadowDraw 76b66d4 | gave up at 7/8: register numbering: int zero reg r26 vs r31; pool label for 0.0f |
| 2396 | shadowdrv.c | shadowCharShadowDisp_Projection | large | 1068 | functionally complete | 99.89 | 7 | wip/shadowCharShadowDisp_Projection f71d6c8 | frame/locals: block-scoped Vec3 inits, drawCount cond; f27/f28 swap left |
| 2397 | shadowdrv.c | shadowDisp | large | 1688 | incomplete | 96.00 | 8 | wip/shadowDisp 6d08af5 | m2c failed (jump table); register numbering off by one for camId (r29 vs r30) |
| 2398 | framedrv.c | func_8006a3ac | huge | 2544 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2399 | framedrv.c | frameReInit | tiny | 24 | yes | 100 | 3 | 9987649 | needed local static framedrv_wp and msl/string.h |
| 2400 | framedrv.c | func_80068e34 | tiny | 44 | yes | 100 | 1 | 16cd240 | header sig FrameEntry* for func_80068b84 |
| 2401 | framedrv.c | frameInit | small | 84 | yes | 100 | 1 | 846b0b8 | easy |
| 2402 | framedrv.c | func_800682d8 | small | 128 | yes | 100 | 1 | 0e1de7f | easy |
| 2403 | framedrv.c | func_80068254 | medium | 132 | functionally complete | 99.09 | 3 | wip/func_80068254 00651aa | register numbering only; wp/num swapped |
| 2404 | framedrv.c | func_80069284 | medium | 176 | incomplete | 95.34 | 6 | wip/func_80069284 f2d5756 | register order and empty-then branch shape not matched |
| 2405 | framedrv.c | func_8006966c | medium | 192 | incomplete | 81.23 | 6 | wip/func_8006966c d90b2f2 | register order wp/num/frame, assert strings guessed |
| 2406 | framedrv.c | func_8006972c | medium | 192 | incomplete | 85.21 | 6 | wip/func_8006972c 7e4ec61 | reg order wp/frame, empty-if shape, return ternary differ |
| 2407 | framedrv.c | func_800697ec | medium | 192 | functionally complete | 98.23 | 3 | wip/func_800697ec 17e2c8a | register numbering only; inline name at +4 |
| 2408 | framedrv.c | func_800691c0 | medium | 196 | incomplete | 95.92 | 6 | wip/func_800691c0 dacc438 | register numbering and branch shape of inlined name lookup not matched |
| 2409 | framedrv.c | func_8006958c | medium | 224 | incomplete | 93.00 | 6 | wip/func_8006958c 56ce554 | inline name lookup fixed regs; final f32 >= return lowered to mfcr instead of branch |
| 2410 | framedrv.c | func_80069334 | medium | 236 | incomplete | 89.66 | 6 | wip/func_80069334 ffa81c6 | register numbering wp/fp/num swapped; could not fix |
| 2411 | framedrv.c | func_8006ad9c | medium | 300 | functionally complete | 99.01 | 4 | wip/func_8006ad9c 4826dbb | register numbering of fp/num/i swapped; inline lookup helper |
| 2412 | framedrv.c | func_80069a48 | medium | 324 | incomplete | 79.48 | 6 | wip/func_80069a48 854860f | frame 0x90-0x100 too big unexplained; dead Vec3 stores; 1.0f/1.0f quirk |
| 2413 | framedrv.c | func_80069420 | medium | 364 | incomplete | 46.42 | 6 | wip/func_80069420 572aa96 | register numbering of fp/i/num/wp and tail branch shape would not match |
| 2414 | framedrv.c | frameMain | medium | 368 | yes | 100 | 2 | 3fb0efb | m2c draft; declare i before frame; header FrameEntry fields |
| 2415 | framedrv.c | func_80069050 | medium | 368 | functionally complete | 98.58 | 4 | wip/func_80069050 e68a169 | register numbering differs; assert strings guessed |
| 2416 | framedrv.c | func_800698ac | medium | 412 | incomplete | 96.85 | 6 | wip/func_800698ac c8349dc | register numbering of wp/num/i/frame and bge/b branch shape not matched |
| 2417 | framedrv.c | func_800680a4 | medium | 432 | functionally complete | 99.12 | 5 | wip/func_800680a4 3db9bbd | int-to-float const needed local; case 10 float scheduling differs |
| 2418 | framedrv.c | func_80068e60 | medium | 496 | incomplete | 87.40 | 6 | wip/func_80068e60 f1b2e10 | stack GXColor temp copy and prologue size not matched; scheduling of color loads |
| 2419 | framedrv.c | func_8006a1b0 | medium | 508 | incomplete | 83.13 | 6 | wip/func_8006a1b0 ba8b523 | color temp struct layout/pool of white bytes not matched |
| 2420 | framedrv.c | func_80068b84 | large | 688 | incomplete | 97.93 | 8 | wip/func_80068b84 6d19b64 | frame size/regs; color local copy, num cache |
| 2421 | framedrv.c | func_80068358 | large | 944 | incomplete | 97.64 | 8 | wip/func_80068358 8760929 | register numbering of first loop locals (wp/e/num/j) not matched |
| 2422 | framedrv.c | func_80067c94 | large | 1040 | incomplete | 83.83 | 8 | wip/func_80067c94 3708191 | gave up at 8/8: frame 0x10 short, flag-clear regs; fake EvtEntry args; switch needs case 3 |
| 2423 | framedrv.c | func_80068708 | large | 1148 | incomplete | 89.78 | 8 | wip/func_80068708 30313e5 | register numbering of frame/i differs (r31/r24 expected); strings in pool |
| 2424 | framedrv.c | func_80069b8c | large | 1572 | incomplete | 81.69 | 8 | wip/func_80069b8c 03b6c6b | gave up at 8/8: frame 0x10 too big and savegpr_24 vs r28-r31; Vec3 up const copy unresolved |
| 2425 | eff_sub.c | func_8005c47c | huge | 11564 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2426 | eff_sub.c | func_800603b0 | huge | 2072 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2427 | eff_sub.c | func_8005f9dc | tiny | 12 | yes | 100 | 2 | c698d9b | static wp |
| 2428 | eff_sub.c | func_8005fa9c | tiny | 20 | yes | 100 | 1 | bf6747c | trivial |
| 2429 | eff_sub.c | func_8005fb5c | tiny | 12 | yes | 100 | 1 | aac26d0 | trivial |
| 2430 | eff_sub.c | func_8005fb68 | tiny | 12 | yes | 100 | 1 | 9be7662 | trivial |
| 2431 | eff_sub.c | func_8005fb74 | tiny | 12 | yes | 100 | 1 | b7dfc1b | trivial |
| 2432 | eff_sub.c | func_8005fc3c | tiny | 12 | yes | 100 | 1 | 007e6aa | trivial |
| 2433 | eff_sub.c | func_8005fc48 | tiny | 28 | yes | 100 | 1 | 77451a2 | trivial |
| 2434 | eff_sub.c | func_800611cc | tiny | 12 | yes | 100 | 1 | 850acae | trivial |
| 2435 | eff_sub.c | func_800611d8 | tiny | 12 | yes | 100 | 1 | 2ff6010 | trivial |
| 2436 | eff_sub.c | func_800611e4 | tiny | 20 | yes | 100 | 1 | da7d850 | rodata table |
| 2437 | eff_sub.c | func_8005fa44 | tiny | 36 | yes | 100 | 1 | e505efb | simple stores |
| 2438 | eff_sub.c | func_8005fa68 | tiny | 52 | yes | 100 | 4 | 59d2d60 | arg s32 not s8 |
| 2439 | eff_sub.c | func_8005fab0 | tiny | 40 | incomplete | 76.30 | 4 | wip/func_8005fab0 4319521 | struct copy; scheduling differs |
| 2440 | eff_sub.c | func_8005fad8 | tiny | 40 | incomplete | 76.30 | 4 | wip/func_8005fad8 75b82dc | scheduling of byte copy differs |
| 2441 | eff_sub.c | func_8005f9e8 | small | 92 | incomplete | 69.35 | 4 | wip/func_8005f9e8 f6ad709 | byte copy scheduling differs (orig loads all then stores) |
| 2442 | eff_sub.c | func_8005fb00 | small | 92 | incomplete | 78.70 | 4 | wip/func_8005fb00 2c913e2 | byte copy scheduling differs |
| 2443 | eff_sub.c | func_8005fb80 | small | 100 | yes | 100 | 3 | c032f7a | register numbering only; w local order |
| 2444 | eff_sub.c | func_8005fbe4 | small | 88 | yes | 100 | 1 | 23c59f0 | straightforward |
| 2445 | eff_sub.c | func_80060bc8 | medium | 144 | incomplete | 90.00 | 6 | wip/func_80060bc8 5476f2a | loop index register numbering (r4/r6 vs r5/r4) not solved |
| 2446 | eff_sub.c | func_80060c58 | medium | 156 | yes | 100 | 3 | 1120a18 | overlay struct, result var init 0 for beqlr shape |
| 2447 | eff_sub.c | func_8005ff78 | medium | 180 | incomplete | 94.11 | 6 | wip/func_8005ff78 47beef2 | register numbering w/s swap and lhaux temp reg r11 vs r0 |
| 2448 | eff_sub.c | func_8005fe84 | medium | 244 | incomplete | 95.41 | 6 | wip/func_8005fe84 9fae37a | register numbering of sub/e/i; cap reached |
| 2449 | eff_sub.c | func_8005f82c | medium | 432 | incomplete | 89.58 | 6 | wip/func_8005f82c 1354038 | register numbering of id-derived locals vs mtx and loop vars |
| 2450 | eff_sub.c | func_8005fc64 | medium | 544 | incomplete | 97.42 | 6 | wip/func_8005fc64 d55beee | register numbering and add operand order differences |
| 2451 | eff_sub.c | func_800611f8 | large | 744 | yes | 100 | 3 | c212a22 | straight m2c draft, only pool labels differ |
| 2452 | eff_sub.c | func_8006002c | large | 900 | functionally complete | 99.73 | 8 | wip/func_8006002c 0baa358 | recursive self-inline 3 levels via static inline helper; register order of inner node ptrs swapped |
| 2453 | eff_sub.c | func_80060cf4 | large | 1240 | incomplete | 92.58 | 8 | wip/func_80060cf4 90812eb | interp block float regs f9/f10 vs f8/f9 and stack slot order of last two color blocks unresolved; other cases match |
| 2454 | eff_sub.c | func_8005bf88 | large | 1268 | functionally complete | 99.70 | 6 | wip/func_8005bf88 7e88a7b | m2c draft overlay struct; char* for cmpwi; only reg numbering left (func_800603b0 arg li r4 vs r3) |
| 2455 | eff_sub.c | func_8005f1a8 | large | 1668 | incomplete | 62.41 | 8 | wip/func_8005f1a8 148d4d9 | no m2c draft (jumptable); written from asm, ours uses 4 extra saved GPRs (_savegpr_20 vs 24), unresolved |
| 2456 | ac_pendulum_crane_timing.c | func_8001e5e0 | tiny | 16 | yes | 100 | 2 | 9f89ce3 | needed prototype and memory.h |
| 2457 | ac_pendulum_crane_timing.c | func_8001e308 | small | 100 | incomplete | 82.60 | 4 | wip/func_8001e308 111ff90 | register swap only |
| 2458 | ac_pendulum_crane_timing.c | func_8001e5f0 | medium | 172 | incomplete | 96.98 | 5 | wip/func_8001e5f0 5487bc0 | gave up at 5/6: only lbz scheduling differs |
| 2459 | ac_pendulum_crane_timing.c | func_8001e36c | medium | 628 | yes | 100 | 5 | 158cece | no jumptable symbol/case labels; case 31 added; fabsf(sinf) |
| 2460 | ac_timing_hold.c | func_8002506c | tiny | 16 | yes | 100 | 2 | 5e75f11 | tiny, needed prototype |
| 2461 | ac_timing_hold.c | func_80024da4 | small | 92 | incomplete | 81.30 | 4 | wip/func_80024da4 4ac0352 | register numbering only (r30/r31 swapped) |
| 2462 | ac_timing_hold.c | func_8002507c | medium | 232 | incomplete | 94.31 | 5 | wip/func_8002507c 4df54ae | gave up at 5/6: load scheduling of two pool floats differs |
| 2463 | ac_timing_hold.c | func_80024e00 | medium | 620 | incomplete | 98.03 | 5 | wip/func_80024e00 7dac019 | gave up at 5/6: switch needs case 21 for jumptable; only label/pool diffs seen |
| 2464 | ac_crane_timing.c | func_80022984 | tiny | 16 | yes | 100 | 2 | 979ca7b | trivial memFree wrapper |
| 2465 | ac_crane_timing.c | func_80022510 | small | 128 | incomplete | 70.62 | 4 | wip/func_80022510 1918291 | reg numbering and float load order differ |
| 2466 | ac_crane_timing.c | func_80022994 | medium | 416 | incomplete | 88.38 | 5 | wip/func_80022994 97c48e8 | gave up at 5/6: rodata array init copy scheduling differs (lwzu/lhzu in orig) |
| 2467 | ac_crane_timing.c | func_80022590 | large | 1012 | incomplete | 98.77 | 8 | wip/func_80022590 cfc1fa6 | off-select branch order, cror compare scheduling, power-add tail layout not matched |
| 2468 | evt_search.c | func_8024a6a8 | tiny | 52 | incomplete | 78.08 | 4 | wip/func_8024a6a8 f403141 | andc idiom not reproduced |
| 2469 | evt_search.c | func_8024ace4 | tiny | 36 | yes | 100 | 1 | 7a32d35 | trivial |
| 2470 | evt_search.c | func_8024ad08 | tiny | 64 | yes | 100 | 1 | 614b0ec | trivial |
| 2471 | evt_search.c | func_8024a62c | small | 124 | yes | 100 | 2 | 915fc0a | simple loop |
| 2472 | evt_search.c | func_8024a6dc | medium | 232 | yes | 100 | 5 | 2858fb0 | GX stage param u8 clrlwi avoided via fn-ptr casts; colour passed by pointer |
| 2473 | evt_search.c | func_8024a7c4 | large | 1312 | incomplete | 86.12 | 8 | wip/func_8024a7c4 9ff5757 | large; m2c draft; stack GXColor copies and reg numbering differ |
| 2474 | ac_shake_timing.c | func_8001df28 | tiny | 16 | yes | 100 | 2 | 48da03c | needed prototype |
| 2475 | ac_shake_timing.c | func_8001da88 | medium | 152 | incomplete | 68.26 | 6 | wip/func_8001da88 93a7937 | register numbering r30/r31 swap, zero var vs arg reg |
| 2476 | ac_shake_timing.c | func_8001df38 | large | 976 | incomplete | 82.15 | 6 | wip/func_8001df38 4b4835c | gave up at 6/8: one fewer hoisted float reg (f23) than original; frame 0x170 vs 0x180 |
| 2477 | ac_shake_timing.c | func_8001db20 | large | 1032 | incomplete | 69.16 | 8 | wip/func_8001db20 c5460bb | jumptable ok; accel-sum loop unrolled/shaped differently, timer fadds operand order |
| 2478 | ac_timing_button.c | func_80024b00 | tiny | 16 | yes | 100 | 1 | 8c281fc | trivial memFree wrapper |
| 2479 | ac_timing_button.c | func_80024b10 | large | 660 | incomplete | 92.18 | 8 | wip/func_80024b10 322f1b2 | color struct init loaded as aggregate pool, not per-byte; frame size differs |
| 2480 | ac_timing_button.c | func_800244e8 | large | 1560 | incomplete | 97.76 | 8 | wip/func_800244e8 3730a3a | mode const-folded; fixed with opt_propagation off; 52 lines differ at cap |
| 2481 | ac_signal_timing.c | func_8002309c | tiny | 16 | yes | 100 | 2 | e616810 | trivial; needed prototype |
| 2482 | ac_signal_timing.c | func_80022e6c | medium | 560 | yes | 100 | 6 | 77ff375 | switch needed explicit empty cases for jump table; entry pointer via byte offset fixed regs |
| 2483 | ac_signal_timing.c | func_80022b34 | large | 824 | incomplete | 85.61 | 8 | wip/func_80022b34 f06226d | m2c draft; register numbering/local count off, struct copy and inlined loops |
| 2484 | ac_signal_timing.c | func_800230ac | large | 1536 | incomplete | 82.72 | 8 | wip/func_800230ac 8794624 | large, reg numbering/stack layout unresolved, frame size and loop var regs |
| 2485 | ac_shake.c | func_802413fc | tiny | 12 | yes | 100 | 2 | a4709c8 | trivial getter |
| 2486 | ac_shake.c | func_80240ef4 | small | 72 | yes | 100 | 4 | 39ab2a9 | sfx+0x10000 != 0xFFFF idiom |
| 2487 | ac_shake.c | func_802412d0 | medium | 300 | incomplete | 92.19 | 6 | wip/func_802412d0 5c130f5 | loop register order and switch shape differ |
| 2488 | ac_shake.c | func_802406a0 | medium | 484 | yes | 100 | 3 | 23233a6 | w->a/120 avoids const fold; only pool label diffs |
| 2489 | ac_shake.c | func_80240f3c | large | 916 | incomplete | 79.46 | 8 | wip/func_80240f3c 4a95221 | first call arg r3 is flags; reg numbering off, extra saved reg |
| 2490 | ac_shake.c | func_80240884 | large | 1648 | incomplete | 99.28 | 8 | wip/func_80240884 82ffc4d | Vec3 acc on stack via refs; only fp reg numbering/pool labels differ |
| 2491 | ac_target_row.c | func_8002411c | tiny | 16 | yes | 100 | 3 | 83645c3 | tiny memFree wrapper |
| 2492 | ac_target_row.c | func_8002412c | medium | 168 | incomplete | 55.57 | 6 | wip/func_8002412c 68b2b03 | register allocation of row/p and f-reg order differ; constants loaded in different order |
| 2493 | ac_target_row.c | func_8002443c | medium | 172 | yes | 100 | 2 | c7de917 | float pool labels; data array extern avoids sda |
| 2494 | ac_target_row.c | func_800236ac | medium | 260 | incomplete | 84.15 | 6 | wip/func_800236ac 57e43ab | float pool+reg numbering (zero reg r30/r31 swap), frsp f0 copy unsolved |
| 2495 | ac_target_row.c | func_800237b0 | medium | 504 | functionally complete | 99.84 | 5 | wip/func_800237b0 c16fdf7 | casts for header sig mismatches; only fmuls operand order differs |
| 2496 | ac_target_row.c | func_800241d4 | medium | 616 | incomplete | 98.67 | 6 | wip/func_800241d4 5419bba | frame 0x10 smaller, rodata table base differs |
| 2497 | ac_target_row.c | func_800239a8 | large | 860 | functionally complete | 99.86 | 4 | wip/func_800239a8 0c5effd | rect overlap loop, hs copy of slot ptr; only pool labels/fadds operand order differ |
| 2498 | ac_target_row.c | func_80023d04 | large | 1048 | incomplete | 99.96 | 8 | wip/func_80023d04 c502184 | switch needed case 0 for table; unrolled irand search became loop with pointer local |
| 2499 | acdrv.c | func_8003f934 | huge | 3656 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2500 | acdrv.c | acPauseAll | tiny | 64 | yes | 100 | 2 | 1299683 | decl order i before entry |
| 2501 | acdrv.c | acReInit | tiny | 24 | yes | 100 | 3 | 0787141 | symbol name only |
| 2502 | acdrv.c | acUnpauseAll | tiny | 64 | yes | 100 | 1 | 3fa3d54 | same as pause |
| 2503 | acdrv.c | func_8003f5d8 | tiny | 8 | yes | 100 | 1 | bdc01bd | trivial |
| 2504 | acdrv.c | acDelete | small | 92 | yes | 100 | 1 | d1e52e3 | direct |
| 2505 | acdrv.c | acInit | small | 84 | yes | 100 | 2 | e2acb38 | u32 cast for memAlloc |
| 2506 | acdrv.c | acIsRunning | small | 80 | functionally complete | 98.00 | 4 | wip/acIsRunning 6c22967 | break-loop shape; reg numbering swap |
| 2507 | acdrv.c | func_8003ebb8 | small | 108 | yes | 100 | 3 | 1a761e9 | header prototype added; unnamed arg |
| 2508 | acdrv.c | func_8003f6bc | small | 116 | yes | 100 | 2 | 94cfeff | decl order n before entry |
| 2509 | acdrv.c | acNameToPtr | medium | 152 | yes | 100 | 3 | 8081a19 | register order via decl order num,i,entry |
| 2510 | acdrv.c | func_80040dac | medium | 264 | yes | 100 | 1 | 25bc3bb | matched first build |
| 2511 | acdrv.c | acMsgDisp | medium | 284 | functionally complete | 99.86 | 3 | wip/acMsgDisp 6311249 | decl order for regs/stack; fmadds operand order left |
| 2512 | acdrv.c | func_8003ec24 | medium | 544 | incomplete | 99.64 | 6 | wip/func_8003ec24 b5912dd | fmuls operand order and f4/f5 numbering unresolved |
| 2513 | acdrv.c | acEntry | medium | 592 | incomplete | 86.41 | 6 | wip/acEntry 20c8fda | gave up at 6/6: type CSE: orig reloads entry->type for msgName lookup, ours forwards; color stack stores dropped |
| 2514 | acdrv.c | acMain | large | 1348 | incomplete | 98.00 | 7 | wip/acMain 6f4a51b | gave up at 7/8: no m2c draft (jumptable); int regs match after decl reorder; float-const hoist order (magic double f31 vs f27) and 6 extra lines unresolved |
| 2515 | acdrv.c | func_8004077c | large | 1584 | incomplete | 92.59 | 8 | wip/func_8004077c 3490a83 | stack slot layout of GXColor temps and fpr numbering of params unresolved; colors via aggregate init with alpha |
| 2516 | acdrv.c | func_80040eb4 | large | 1752 | incomplete | 97.32 | 8 | wip/func_80040eb4 94795e9 | frame fixed by pointer casts for GXColor args; color byte load order differs |
| 2517 | ac_scissor.c | func_8001e7cc | huge | 2060 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2518 | ac_scissor.c | func_8001f344 | huge | 5468 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2519 | ac_scissor.c | func_8001efd8 | tiny | 60 | yes | 100 | 2 | 8210288 | tiny, matched on 2nd build (needed prototype) |
| 2520 | ac_scissor.c | func_80021490 | medium | 224 | yes | 100 | 3 | b4abc8e | struct copy for out fixed reloads |
| 2521 | ac_scissor.c | func_80022408 | medium | 264 | functionally complete | 98.86 | 3 | wip/func_80022408 2a3f212 | pragma opt_unroll_loops off; only register numbering differs |
| 2522 | ac_scissor.c | func_8001f238 | medium | 268 | incomplete | 95.54 | 6 | wip/func_8001f238 c2eb17f | unknown sdata2 float/byte values; color loaded from pool bytes, not matched |
| 2523 | ac_scissor.c | func_80021380 | medium | 272 | yes | 100 | 4 | 5068fa9 | 5-arg prototype kept: unnamed unused params, tail return of s32 callee; p0 declared before p1 |
| 2524 | ac_scissor.c | func_8001e69c | medium | 304 | incomplete | 95.42 | 6 | wip/func_8001e69c e346a50 | register numbering: zero/work swap r29/r30 |
| 2525 | ac_scissor.c | func_800208a0 | medium | 320 | functionally complete | 99.38 | 3 | wip/func_800208a0 0f82538 | frand/sincosf particle init; only reg/pool diffs |
| 2526 | ac_scissor.c | func_80021ffc | medium | 508 | yes | 100 | 3 | ad8bf41 | 5-arg callee via fn-pointer cast; local ox for f1 reg |
| 2527 | ac_scissor.c | func_800221f8 | medium | 528 | incomplete | 86.34 | 6 | wip/func_800221f8 d432f2f | frame/pool order differences, cap reached |
| 2528 | ac_scissor.c | func_8001f014 | medium | 548 | incomplete | 90.39 | 6 | wip/func_8001f014 cead51f | register numbering of loop locals/hoisted magic constant differs |
| 2529 | ac_scissor.c | func_800209e0 | medium | 604 | incomplete | 98.74 | 6 | wip/func_800209e0 ccf1e4c | register numbering and tail scheduling; float values guessed |
| 2530 | ac_scissor.c | func_80021570 | large | 1216 | incomplete | 98.05 | 8 | wip/func_80021570 ec34dc5 | register numbering only: cur/prev and hit/next swapped |
| 2531 | ac_scissor.c | func_80021a30 | large | 1484 | functionally complete | 99.65 | 3 | wip/func_80021a30 98c0fe1 | register numbering only; sz1/j register swap |
| 2532 | ac_scissor.c | func_80020c3c | large | 1860 | incomplete | 95.78 | 8 | wip/func_80020c3c 6e1815f | 5 args, box structs; (0,1)/(1,0) schedule off; pool 35c guessed |
| 2533 | search.c | func_80244740 | huge | 5212 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2534 | search.c | func_802473a8 | huge | 8880 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2535 | search.c | func_80249b28 | huge | 2752 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2536 | search.c | func_80242938 | tiny | 44 | yes | 100 | 2 | fbd89c4 | tiny |
| 2537 | search.c | func_802429ac | tiny | 48 | yes | 100 | 1 | 1dfc2d0 | tiny |
| 2538 | search.c | func_802429dc | tiny | 48 | yes | 100 | 1 | c40b7a5 | tiny |
| 2539 | search.c | func_80242af4 | tiny | 52 | yes | 100 | 1 | 63180b6 | tiny |
| 2540 | search.c | func_80242c8c | tiny | 52 | yes | 100 | 1 | 9fe7b0e | tiny |
| 2541 | search.c | func_80243aa8 | tiny | 20 | yes | 100 | 3 | 8068acc | tiny; global lbl_ var |
| 2542 | search.c | func_80243abc | tiny | 20 | yes | 100 | 1 | 044078c | tiny |
| 2543 | search.c | func_80243ad0 | tiny | 20 | yes | 100 | 1 | 527b960 | tiny |
| 2544 | search.c | func_802498b0 | tiny | 44 | yes | 100 | 1 | 1df7dfe | tiny |
| 2545 | search.c | func_802498dc | tiny | 24 | yes | 100 | 1 | b701953 | tiny |
| 2546 | search.c | func_80242b28 | tiny | 60 | yes | 100 | 3 | 8fc8ece | double negation |
| 2547 | search.c | func_80242c14 | tiny | 64 | yes | 100 | 2 | 7f7bd24 | x>=c |
| 2548 | search.c | func_80242c54 | tiny | 56 | yes | 100 | 1 | 685d43c | ok |
| 2549 | search.c | func_80242cc0 | tiny | 60 | yes | 100 | 1 | 2f92339 | ok |
| 2550 | search.c | func_80242cfc | tiny | 64 | yes | 100 | 1 | cdfb382 | ok |
| 2551 | search.c | func_80242d3c | tiny | 64 | yes | 100 | 1 | 6f66a22 | ok |
| 2552 | search.c | func_80242dc4 | tiny | 64 | yes | 100 | 1 | 39d8b71 | ok |
| 2553 | search.c | func_80242e04 | tiny | 56 | yes | 100 | 1 | 1c0a384 | ok |
| 2554 | search.c | func_80242e3c | tiny | 64 | yes | 100 | 1 | 66c6773 | ok |
| 2555 | search.c | func_80242e7c | tiny | 64 | yes | 100 | 1 | 9ea2bea | ok |
| 2556 | search.c | func_80242ebc | tiny | 64 | yes | 100 | 3 | f35dce5 | simple >= compare |
| 2557 | search.c | func_80242efc | tiny | 64 | yes | 100 | 2 | 87eaee2 | < not <= |
| 2558 | search.c | func_802437ac | tiny | 64 | yes | 100 | 1 | 77bf09c | simple |
| 2559 | search.c | func_802437ec | tiny | 64 | yes | 100 | 1 | c15c253 | < |
| 2560 | search.c | func_8024382c | tiny | 64 | yes | 100 | 1 | 773e6e2 | < |
| 2561 | search.c | func_8024386c | tiny | 64 | yes | 100 | 1 | 1cf3b93 | >= |
| 2562 | search.c | func_80242964 | small | 72 | yes | 100 | 2 | 10acfb2 | plain |
| 2563 | search.c | func_80242a0c | small | 72 | yes | 100 | 1 | 1abb7da | plain |
| 2564 | search.c | func_80242d7c | small | 72 | incomplete | 75.00 | 4 | wip/func_80242d7c 2e0a583 | xori/srawi idiom not reproduced |
| 2565 | search.c | func_80247364 | small | 68 | functionally complete | 98.82 | 3 | wip/func_80247364 0a16193 | operand order of fmuls |
| 2566 | search.c | func_8024a5e8 | small | 68 | yes | 100 | 2 | 8352d87 | decl order |
| 2567 | search.c | func_80242a54 | small | 80 | yes | 100 | 2 | 15b6ae9 | trivial |
| 2568 | search.c | func_80242aa4 | small | 80 | yes | 100 | 1 | 6de6018 | trivial |
| 2569 | search.c | func_80242b64 | small | 88 | yes | 100 | 1 | 22d6eea | trivial |
| 2570 | search.c | func_80242bbc | small | 88 | yes | 100 | 1 | 9b9025b | trivial |
| 2571 | search.c | func_8024369c | small | 88 | yes | 100 | 3 | 0bc5b63 | bool temp for pane==2 |
| 2572 | search.c | func_80242f3c | small | 100 | incomplete | 73.20 | 4 | wip/func_80242f3c f8949f4 | range compare idiom differs |
| 2573 | search.c | func_80243028 | small | 100 | yes | 100 | 2 | cf8b9af | x < N+1 form gives xor N idiom |
| 2574 | search.c | func_80243114 | small | 100 | yes | 100 | 1 | 48d62fc | x < N+1 form |
| 2575 | search.c | func_802436f4 | small | 96 | yes | 100 | 2 | 65a7d1a | return res==0 form |
| 2576 | search.c | func_80243754 | small | 88 | yes | 100 | 2 | d79641c | pool const fix |
| 2577 | search.c | func_80243200 | small | 100 | yes | 100 | 3 | af25ae7 | same shape as func_80243114 |
| 2578 | search.c | func_802432ec | small | 100 | yes | 100 | 1 | 30a2254 | same shape |
| 2579 | search.c | func_802433d8 | small | 100 | yes | 100 | 1 | d59e778 | same shape |
| 2580 | search.c | func_802434c4 | small | 100 | yes | 100 | 1 | a8a7dfc | same shape |
| 2581 | search.c | func_802435b0 | small | 100 | yes | 100 | 1 | 8d16e6f | same shape |
| 2582 | search.c | func_80243a28 | small | 128 | yes | 100 | 4 | 5e8b84b | failed compiles ate cap; memset include and u32 cast |
| 2583 | search.c | func_80249abc | small | 108 | yes | 100 | 1 | d800021 | casts for GX unknown fns |
| 2584 | search.c | func_80242fa0 | medium | 136 | functionally complete | 98.97 | 3 | wip/func_80242fa0 29eb853 | register numbering only in xori/andi chain; m2c draft form |
| 2585 | search.c | func_8024308c | medium | 136 | yes | 100 | 3 | 20f488d | inlined func_80243028 negated |
| 2586 | search.c | func_80243178 | medium | 136 | yes | 100 | 2 | d6a8ef5 | inlined !func_80243114 after <0x64 check |
| 2587 | search.c | func_80243264 | medium | 136 | yes | 100 | 3 | 2488112 | inlined func_80243200 negated |
| 2588 | search.c | func_80243350 | medium | 136 | yes | 100 | 2 | da11f25 | inlined !func_802432ec after <0xB1 check |
| 2589 | search.c | func_8024343c | medium | 136 | yes | 100 | 2 | cf9c53c | inlined !func_802433d8 after first check |
| 2590 | search.c | func_80243528 | medium | 136 | yes | 100 | 2 | b81f681 | inlined !func_802434c4 |
| 2591 | search.c | func_80243614 | medium | 136 | yes | 100 | 2 | f6a2226 | inlined func_802435b0 via !call; needed header prototype |
| 2592 | search.c | func_802438ac | medium | 172 | yes | 100 | 3 | 0c7c7c7 | struct overlay, locals p,e,i,j order |
| 2593 | search.c | func_802497e8 | medium | 200 | incomplete | 97.26 | 5 | wip/func_802497e8 b5523c0 | gave up at 5/6: only string-pool base register differs (r3 vs r6) |
| 2594 | search.c | func_80243958 | medium | 208 | yes | 100 | 3 | 9c4c2ef | memAlloc size_t cast, SmartAlloc casts |
| 2595 | search.c | func_80246bd4 | medium | 228 | yes | 100 | 3 | 46f8b6a | string via extern lbl_8034f6c0+0x570; float pool label only diff |
| 2596 | search.c | func_80245d40 | medium | 356 | yes | 100 | 3 | b66f008 | switch string pick then two sprintf; needed prototype |
| 2597 | search.c | func_80245ea4 | medium | 392 | yes | 100 | 2 | a474cac | m2c draft, needed prototype |
| 2598 | search.c | func_80249658 | medium | 400 | functionally complete | 99.60 | 4 | wip/func_80249658 7bf18e0 | m2c draft; needed prototype, SWP reload via macro, two hoisted locals; fmuls operand order only |
| 2599 | search.c | func_80245b9c | medium | 420 | functionally complete | 99.41 | 4 | wip/func_80245b9c 8fe5c22 | register numbering only; needle/i/msg order |
| 2600 | search.c | func_80243ae4 | medium | 456 | incomplete | 90.82 | 6 | wip/func_80243ae4 68d82f8 | GXColor temp copies and loads of pool bytes did not match; changed gx.h tevstage params to s32 |
| 2601 | search.c | func_802498f4 | medium | 456 | incomplete | 90.70 | 5 | wip/func_802498f4 b3ab211 | gave up at 5/6: u8 stage casts add clrlwi; GXColor bytes loaded from sdata2 not matched |
| 2602 | search.c | func_80243cac | large | 696 | incomplete | 79.22 | 8 | wip/func_80243cac 7a820ef | float const reg order differs; tried locals/ternary/branch swap |
| 2603 | search.c | func_802468d4 | large | 768 | yes | 100 | 3 | 8812af8 | switch jump tables, id s16 at 0x10, nested range switch |
| 2604 | search.c | func_80247028 | large | 828 | yes | 100 | 7 | b6514be | jump-table switch, loop/case tail order differs, no m2c draft |
| 2605 | search.c | func_80246cb8 | large | 880 | yes | 100 | 6 | a5b026a | jump table labels only; written from asm mirroring func_80247028 |
| 2606 | search.c | func_802464dc | large | 1016 | functionally complete | 99.96 | 3 | wip/func_802464dc 9b70e3d | only add operand order r30/r3 differs; tried 3 forms |
| 2607 | search.c | func_8024602c | large | 1200 | incomplete | 95.15 | 8 | wip/func_8024602c 23b627a | extra nonvolatile reg (stmw r14 vs r15) around the 23-u16 local table copy; source ptr in r3 vs r17 |
| 2608 | search.c | func_80243f64 | large | 2012 | incomplete | 94.35 | 8 | wip/func_80243f64 9293788 | jump table via case 0; Vec3 tmp copy; fp reg numbering of x/ang and const order unresolved |
| 2609 | relf_00.c | func_80c458fc | small | 96 | yes | 100 | 3 | 5f367f2 | float table as static const array |
| 2610 | relf_00.c | func_80c4595c | small | 80 | yes | 100 | 2 | 80423aa | own proto for mapSearchAnmObj |
| 2611 | relf_00.c | func_80c45a50 | small | 124 | yes | 100 | 2 | 841cb76 | signed offset constant |
| 2612 | relf_00.c | func_80c459ac | medium | 164 | yes | 100 | 1 | 607158a | effect ctor call, extern decls local |
| 2613 | relf_00.c | func_80c45acc | medium | 272 | yes | 100 | 3 | b09410a | i before p order; local rodata string and data script defs |
| 2614 | relf_04.c | func_80ca9864 | medium | 136 | functionally complete | 99.71 | 4 | wip/func_80ca9864 92ea2c5 | only fmuls operand order differs; pool constants referenced as extern lbl_80cf5090 array keeps base register; try swapping multiply operands |
| 2615 | relf_04.c | func_80ca9a20 | medium | 184 | yes | 100 | 3 | cf114d0 | added MarioWork unk_21c field in mario.h; prototype needed for -W error; only literal label differs |
| 2616 | relf_04.c | func_80ca98ec | medium | 308 | yes | 100 | 1 | 1a7de37 | m2c draft plus local struct for fairy data; matched first build |
| 2617 | relf_01.c | func_80c45c6c | tiny | 4 | yes | 100 | 2 | 896a66c | empty function; needs prototype |
| 2618 | relf_01.c | func_80c45c70 | tiny | 8 | yes | 100 | 1 | 30a8a05 | return 0 |
| 2619 | relf_01.c | func_80c45e54 | tiny | 60 | yes | 100 | 1 | 16786a4 | evtGetValue bool to call |
| 2620 | relf_01.c | func_80c46f04 | tiny | 36 | yes | 100 | 1 | 2f61622 | call then return 2 |
| 2621 | relf_01.c | func_80c47ecc | tiny | 64 | yes | 100 | 1 | 2a3406c | define bss global lbl_80f64340 in unit; memAlloc+memset |
| 2622 | relf_01.c | func_80c486bc | tiny | 60 | incomplete | 93.33 | 2 | wip/func_80c486bc 4378d06 | gave up at 2/4: pool offset 0x375: literal gives 0 offset, extern base fails value check; exact once preceding rel strings are decompiled |
| 2623 | relf_01.c | func_80c486f8 | tiny | 60 | incomplete | 93.33 | 1 | wip/func_80c486f8 3902ffa | gave up at 1/4: same as 486bc: pool offset 0x375 not reproducible yet |
| 2624 | relf_01.c | func_80c45cec | small | 80 | yes | 100 | 1 | 3a8b85f | mapAnm name from evt value |
| 2625 | relf_01.c | func_80c46554 | small | 92 | incomplete | 99.87 | 1 | wip/func_80c46554 b2ec26a | gave up at 1/4: only rodata pool offsets differ (float literals); extern table form would be refused by value check |
| 2626 | relf_01.c | func_80c474dc | small | 84 | incomplete | 97.10 | 3 | wip/func_80c474dc 59db36d | gave up at 3/4: only string pool offsets differ (literals S_1/S_1B); extern-label form is 100% but refused by value check |
| 2627 | relf_01.c | func_80c47f0c | small | 68 | yes | 100 | 1 | 236180e | straightforward free and null |
| 2628 | relf_01.c | func_80c48134 | small | 84 | yes | 100 | 1 | 1d6ff07 | struct flags bit test with stride 0x1c |
| 2629 | relf_01.c | func_80c46fc4 | small | 112 | yes | 100 | 1 | 4987bab | NPCEntry fields m_Anim.m_nPoseId, flag8, flagC |
| 2630 | relf_01.c | func_80c47034 | small | 100 | yes | 100 | 1 | 806e5f8 | m2c draft, typed MobjEntry |
| 2631 | relf_01.c | func_80c47808 | small | 104 | incomplete | 92.12 | 4 | wip/func_80c47808 00a744a | literal strings; only relF string pool offsets differ (split boundary) |
| 2632 | relf_01.c | func_80c48390 | small | 104 | incomplete | 99.99 | 2 | wip/func_80c48390 ea670b3 | gave up at 2/4: 100% by objdiff but wrong value: literal strings; only relF string pool offsets differ (split boundary) |
| 2633 | relf_01.c | func_80c48654 | small | 104 | incomplete | 99.99 | 1 | wip/func_80c48654 bf25e1b | gave up at 1/4: 100% by objdiff but wrong value: literal strings; only relF string pool offsets differ (split boundary) |
| 2634 | animdrv.c | animPoseRefresh | huge | 2216 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2635 | animdrv.c | animPoseEntry | huge | 2380 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2636 | animdrv.c | animPoseMain | huge | 5180 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2637 | animdrv.c | renderProc | huge | 3420 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2638 | animdrv.c | animPaperPoseDispSub | huge | 2336 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2639 | animdrv.c | animPoseDisp_MakeExtTexture | huge | 4372 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2640 | animdrv.c | animGetPtr | tiny | 8 | yes | 100 | 1 | 1eb6b69 | static wp pointing to static work |
| 2641 | animdrv.c | animMain | tiny | 28 | yes | 100 | 1 | 05237f9 | float 0.0f, callback cast |
| 2642 | animdrv.c | animTimeGetTime | tiny | 48 | yes | 100 | 1 | 08c9e8a | OSTicksToMilliseconds(gp->time) |
| 2643 | animdrv.c | animPaperPoseDisp | small | 120 | yes | 100 | 2 | a62de59 | declare counter before pointer |
| 2644 | animdrv.c | animPoseDraw | small | 108 | yes | 100 | 1 | 30f069a | first draft matched |
| 2645 | animdrv.c | animSetPaperTexObj | small | 116 | yes | 100 | 1 | c27aabc | ternaries; added AnimWork fields |
| 2646 | animdrv.c | func_80042ec8 | medium | 164 | yes | 100 | 2 | 4759259 | negative arg is a name pointer: local copy inside the if; declare i before animCount |
| 2647 | animdrv.c | func_800451c4 | medium | 196 | yes | 100 | 1 | d9331f9 | straight from asm; only pool labels differ |
| 2648 | animdrv.c | animPaperPoseGetId | medium | 200 | yes | 100 | 5 | 593c407 | loop compares work_p->poseNum (hoisted), final check reads wp->poseNum |
| 2649 | animdrv.c | animPoseGetAnimPosePtr | medium | 204 | yes | 100 | 1 | c618f08 | m2c draft; bool range check plus __assert2 with pool-label offsets; matched first build |
| 2650 | animdrv.c | animSetPaperTexMtx | medium | 204 | yes | 100 | 1 | 30aafbd | added paperTexMtx[3] and paperTexMtxPtr[3] to AnimWork; three null-or-PSMTXCopy blocks, matched first build |
| 2651 | animdrv.c | animPoseGetFlagF0 | medium | 208 | yes | 100 | 2 | fb41dbf | same body as animPoseGetAnimPosePtr, returns field 0xf0; needed a prototype |
| 2652 | animdrv.c | animPoseGetFlagF4 | medium | 208 | yes | 100 | 2 | 3bd6879 | same as GetFlagF0 with offset 0xf4; replaced UNKNOWN_FUNCTION in header with real signature |
| 2653 | animdrv.c | animPoseGetLoopTimes | medium | 208 | yes | 100 | 1 | e9fb54d | same assert pattern as animPoseGetFlagF0; f32 read at 0x8c; matched first build |
| 2654 | animdrv.c | animPoseGetMaterialEvtColor | medium | 208 | yes | 100 | 1 | 651c734 | same shape as animPoseGetFlagF0; returns GXColor at pose+0xfc |
| 2655 | animdrv.c | animPosePeraOff | medium | 212 | yes | 100 | 1 | 03c6aa2 | same assert pattern as animPoseGetLoopTimes, clears flag bit 3; matched first build |
| 2656 | animdrv.c | animPoseSetLocalTimeRate | medium | 220 | yes | 100 | 1 | 223d138 | same shape as animPosePeraOff; added localTimeRate field at 0x4C |
| 2657 | animdrv.c | animPaperPoseEntry | medium | 224 | yes | 100 | 4 | 8364862 | dont_inline around it to keep the animPaperPoseGetId call; u32 refcount cast to s32 |
| 2658 | animdrv.c | animPoseSetFlagF0Off | medium | 228 | yes | 100 | 1 | 7870a1c | matched first build from sibling valid-check pattern plus andc on +0xf0 |
| 2659 | animdrv.c | animPoseSetFlagF0On | medium | 228 | yes | 100 | 1 | c37c82f | copied sibling animPoseSetFlagF0Off with /= instead of &= ~ |
| 2660 | animdrv.c | animPoseSetFlagF4Off | medium | 228 | yes | 100 | 1 | 702d6ad | same shape as animPoseSetFlagF0Off with offset 0xf4; matched first build |
| 2661 | animdrv.c | animPoseSetFlagF4On | medium | 228 | yes | 100 | 1 | 609722f | copy of animPoseSetFlagF4Off with /= flag |
| 2662 | animdrv.c | animPoseSetMaterialAnmColor | medium | 228 | yes | 100 | 1 | d79904e | Same shape as animPoseSetFlag*; u8* pose pointer local then four byte stores at 0x104; matched first build |
| 2663 | animdrv.c | animPoseSetMaterialLightFlagOff | medium | 228 | yes | 100 | 1 | 68a1e65 | same pattern as animPoseSetFlagF4Off, field 0xf8; matched first build |
| 2664 | animdrv.c | animPoseSetMaterialLightFlagOn | medium | 228 | yes | 100 | 1 | 6df9e0c | copy of LightFlagOff sibling with /= on +0xf8; matched first build |
| 2665 | animdrv.c | func_8004ca08 | medium | 228 | yes | 100 | 2 | 1f32613 | inlined getter written by hand under dont_inline so func_80042ec8 stays a call |
| 2666 | animdrv.c | animPoseGetAnimBaseDataPtr | medium | 232 | yes | 100 | 1 | 81b1d1f | inlined pose validity asserts; matched first build |
| 2667 | animdrv.c | animPoseSetDispCallBack2 | medium | 236 | yes | 100 | 1 | c817bd9 | same validity-check pattern as neighbours; stores at 0x108/0x10c; matched first build |
| 2668 | animdrv.c | animPoseSetDispCallback | medium | 236 | yes | 100 | 1 | acff08b | copy of sibling animPoseSetDispCallBack2 with offsets 0x16c/0x170; matched first build |
| 2669 | animdrv.c | animPoseSetGXFunc | medium | 236 | yes | 100 | 2 | 80910ae | pose pointer local after asserts for the two stores; gave prototype in animdrv.h |
| 2670 | animdrv.c | animPoseSetStartTime | medium | 236 | yes | 100 | 1 | fbbbccf | 64-bit OSTime argument (r5:r6) stored to AnimPose.startTime at 0x18; matched first build |
| 2671 | animdrv.c | animPoseGetCurrentAnim | medium | 248 | yes | 100 | 1 | 3e077c9 | matched first build; m2c draft plus existing animPoseGetAnimBaseDataPtr pattern, data->anims[curAnimIndex].name |
| 2672 | animdrv.c | animPoseSetMaterialEvtColor | medium | 248 | yes | 100 | 1 | d6ab9e4 | byte-wise GXColor stores through u8 pose pointer; matched first build |
| 2673 | animdrv.c | animPoseGetAnimDataPtr | medium | 252 | yes | 100 | 1 | 83c07e8 | matched first build, modelled on animPoseGetAnimBaseDataPtr with a local AnimPose pointer |
| 2674 | animdrv.c | testAlloc | medium | 260 | yes | 100 | 2 | cc9431e | plain recursive function with early return testAlloc(size), MWCC inlines the recursion; added testHeap fields to AnimWork |
| 2675 | animdrv.c | func_80043b90 | medium | 276 | yes | 100 | 1 | c39f5df | m2c draft; matched first build; named AnimPose 0x28 OSTime field |
| 2676 | animdrv.c | func_8004cfa8 | medium | 288 | functionally complete | 99.86 | 3 | wip/func_8004cfa8 f09597b | only diff is fcmpu operand order on the rotY vs 0.0f compare; try zero in a local (z = 0.0f) per BRIEF trick |
| 2677 | animdrv.c | func_80047170 | medium | 300 | yes | 100 | 1 | 82c19b8 | plain switch with case 1 first then 0/2 then 3; named AnimWork 0xe0 materialBlendType |
| 2678 | animdrv.c | func_80043ca4 | medium | 308 | yes | 100 | 1 | 8a7e266 | Same shape as func_80043b90; startTime += now - pause time (OSTime 64-bit), matched first build |
| 2679 | animdrv.c | animPoseGetGroupIdx | medium | 316 | yes | 100 | 3 | e86b3dd | modelled on animPoseGetAnimBaseDataPtr; declaring count before group, assigning after, fixed registers |
| 2680 | animdrv.c | animPoseGetShapeIdx | medium | 316 | yes | 100 | 1 | 9fc1312 | same as animPoseGetGroupIdx with shapes/shapeCount, stride 0xa8; matched first build |
| 2681 | animdrv.c | textureGroupEntry | medium | 320 | incomplete | 99.62 | 6 | wip/textureGroupEntry e8919be | register-only diff: free-slot pointer in r29 vs r27; free-slot search as static inline with out pointer gave the branch shape |
| 2682 | animdrv.c | animSetMaterial_ChangeTexture | medium | 324 | incomplete | 95.99 | 6 | wip/animSetMaterial_ChangeTexture 6585dcc | enum-like raw int args via function-pointer casts on GXLoadTexObj/GXSetTexCoordGen2; left: reversed index layerIds[count-i-1] codegen (add+lwz -4) and register order; variants hit cap |
| 2683 | animdrv.c | animGroupBaseAsync | medium | 328 | functionally complete | 99.76 | 5 | wip/animGroupBaseAsync 0222516 | static inline name lookup; only the two loop increments are swapped: try 'entry += 0x20, i += 0x20' in the for header |
| 2684 | animdrv.c | animPoseGetGroupIdxSubname | medium | 328 | yes | 100 | 1 | 0528d36 | copy of animPoseGetGroupIdx; strlen of subname read before groupCount, suffix compare with strncmp; header prototype added |
| 2685 | animdrv.c | animPoseWorldMatrixEvalOn | medium | 340 | yes | 100 | 2 | 97872b1 | uninitialised u8 type for switch (coalesces into animPoseId register); added AnimPose 0x17C/0x180 fields |
| 2686 | animdrv.c | animPoseWorldPositionEvalOn | medium | 340 | yes | 100 | 1 | 1426e6e | sibling of animPoseWorldMatrixEvalOn; flag 0x40, worldPositions at 0x174, count at 0x178 |
| 2687 | animdrv.c | animPoseSetAnim | medium | 392 | yes | 100 | 3 | fd79c94 | returns s32 (header changed, curAnimIndex s32); needed dont_inline to keep func_80042ec8 call |
| 2688 | animdrv.c | animGroupEntry | medium | 412 | yes | 100 | 1 | 3ed358b | matched first build: inline free-slot finder like textureGroupEntry, refCnt++ passed as fileAllocf arg |
| 2689 | animdrv.c | evalProc | medium | 444 | yes | 100 | 3 | 6d7c66f | local overlay structs; worldPositions base in local then indexed store per component via Vec3 temp; 1.0f chain assign |
| 2690 | animdrv.c | animPaperPoseRelease | medium | 516 | yes | 100 | 3 | af26b88 | inline get-ptr + release helper; texGroup declared before animGroup fixed r29/r30; header return type s32 to void |
| 2691 | animdrv.c | animPoseSetLocalTime | medium | 520 | functionally complete | 99.15 | 3 | wip/animPoseSetLocalTime 54d0d16 | register swap only (work ptr r30 / pose r31 swapped); inlined animTimeGetTime, (u64)(16.666666f*time), added OSTime unknown_0x90 to AnimPose |
| 2692 | animdrv.c | animPoseSetEffectAnim | medium | 540 | functionally complete | 99.15 | 3 | wip/animPoseSetEffectAnim 654105e | animPoseSetAnim body inlined by hand under dont_inline (keeps func_80042ec8 as call); only register numbering differs for effect id/pose |
| 2693 | animdrv.c | animInit | medium | 564 | yes | 100 | 6 | 3505a74 | table store written as *(f32*)((u32)table + i*sizeof(f32)) keeps the i*4 offset register; AnimWork fields 0xe8-0x100 and 0x10c added |
| 2694 | animdrv.c | func_8004caec | medium | 580 | yes | 100 | 6 | a18d176 | cap reached; if/else was if-converted, fix is else-if chain (flags&4/&1) and wrapT declared before wrapS (final form not build.py-tested); added GXTlutObj/TLUT prototypes, GXInitTexObjLOD filters u32 |
| 2695 | animdrv.c | func_8004cd30 | medium | 632 | yes | 100 | 1 | 3e2db32 | same shape as func_8004caec plus a linearMin arg calling GXInitTexObjFilter; added that prototype to gx.h; matched first build |
| 2696 | animdrv.c | animPoseSetPaperAnim | medium | 636 | yes | 100 | 5 | 626f619 | inline checked-pointer helper; dont_inline around func_80042ec8; named pose fields 0x90/0x9c |
| 2697 | animdrv.c | animPoseSetPaperAnimGroup | large | 692 | yes | 100 | 2 | fe95886 | inline checked-pose helper; dont_inline on animPaperPoseGetId kept the call |
| 2698 | animdrv.c | animPoseDrawShape | large | 852 | functionally complete | 98.80 | 3 | wip/animPoseDrawShape df65536 | functionally complete: register numbering only; inline paper-pose buffer setup around animPoseMain |
| 2699 | animdrv.c | func_8004d96c | large | 880 | yes | 100 | 8 | 174063a | pose = &wp->poses[id] after checked call; paper-pose update as inline taking pose, buffer setup as nested inline taking AnimPoseData |
| 2700 | animdrv.c | dispProc | large | 948 | functionally complete | 98.12 | 3 | wip/dispProc 3aa904d | registers fixed by local decl order mtx, smooth, ofs; left: 0.04 lerp constant goes to f0 instead of f2 in the 3x3 smoothing block (try other lerp form) |
| 2701 | animdrv.c | animPoseAutoRelease | large | 996 | yes | 100 | 8 | 9234c2c | inlined release helper; manual paper-release body, handwritten outer pose check, group/texGroup declared after pose, p local in loop fixed cmpw order and r28/r29 |
| 2702 | animdrv.c | animPoseRelease | large | 1012 | functionally complete | 99.74 | 3 | wip/animPoseRelease 11450c5 | Same body as animPoseAutoRelease's inline; header return type s32->void; only group/texGroup register swap (r29/r30) in both release paths left |
| 2703 | animdrv.c | materialProc | large | 1184 | yes | 100 | 7 | 77cc830 | stmw needed optimize_for_size pragma; by-value Vec3 cast; separate first-slot result and mixed !first / first==0 index |
| 2704 | animdrv.c | pushGXModelMtx_JointNode__ | large | 1348 | yes | 100 | 5 | d6749d2 | Hand draft (m2c fails on jump table); truthiness tests (if (x)) gave fcmpu field-first where x != 0.0f did not; original keeps odd 1.0f == sz condition |
| 2705 | animdrv.c | pushGXModelMtx_TransformNode__ | large | 1384 | yes | 100 | 2 | c198aaf | modelled on JointNode; scale/rotate pivot blocks, 8-case flag switch; only jumptable case labels differed in fdiff |
| 2706 | animdrv.c | animPoseSetEffect | large | 1412 | incomplete | 99.58 | 8 | wip/animPoseSetEffect de4ea6c | register-only diff left (pose r31 vs effect id r30); helpers: animPaperPoseRelease and animPoseSetMaterialLightFlagOn/Off inlined, new inline for the paper pose entry |
| 2707 | animdrv.c | animSetMaterial_Texture | large | 1644 | incomplete | 98.80 | 8 | wip/animSetMaterial_Texture 40f8768 | jump table so no m2c draft; variants fixed switch and index forms; first-loop register order and one lwzx/add order remain |
| 2708 | animdrv.c | _animPoseDrawMtx | large | 1888 | functionally complete | 99.98 | 7 | wip/_animPoseDrawMtx 8d311e2 | reused animDrawPoseMain inline (moved earlier); locals declared data,animData,param3,param4 then assigned; separate stage copy of xluStage; header prototype added |
| 2709 | animdrv.c | animPoseDrawMtx | large | 1928 | yes | 100 | 8 | 01d6da2 | inlines: alloc helper must recompute pose data per field (gives addi/lwzx); animSetPaperTexObj auto-inlined by ipa; only pool labels left |
| 2710 | relf_01.c | func_80c45c78 | small | 116 | incomplete | 96.38 | 4 | wip/func_80c45c78 a41aa7a | string pool base only |
| 2711 | relf_01.c | func_80c45dd4 | small | 128 | incomplete | 98.12 | 4 | wip/func_80c45dd4 d103e9a | float pool only |
| 2712 | relf_01.c | func_80c46d94 | small | 128 | incomplete | 81.66 | 4 | wip/func_80c46d94 5e15aa8 | pool only |
| 2713 | relf_01.c | func_80c47530 | medium | 132 | incomplete | 90.55 | 4 | wip/func_80c47530 f2372ee | gave up at 4/6: split cuts string pool; literals only differ by pool base |
| 2714 | relf_01.c | func_80c45bdc | medium | 144 | incomplete | 99.99 | 4 | wip/func_80c45bdc 8c0024a | gave up at 4/6: 100% by objdiff but wrong value: code 100% but data lbl_80cf9268 (0x160, ~60 relocs) and lbl_80cacbe0 must be defined in unit for value check; needs data work |
| 2715 | relf_01.c | func_80c45d3c | medium | 152 | yes | 100 | 1 | 84b05cd | plain loop over name table |
| 2716 | relf_01.c | func_80c45e90 | medium | 296 | yes | 100 | 1 | 18cbeee | m2c draft matched first build |
| 2717 | relf_01.c | func_80c45fb8 | medium | 400 | yes | 100 | 5 | 4ef201c | switch(a) gave beq/b layout; only magic double pool label differs |
| 2718 | relf_01.c | func_80c46148 | medium | 164 | incomplete | 89.88 | 6 | wip/func_80c46148 1523c7b | single-case switch fixed branch shape; f0/f1 scheduling and store order differ |
| 2719 | relf_01.c | func_80c461ec | medium | 172 | incomplete | 87.67 | 6 | wip/func_80c461ec 8481699 | register numbering f0/f1 swap, early-return shape |
| 2720 | relf_01.c | func_80c46298 | medium | 408 | functionally complete | 99.61 | 3 | wip/func_80c46298 f584f95 | register numbering only; p stride via s32* cast |
| 2721 | relf_01.c | func_80c46430 | medium | 148 | yes | 100 | 1 | 643db1f | m2c draft, overlay struct for npc+0x44 |
| 2722 | relf_01.c | func_80c464c4 | medium | 144 | yes | 100 | 1 | 3256134 | straight match from m2c draft |
| 2723 | relf_01.c | func_80c465b0 | medium | 152 | yes | 100 | 1 | 9b392cc | struct loop, matched first build |
| 2724 | relf_01.c | func_80c46648 | large | 808 | yes | 100 | 1 | 2de357a | m2c draft matched first build |
| 2725 | relf_01.c | func_80c46970 | medium | 256 | yes | 100 | 3 | 11a6b43 | needed ok flag var for range assert |
| 2726 | relf_01.c | func_80c46a70 | medium | 184 | yes | 100 | 1 | 541fd5a | straight match, same pattern as func_80c46970 |
| 2727 | relf_01.c | func_80c46b28 | medium | 344 | yes | 100 | 1 | c82e809 | switch on 7 cases, matched first build |
| 2728 | relf_01.c | func_80c46c80 | medium | 276 | yes | 100 | 2 | e74702a | jumptable label only; plain switch with string offsets |
| 2729 | relf_01.c | func_80c46e14 | medium | 240 | yes | 100 | 5 | 242c896 | switch with cases 0,1 gave the bge/b shape |
| 2730 | relf_01.c | func_80c46f28 | medium | 156 | yes | 100 | 1 | 7ab457b | straightforward 4 evtGetFloat |
| 2731 | relf_01.c | func_80c47098 | medium | 632 | functionally complete | 99.94 | 3 | wip/func_80c47098 60bc7b6 | m2c draft; add operand order r3,r30 left, pool label only |
| 2732 | relf_01.c | func_80c47310 | medium | 268 | functionally complete | 99.85 | 3 | wip/func_80c47310 2e905cc | only f29/f30 numbering of fmadds result differs |
| 2733 | relf_01.c | func_80c4741c | medium | 192 | yes | 100 | 2 | 29127f7 | effSetName takes func_800acc54 result as first arg |
| 2734 | relf_01.c | func_80c475b4 | medium | 208 | incomplete | 88.00 | 5 | wip/func_80c475b4 cc9807f | gave up at 5/6: if-chain beat switch; only string-pool base addressing differs |
| 2735 | relf_01.c | func_80c47684 | medium | 208 | yes | 100 | 3 | 45525b3 | if-chain on character instead of switch |
| 2736 | relf_01.c | func_80c47754 | medium | 180 | yes | 100 | 2 | 23da21d | matched on attempt 2; earlier finish timed out |
| 2737 | relf_01.c | func_80c47870 | large | 680 | yes | 100 | 7 | 3289236 | by-value GXColor temps; cast GXSetChanMatColor to by-value signature |
| 2738 | relf_01.c | func_80c47b18 | large | 948 | yes | 100 | 8 | d5d8c30 | s32 locals with u8 casts avoid extsb; only pool label name differs |
| 2739 | relf_01.c | func_80c47f50 | medium | 484 | incomplete | 98.35 | 6 | wip/func_80c47f50 d18aa34 | addi r4 scheduling differs after flags store; needed 3-arg spsndSFXOn_3D with f32 |
| 2740 | relf_01.c | func_80c48188 | medium | 388 | incomplete | 98.97 | 6 | wip/func_80c48188 9f6f8e0 | only diff is one extra dead b in switch dispatch |
| 2741 | relf_01.c | func_80c4830c | medium | 132 | yes | 100 | 2 | 0a7284d | string pool offsets, needed prototype |
| 2742 | relf_01.c | func_80c483f8 | medium | 188 | yes | 100 | 4 | 89270c4 | u8 local with (s32) compare, (s8) cast |
| 2743 | relf_01.c | func_80c484b4 | medium | 208 | yes | 100 | 2 | bfe70d6 | if-chain on s8 instead of switch |
| 2744 | relf_01.c | func_80c48584 | medium | 208 | yes | 100 | 1 | 3874707 | same shape as func_80c484b4 |
| 2745 | relf_01.c | func_80c48734 | medium | 168 | functionally complete | 98.69 | 4 | wip/func_80c48734 cfe4ee9 | register numbering only; pane boundary indexing needed MarioPaneBoundary .min plus raw float index |
| 2746 | relf_01.c | func_80c48390 | small | 104 | yes | 100 | 2 | 722d63f | retry after pool filled |
| 2747 | relf_01.c | func_80c48654 | small | 104 | yes | 100 | 1 | a511c7a | retry after pool filled |
| 2748 | relf_03.c | _prolog | huge | 16916 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2749 | relf_03.c | func_80c89074 | huge | 8856 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2750 | relf_03.c | func_80c8fae8 | huge | 6588 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2751 | relf_03.c | func_80c91964 | huge | 4564 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2752 | relf_03.c | func_80c94268 | huge | 3144 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2753 | relf_03.c | func_80c965a4 | huge | 20476 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2754 | relf_03.c | func_80c9b8b8 | huge | 3356 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2755 | relf_03.c | func_80c9e0a0 | huge | 2420 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2756 | relf_03.c | func_80c9f470 | huge | 2952 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2757 | relf_03.c | func_80ca151c | huge | 3196 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2758 | relf_03.c | func_80ca4720 | huge | 2740 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2759 | relf_03.c | func_80ca53a0 | huge | 2508 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2760 | relf_03.c | func_80ca70ac | huge | 3988 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2761 | relf_02.c | func_80c4e900 | huge | 2304 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2762 | relf_02.c | func_80c57980 | huge | 2396 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2763 | relf_02.c | func_80c5f7fc | huge | 2428 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2764 | relf_02.c | func_80c61614 | huge | 6148 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2765 | relf_02.c | func_80c64400 | huge | 5488 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2766 | relf_02.c | func_80c68240 | huge | 6160 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2767 | relf_02.c | func_80c6d894 | huge | 6472 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2768 | relf_02.c | func_80c6f2a8 | huge | 12528 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2769 | relf_02.c | func_80c78fe8 | huge | 3152 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2770 | relf_02.c | func_80c7caec | huge | 3632 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2771 | relf_02.c | func_80c7ed74 | huge | 3136 | deferred | - | 0 | - | huge (over 2,044 B): stub left |
| 2772 | relf_02.c | func_80c487dc | medium | 356 | incomplete | 86.57 | 6 | wip/func_80c487dc c4891ec | local const array copy from rodata, order of evtGetValue vs copy and branch layout unresolved |
| 2773 | relf_02.c | func_80c48940 | small | 80 | yes | 100 | 4 | 84e8d16 | position.z, rodata table extern |
| 2774 | relf_02.c | func_80c48990 | large | 668 | functionally complete | 99.94 | 3 | wip/func_80c48990 2525619 | fabsf fixes frsp; one fnmsubs operand order left |
| 2775 | relf_02.c | func_80c48c2c | small | 92 | yes | 100 | 1 | 0275426 | matched first try |
| 2776 | relf_02.c | func_80c48c88 | medium | 472 | yes | 100 | 3 | b9d71f0 | str base then += offset fixed reg alloc |
| 2777 | relf_02.c | func_80c48e60 | medium | 348 | yes | 100 | 1 | c4f75b2 | matched first build; evtSetValue with string ptr, float via s32 cast |
| 2778 | relf_02.c | func_80c48fbc | medium | 236 | yes | 100 | 1 | 5158f19 | straightforward string compare chain |
| 2779 | relf_02.c | func_80c490a8 | small | 104 | yes | 100 | 2 | dd95ac8 | ordering fixed with local |
| 2780 | relf_02.c | func_80c49110 | small | 108 | yes | 100 | 2 | d7b3bba | matched first try |
| 2781 | relf_02.c | func_80c4917c | small | 124 | yes | 100 | 1 | 88cfb0c | matched first try |
| 2782 | envdrv.c | func_80064a68 | medium | 144 | yes | 100 | 3 | 6433a2e | exact on re-measure |
| 2783 | relf_02.c | func_80c491f8 | medium | 272 | functionally complete | 99.56 | 5 | wip/func_80c491f8 07f97b5 | struct overlay, locals declared in reverse; fp/seven reg swap remains |
| 2784 | relf_02.c | func_80c49308 | small | 104 | incomplete | 84.62 | 4 | wip/func_80c49308 e250727 | compare result scheduling differs; used !(z<1150) |
| 2785 | relf_02.c | func_80c49370 | tiny | 44 | yes | 100 | 4 | 033809f | float hoisted above call (psq f31 save); could not stop it |
| 2786 | relf_02.c | func_80c4939c | small | 76 | yes | 100 | 2 | 1a1d7f5 | simple evt, offset cast |
| 2787 | relf_02.c | func_80c493e8 | tiny | 64 | yes | 100 | 1 | b0aa9f3 | easy |
| 2788 | relf_02.c | func_80c49428 | tiny | 48 | yes | 100 | 1 | 060396b | easy |
| 2789 | relf_02.c | func_80c49458 | medium | 152 | functionally complete | 98.03 | 3 | wip/func_80c49458 8cf9a14 | only register numbering differs; loop over global struct |
| 2790 | relf_02.c | func_80c494f0 | small | 128 | yes | 100 | 1 | b4837c3 | pool array base, easy |
| 2791 | relf_02.c | func_80c49570 | medium | 140 | yes | 100 | 1 | 8d75e0c | straightforward event cmd |
| 2792 | relf_02.c | func_80c495fc | medium | 140 | incomplete | 89.83 | 6 | wip/func_80c495fc fc0ac7c | pane boundary index codegen: MWCC strength-reduces pane*8 and pane*2+1 into one add/lfs 0x4; original keeps separate shifts |
| 2793 | relf_02.c | func_80c49688 | small | 104 | yes | 100 | 1 | 7ddc5da | straight match |
| 2794 | relf_02.c | func_80c496f0 | small | 80 | yes | 100 | 1 | 1051147 | straight match |
| 2795 | relf_02.c | func_80c49740 | small | 124 | yes | 100 | 1 | 8c540c7 | straight match |
| 2796 | relf_02.c | func_80c497bc | medium | 272 | yes | 100 | 3 | d53d7d4 | i declared before p fixed regs |
| 2797 | offscreen.c | offscreenNameToId | medium | 176 | yes | 100 | 4 | b9a80ae | retry: used master's lbl_803245c8 pool offsets; only diff is wp symbol name |
| 2798 | shadowdrv.c | shadowCharShadowDisp_Projection | large | 1068 | functionally complete | 99.89 | 8 | wip/shadowCharShadowDisp_Projection-2 8b78e4e | wip reapplied; only f27/f28 swap of k1/k2 left, GOOD-ENOUGH |
| 2799 | imgdrv.c | func_80075554 | large | 1516 | incomplete | 99.91 | 14 | wip/func_80075554-2 fa1f09f | retry: tlut args written as (x != -1 ? 1UL : 0UL) fixed arg register order; header got real prototypes for func_80075554/func_80075b40 |
| 2800 | animdrv.c | animPoseRelease | large | 1012 | yes | 100 | 8 | ce3af58 | Paper-path group release needs block-local TextureGroup/AnimGroup pair (tex declared first) in its own inline; header return s32->void |
| 2801 | camdrv.c | cam3dMain | large | 4688 | incomplete | 99.65 | 19 | wip/cam3dMain-2 56b4aae | gave up at 19/20: Rebuilt from wip on current header (padding split only, casts for named fields); fixed stack order via inline dest copy, 64-bit tick math, atan2 float inline, separate zoom locals; left: float/volatile register allocation (decl-order search found nothing) and rodata offsets from undecompiled neighbours |
| 2802 | camdrv.c | camMain | large | 1260 | functionally complete | 99.90 | 8 | wip/camMain-2 33ac82c | Retry from wip 99.84%; cos/amp split into locals fixed fsubs reg; last diff is f1/f2 swap of cos result vs targetDistance reload in ortho shake block |
| 2803 | animdrv.c | animPoseEntry | large | 2380 | incomplete | 94.66 | 19 | wip/animPoseEntry 378f6ae | gave up at 19/20: huge; testAlloc inlined 1 recursion level via macro + dont_inline; opt_common_subs/opt_loop_invariants off fix wp reloads and non-ctr loop; left: pose/releaseType register swap (r29/r31) and assert beq+b shape |
| 2804 | fadedrv.c | fadeEntry | large | 2040 | incomplete | 99.58 | 14 | wip/fadeEntry-2 d4165dc | gave up at 14/14: retry: original keeps wp+8 as a phi base and adds 0x90/0x120; ours folds into wp+0x98/0x128 (2 lines); tried entries+2, entries+=2, per-branch release, no entries var |
| 2805 | fadedrv.c | fadeMain | large | 2272 | yes | 100 | 5 | d9db099 | no m2c draft (jump tables); local FadeMainEntry overlay; arg arrays are [10]; pCurData set before args |
| 2806 | fontmgr.c | FontDrawMessageMtx | large | 1928 | incomplete | 99.26 | 14 | wip/FontDrawMessageMtx-2 1150fd6 | edge/color helpers inlined; defined pooled .data arrays (colors, pitch, scale) in-unit; red via sdata2 bytes; remaining: edge-block stack slot order, fontColor byte reads via reg, pool/symbol names |
| 2807 | fontmgr.c | _JUTFont_DrawPos | large | 1192 | incomplete | 74.41 | 14 | wip/_JUTFont_DrawPos-2 f1bd6a6 | fixed floats (2.0/1.0 not 1.0/0.5), HSV2RGB is GXColor by value; scale-1.0 inline param keeps fmuls; still reg alloc one GPR short and stack slot order mirrored |
| 2808 | camdrv.c | camInit | large | 1020 | functionally complete | 99.06 | 4 | wip/camInit-2 0938795 | Vec3 compound literal with f32 t = tan, zero local; 47.8% earlier was struct/header drift; only pool labels differ |
| 2809 | fontmgr.c | FontGetMessageWidthLine | large | 848 | incomplete | 96.66 | 14 | wip/FontGetMessageWidthLine-2 c0832bc | fontFindWidth inline reused; implicit float->u16 needs explicit casts (-W error) which force early clrlwi; original defers u16 clipping; 16 variants tried, best 28 diff lines |
| 2810 | camdrv.c | func_8005885c | large | 696 | yes | 100 | 2 | 6ce5754 | fixed by passing fog GXColor by value (master gx.h) and adding real GXGetScissor prototype |
| 2811 | fontmgr.c | HSV2RGB | medium | 496 | incomplete | 67.70 | 10 | wip/HSV2RGB-2 ffdb557 | pool via /256.0f and s-before-v order fixed float ops; prologue scheduling (mr r31 placement) remains |
| 2812 | fontmgr.c | JUTFont_CodeToGlyph | medium | 368 | incomplete | 93.70 | 10 | wip/JUTFont_CodeToGlyph-2 8b1f55b | register shift: extra reg holds pfh separately from blk (likely loop not using ctr); hi byte via union loads late; variants tried but ranking output lost |
| 2813 | animdrv.c | animGroupBaseAsync | medium | 328 | functionally complete | 99.68 | 6 | wip/animGroupBaseAsync-2 795f2f9 | good-enough: only stack-buffer order and loop increment order differ; likely fix: declare searchName before entryName and write entry += 0x20 before i += 0x20 |
| 2814 | animdrv.c | textureGroupEntry | medium | 320 | functionally complete | 99.62 | 8 | wip/textureGroupEntry-2 efabe20 | needed msl/stdio include; free-slot inline helper; group reg r29 vs r27 in free path only |
| 2815 | fontmgr.c | FontDrawStart | medium | 224 | incomplete | 72.62 | 10 | wip/FontDrawStart-2 cd64bfa | inline helper with Vec3 by value reproduces stack copy; extra saved reg (r30) remains, color read order differs |
| 2816 | fontmgr.c | FontDrawColor | medium | 156 | incomplete | 38.15 | 10 | wip/FontDrawColor-2 6fac6b7 | cap: original loads all color bytes up front (two reads each, r31 holds r); struct-copy/field/prod-first shapes all schedule loads differently |
| 2817 | fontmgr.c | func_801a2ec4 | tiny | 48 | yes | 100 | 5 | 1d9b658 | UNKNOWN_FUNCTION(void) prototype blocked params; header now takes (s32, void *) |
| 2818 | mario_hit.c | func_80131ee8 | large | 1832 | functionally complete | 99.90 | 11 | wip/func_80131ee8-2 c7436d1 | only e's middle temp (f4 vs f27) in angle block plus string-pool offset 0x1e short from earlier stubs; ~50 variants of decls/init/angle/sc forms did not move it |
| 2819 | system.c | fsort | large | 1456 | yes | 100 | 4 | 4bc41a9 | TTYD fsort adapted; lo/hi/gt/tail/p must be function-local statics (no alias reloads); k signed, (s32)n shift |
| 2820 | parse.c | parseGet1Next | large | 840 | functionally complete | 99.71 | 5 | wip/parseGet1Next-3 0e926bf | Return type is s32 (result multiplied); header changed, parseTagGet1 uses != 0; remaining diff is out/j register swap in string cases |
| 2821 | mario.c | marioInit | large | 788 | incomplete | 99.22 | 6 | wip/marioInit-2 a9a1d19 | gave up at 6/14: code identical to original; only diffs are .rodata offsets (Vec3 consts at 0x18 vs 0x120) and string pool, because earlier mario.c rodata (name strings + one Vec3) is not decompiled yet; fixed scale floats 0.8/2.0 |
| 2822 | parse.c | getTag | medium | 132 | functionally complete | 99.55 | 6 | wip/getTag-2 74a5848 | register-only: lbz into r0 vs r4 for char c; build cap reached on first new build |
| 2823 | gxsub.c | gxsubDrawQuadGradient | medium | 536 | incomplete | 88.88 | 10 | wip/gxsubDrawQuadGradient-2 778e0c9 | colour bytes loaded into u8 locals once (declared start-first) fixes r30/r31; remaining: lbz scheduling and lis r4 vs r3 for the FIFO pointer |
| 2824 | dispdrv.c | func_8005bd04 | medium | 468 | yes | 100 | 8 | ef1964c | GXColor locals initialised to 0xff (struct copy) and full DispUnkWork layout fixed it |
| 2825 | lightdrv.c | lightInit | medium | 436 | incomplete | 97.94 | 10 | wip/lightInit-2 91fdeb5 | retry: wip form ~97.9%; remaining diff is instruction scheduling around strcpy/colour stack stores; macro/pointer variants gained 3 lines only in-context |
| 2826 | treasuremap.c | func_8019beb4 | medium | 360 | yes | 100 | 2 | a235c9e | retry: same code as earlier attempt; only stringBase label diffs, pool offsets equal; earlier 99.41% likely from other functions' strings sharing the pool |
| 2827 | itemdrv.c | itemTypeNameToId | medium | 344 | functionally complete | 99.97 | 4 | wip/itemTypeNameToId-2 6dedfe3 | Only string-pool offset differs (0xb6 vs 0x2a5); depends on strings of stubbed earlier functions in itemdrv.c |
| 2828 | fontmgr.c | _JUTFont_DrawPos | large | 1192 | incomplete | 75.97 | 22 | wip/_JUTFont_DrawPos-3 13317e9 | Removing the outer inline wrapper fixed the stack layout (hsv/temps order) and early 1.0f load; float defs ordered u,w,h,ws,hs,v fixed FP regs; same instruction set now, only GPR allocation differs (orig uses r15-r31, one more saved reg; x in r29, t0/hue in r31/r30). Header: HSV2RGB now GXColor(GXColor), _JUTFont_DrawPos prototyped. |
| 2829 | fontmgr.c | HSV2RGB | medium | 496 | yes | 100 | 12 | 1519d49 | GXColor by value in/out; h=360*r/256, s before v fixed order |
| 2830 | fontmgr.c | FontDrawStart | medium | 224 | incomplete | 95.89 | 18 | wip/FontDrawStart-3 f89a2a5 | inline helper with u8 r/g/b/a locals fixes color regs; remaining regalloc of Vec3 scale copy and alpha div temps, not fixed by param order or statement order |
| 2831 | fontmgr.c | FontDrawColor | medium | 156 | yes | 100 | 13 | 24cf200 | by-value-like param: __restrict on GXColor* lets loads hoist above fontColor stores; struct copies byte-wise |
| 2832 | mapdrv.c | mapSetMaterialTev | large | 10212 | incomplete | 98.33 | 8 | wip/mapSetMaterialTev-2 de31459 | gave up at 8/20: Revived parked wip/mapSetMaterialTev on current master (same 98.33%): real header signature, shadowdrv u32/f32* results cast at call (GXColor via fn-pointer cast), u32 casts for GX args; rest is register allocation shifted by one, rodata table offset 0x20 vs 0x58, stack temps 4 bytes off |
| 2833 | mapdrv.c | mapLoad | large | 8840 | incomplete | 71.35 | 2 | wip/mapLoad-2 6ee81da | gave up at 2/20: revived parked 11f7d44 onto master: lightEntry/mapLoad/Sub2 header decls, wii/arc.h types + local ARCOpen decl; 71% not 93.5% because mapSearchDmdJointSub2 is still a stub on master so MWCC cannot inline its 16 copies (parked branch defined it); decompile Sub2 on master first, then rebuild |
| 2834 | mapdrv.c | mapSearchDmdJointSub2 | large | 1040 | yes | 100 | 2 | c45f44b | ported wip body (recursion inlined by MWCC); mapdrv_c_string_order helper fixed the 0x1b9 pool offset of "/" |
| 2835 | mapdrv.c | mapLoad | large | 8840 | incomplete | 99.67 | 20 | wip/mapLoad-3 9a452e8 | Recursive Sub/Sub2/GetJointsSub/EntrySub copies come from MWCC inlining automatically; fixed by inline mapSearchDmdJoint wrapper (Sub2 path-buffer stack order), inline paper-amb reset (GXColor copy from global), 2nd switch case 20 for the stage check, first 4 chunk searches as inline fn (last 2 macro: all 6 inline exceeds MWCC inline limit and disables all inlining). Left: register numbering around ARC handle/fileInfo, sdata symbol names (+N addends), pool labels. |
| 2836 | mapdrv.c | mapSetMaterial | large | 1800 | incomplete | 99.99 | 13 | wip/mapSetMaterial-2 f1e95c0 | gave up at 13/14: revived parked body on current master: GXInitTexObjLOD arg order, inline texNameToId helper, TPLGet entry kept, no light/entry/table/name locals + decl order via variants; only .rodata offsets remain (wrapTbl/lightIds/dir sit in the lbl_80328d08 block after statics of undecompiled mapSetMaterialTev etc. and before mapSetMaterialLight's statics, which master reads via extern lbl_80328d98) |
| 2837 | mapdrv.c | _mapDispMapObj | large | 1588 | functionally complete | 99.88 | 4 | wip/_mapDispMapObj-2 7740e3c | revived on current master; mapTestXLU really takes 3 alpha bytes (cast at call), if/else for isOpaque; remaining r27/r31 swap in the 0x80 loop + pool offset |
| 2838 | mario.c | marioReInit | large | 2140 | incomplete | 95.43 | 17 | wip/marioReInit-2 4a731c9 | gave up at 17/20: revived 73f4f40 on current master: struct moved up, u32 flag args, s32 extsb locals, marioWork.* in effect loop, restore order, no CSE of wp+0xd0c, id0 declared first; left: spill choice (save18/id7 vs id1/id2) and loop register order |
| 2839 | seq_load_sub.c | loadMain | large | 4468 | yes | 100 | 15 | 028ad96 | huge state machine; needed unit-defined data (temp .bss defs) for the r31 data-base register, per-case block-scoped str local for string-pool base register, pressed-before-held decl order, str assigned inside fileAsyncf arg, x/4.0f for fmadds order |
| 2840 | seq_load_sub.c | func_8017e880 | large | 9296 | incomplete | 99.65 | 18 | wip/func_8017e880 28f3c43 | gave up at 18/20: full decomp, structure/data/strings match; left: FP register rotation (130.0/ly/w), gradient arg scheduling, copy-angle int->float temp slot parity, 4 commutative operand-order lines |
| 2841 | mario.c | marioReInit | large | 2140 | incomplete | 95.43 | 18 | wip/marioReInit-3 0aed2cf | gave up at 18/20: scale pair fixed to 0.8f/2.0f |
| 2842 | animdrv.c | animPoseRefresh | large | 2216 | yes | 100 | 8 | afad34d | testAlloc inlined 3 levels; plain call gave 2, an inline wrapper returning testAlloc gives the original depth; named AnimPose 0x50-0x74 buffers |
| 2843 | animdrv.c | renderProc | large | 3420 | incomplete | 89.74 | 14 | wip/renderProc 7bc0fad | gave up at 14/20: Structure, calls and GX fifo writes match (u16 index pointers +1, fixed-address fifo variable so wp hoists, 8 texcoord arrays). Left: register allocation driven by the unrolled inner texcoord loop, where the original computes texMap[count-k-1] indices as values (lbzx) while ours folds -1 into lbz; this leaves polyCount unspilled and shifts spill slots by 4 |
| 2844 | animdrv.c | renderProc | large | 3420 | incomplete | 90.27 | 18 | wip/renderProc-2 3ec99d9 | gave up at 18/20: Second pass: tried a u32 index cast, a separate idx local, a 1-based k loop and texCount + ~k to make texMap[count-k-1] use lbzx like the original. None matched (u32 and ~k give lbzx but with a different index computation and frame; 1-based is worse). Kept the 426-line state; register allocation still differs |
| 2845 | msgdrv.c | msgAnalize | large | 6800 | incomplete | 97.52 | 14 | wip/msgAnalize 4cece8a | gave up at 14/20: huge text parser; structure, calls, floats and stack layout match (frame 0x380); remaining: GPR allocation (hoisted constants get low regs instead of r26-r31, user vars shifted) and the R-tag 'skip' local not spilled to 0x240; 120+ declaration orders tried via variants |
| 2846 | msgdrv.c | msgDisp | large | 3276 | incomplete | 95.36 | 20 | wip/msgDisp 18ff15a | gave up at 20/20: jump-table switch on cell code; FontDrawColor declared by value locally, saved/iconCol as block locals, inline helper for the faded icon colour, line pointer as (s32*)sp + idx + 0x3c11 for lwzux; left: dx/angle FPR swap (f14/f16), white colour stack slot (0x8 + copy), icon y-check add order, line offset form |
| 2847 | msgdrv.c | msgWindow_Main | large | 2060 | yes | 100 | 4 | e6ba1a0 | no m2c draft (jump table); written from asm; inner msgMain switch needed an empty case 3 for the original compare tree; talk-pose block as a static inline taking speakerSp fixed r30/r31; 400 + -(f32)priority for fneg/fadds |
| 2848 | msgdrv.c | msgWindow_disp | large | 2024 | incomplete | 98.25 | 14 | wip/msgWindow_disp-2 2cf10e9 | gave up at 14/14: full body from asm (no m2c draft: jump tables); header msgDisp s32 / msgDispKeyWait(WindowEntry*); left: r29/r30 swap of window vs keyWait, fog/GXColor stack slots (0x10 vs 0x18), fmadds operand order partly fixed by /2.0f |
| 2849 | msgdrv.c | selectWindow_Main | large | 996 | yes | 100 | 10 | 06d8c34 | ported parked wip body onto master's MsgWindowView plus a MsgSelSpeakerView overlay; inline key helpers; 400.0f constant; only label-name diffs left |
| 2850 | msgdrv.c | selectWindow_Disp | medium | 568 | incomplete | 98.53 | 10 | wip/selectWindow_Disp-2 18fc9e6 | gave up at 10/10: cap reached; left: stack slots of fog/colour copy (fog 0xc vs 0x10, colour 0x10 vs 0x8) not moved by declaration order; ItemBox called via cast for its 7th float arg 30.0; msgDisp header prototyped; local f32 y for selY lerp |
| 2851 | hud.c | hudDisp | large | 3612 | incomplete | 99.38 | 13 | wip/hudDisp ea7c484 | gave up at 13/20: huge; inline number helper (own Mtx pair+colour per call), per-section float locals, TEMPORARY string-order and rodata-order helpers for pool offsets, iconNumberDispGx colour by value (header); left: wp/pool-base r30/r29 swap, one r3/r4 load, shared colour initializer labels |
| 2852 | hud.c | func_8019b0dc | large | 3496 | incomplete | 98.87 | 16 | wip/func_8019b0dc c8a1919 | gave up at 16/20: near-miss, register-only left: fade/width get f22/f23 instead of f18/f19 in the two button-guide blocks (decl order, inline wrappers, var reuse all tried), block-3 temp regs, plus sousa_ string pool offset (goes away on top of wip/hudDisp's hud_c_string_order). Fixed by: case 0 in the box switch, inline GXColor wrappers (stack order), explicit off counter, /2.0f, split sw/sh |
| 2853 | framedrv.c | func_8006a3ac | large | 2544 | incomplete | 99.98 | 19 | wip/func_8006a3ac d237b80 | gave up at 19/20: huge wire-frame draw; FrameLine struct + header fields; string-order helper for pool; GXColor compound literal by value; block-scoped p/q; clamp maxima as variables (m1/m2), decl order width,m2,speed,m1 fixed float regs; only mapName r23 vs r24 left (tried decl orders, block decl, inline, char*) |
| 2854 | framedrv.c | func_80069b8c | large | 1572 | yes | 100 | 14 | 0b94464 | revived from 81.69% wip; fixed: GXColor/Vec3 by-value inline wrappers (frees regs, word copies), decl order for stack slots, x/2.0f for fmadds operand order, up via temp init after tan, mapName read after color, TEMPORARY framedrv_c_string_order helper (copied from wip/func_8006a3ac) for pool offsets, header fields x58/y5c/x70/y74/evtLineWidth(0x9C) |
| 2855 | framedrv.c | func_80067c94 | large | 1040 | incomplete | 96.22 | 14 | wip/func_80067c94-2 d905802 | revived parked wip: args arrays are [10], args/evt declaration order, inlined frame lookup (locals wp,n,i,fp), float-to-int order h,l,y,x; left: int temp register numbering in the two evt_img_alloc_capture arg blocks and case-0 flag register |
| 2856 | framedrv.c | func_8006a1b0 | medium | 508 | incomplete | 99.96 | 10 | wip/func_8006a1b0-2 08c2e5b | gave up at 10/10: revived onto current master (alpha98 at 0x98); only the shadow GXColor stack slot vs its by-value copy is swapped (0x10/0x14), compound literal fixed the white colour |
| 2857 | framedrv.c | func_800680a4 | medium | 432 | functionally complete | 99.12 | 6 | wip/func_800680a4-2 01b9519 | revived parked wip onto current master; new header fields x68/y6c/animState/animTimer; left: float register swap (frsp f0 vs f4) in case 10 |
| 2858 | framedrv.c | func_80069a48 | medium | 324 | incomplete | 79.67 | 10 | wip/func_80069a48-2 ce22d23 | gave up at 10/10: revived wip onto master; f32 p[6] array fixed frame size (0xc0->0x58); remaining float register allocation/scheduling in both depth computations; cap hit (7 builds pre-used by old record) |
| 2859 | cam_road.c | func_800513d0 | large | 3464 | incomplete | 98.50 | 18 | wip/func_800513d0 2afe24a | gave up at 18/20: huge camera-road evaluator; m2c draft then variants: loop counters as function-scope locals in set order, m < end - 1 with end = face->count, speed via inline helper (rate as param), negZ local, store-order tweaks; left: volatile fp temp numbering and two scheduling spots in the zoom-offset blocks and found-path normalisation |
| 2860 | cam_road.c | func_8004fa9c | large | 3048 | yes | 100 | 4 | 525353f | by-value Vec3 inline helpers (sub/cross/dot/add/scale); edges and normal assigned after declaration, not initialised |
| 2861 | cam_road.c | func_80050684 | large | 3172 | incomplete | 98.31 | 20 | wip/func_80050684 f4ef8b3 | gave up at 20/20: huge; flat f32 knot indexing with byte-offset end-knot access, strength reduction off, zero/dzero locals, declaration order; left: temp GPR numbering, low FPRs and two stack reloads in the straight-segment branch, 1.0000001 compare |
| 2862 | cam_road.c | func_80052734 | large | 2660 | yes | 100 | 4 | 0ee5ccf | field-by-field operator= on the 0x60-byte state (chained in the last branch), x /= 10 before the evaluator call, truthiness tests on area and its 0x7C float |
| 2863 | cam_road.c | func_800533cc | large | 2300 | yes | 100 | 7 | b4bb2c2 | in-loop shape from func_80053d1c; fixed by statement/declaration order variants (margin at function scope, knots declared mid-block, before/after ahead of x), string order helper for pool offset |
| 2864 | npcdrv.c | func_801b84d4 | large | 7248 | functionally complete | 99.55 | 7 | wip/func_801b84d4 0f5af72 | typed inlines (part anim pos, hit size, cmd table, defense) fixed structure and stack; left: r15/r16 swap of hitPart vs inline temps, f28-f31 order of hoisted constants |
| 2865 | npcdrv.c | func_801ba124 | large | 5592 | functionally complete | 99.91 | 6 | wip/func_801ba124 dc8997c | structure exact; loop switch needs 'case 1: default:' (not case 0), separate count temp, partP local before the reach call; left: f2/f3 swap (height vs table value) in the 4 inlined npcPartHeight calls at the end |
| 2866 | npcdrv.c | func_801cdb84 | large | 3972 | functionally complete | 99.94 | 3 | wip/func_801cdb84 d762bc7 | inline helpers (offset turned by gravity angle, landing hit, npcHeight) and Vec3 compound literals gave the structure; left: one float-register hunk in the ceiling height calculation |
| 2867 | npcdrv.c | mtx_setup | large | 3172 | yes | 100 | 1 | 1a6a269 | 3172 B; compound-literal Vec3 zeros, matrices declared in stack order; exact on first build |
| 2868 | npcdrv.c | func_801b0ed4 | large | 2832 | functionally complete | 99.99 | 7 | wip/func_801b0ed4 967289a | inline helpers for hit width/height/depth and anim position, saved registers by declaration order; left: one fmuls operand order in the 0.25f line, untested idea: write it as / 4.0f |
| 2869 | npcdrv.c | func_801b4514 | large | 2744 | yes | 100 | 3 | d5dbe74 | same structure as mtx_setup; hitPos copy needed locals declared z,y,x |
| 2870 | npcdrv.c | npcEntry | large | 2740 | yes | 100 | 19 | e7582d6 | wp/num registers fixed by an inline num getter; tribe loop uses npcGetTribe(i); temporary const-order helpers give the original rodata offsets |
| 2871 | npcdrv.c | func_801c25d8 | large | 2680 | yes | 100 | 10 | ec55ddb | bits as expressions (not locals) fix saved registers; fabs through an f64 inline; round-hitbox test inline with base local + caller's work vector copied as ints; dz/dy/dx and k/j/i declaration order |
| 2872 | npcdrv.c | func_801b2928 | large | 2680 | yes | 100 | 9 | 3af6cf6 | needed the 14x14 attack type table defined as static const in the unit (filler shrunk to 0x240), /2.0f for the midpoint, zero/speed locals for the float compare |
| 2873 | npcdrv.c | npcHitMain | large | 8628 | yes | 100 | 10 | 2379e6a | m2c draft + shared part/height/defense inlines; fixed by local declaration order, ternary timer check, objs[j] indexing, wrapper inlines for height by part id and self hit; const-pool helper moved below the function |
| 2874 | npcdrv.c | func_801c65e8 | large | 6528 | yes | 100 | 3 | f1cf888 | param/local declaration order, npc->name in the shared defense inline, chance added in two statements |
| 2875 | npcdrv.c | func_801c5140 | large | 5288 | yes | 100 | 6 | 148fcb9 | part box locals shared at function scope fixed the float registers; const_order3 filler fixes the pool offset |
| 2876 | npcdrv.c | npcMain | large | 4972 | yes | 100 | 11 | ad72d9f | inline helpers for the delete loop and the camera check, local gp copy for one of three uses, block-scope locals fixed the register order |
| 2877 | npcdrv.c | func_801cf16c | large | 4364 | functionally complete | 99.96 | 5 | wip/func_801cf16c e52a930 | gave up at 5/5: by-value Vec3 inline (npcOfsPos) for the height probes, do/while(0) breaks, height computed before the distance store; left: f26/f27 swapped (len+25.0 constant vs max) |
| 2878 | npcdrv.c | npcDispMain | large | 4128 | functionally complete | 98.98 | 6 | wip/npcDispMain a9a94d7 | structure exact after build 6 (inlines for flip check, shadow clamp, screen depth); only r15/r16/r18/r19 numbering left (npc r16 is r18 in ours) |
| 2879 | npcdrv.c | npcDispMain | large | 4128 | yes | 100 | 11 | 8760827 | const_order2 filler 0x234 -> 0x22c: npcDispMain now supplies its own 8-byte double in .rodata; restores npcEntry and func_801c5140 to exact |
| 2880 | npcdrv.c | func_801b0ed4 | large | 2832 | yes | 100 | 10 | 7f9b9e2 | / 4.0f instead of * 0.25f fixes the last fmuls operand order; shared inlines npcPartHitPos/npcPartHitHeight |
| 2881 | npcdrv.c | func_801cdb84 | large | 3972 | yes | 100 | 8 | 136f8b6 | fixed the frsp register hunk: distance computed first through the inline npcAbs (f64) helper, then h |
| 2882 | npcdrv.c | func_801cf16c | large | 4364 | yes | 100 | 9 | be1cf46 | f26/f27 swap: second PSVecMag(delta) in its own local, and a step local (25.0) assigned inside the loop, declared after max |
| 2883 | npcdrv.c | func_801ba124 | large | 5592 | yes | 100 | 8 | 7a9c417 | f2/f3 swap fixed by a second height helper with h declared before v, used only in the final gravity switch |
| 2884 | npcdrv.c | func_801b84d4 | large | 7248 | yes | 100 | 11 | 62a6c56 | hit size helper built from npcPartHitWidth/npcPartHitHeight fixed the float constant order; declaring 'safe' last fixed hitPart/safe registers |
| 2885 | cam_road.c | func_800513d0 | large | 3464 | yes | 100 | 26 | f65cd72 | huge road evaluator: fixed by dir copied then quarter-turned in place (t = dir.x; dir.x = -dir.z; dir.z = t), zoom offsets as named x/z products before the -1e6 stores, hit dir zeroed z,y,x, fov/2, flags /= hit.flags |
| 2886 | cam_road.c | func_80050684 | large | 3172 | yes | 100 | 26 | 81dbdee | no strength-reduction pragma: j = i * 3 inside the loop, a.x/a.z cached in locals after filling a, second lerp end in its own local, position sums written knot + off * normal, 0.0/0.0f as locals; temporary int-to-float filler fixes the .rodata offset |
| 2887 | cam_road.c | func_80052158 | large | 888 | yes | 100 | 10 | b85dc52 | one shared angle variable that also holds the arc length, value *= weight as its own step, squared distance summed with += in an inline helper |
| 2888 | cam_road.c | func_80053d1c | large | 768 | yes | 100 | 4 | 38e0b3a | master types; fixed by locals declared one per line at function scope in saved-register order (i j m area found ...), end = face->count with m < end - 1 |
| 2889 | mapdrv.c | mapSetMaterial | large | 1800 | yes | 100 | 15 | 59393c1 | only .rodata offsets were wrong: tables moved to file scope plus temporary mapdrv_c_rodata_order helper reproduce the original .rodata layout |
| 2890 | mapdrv.c | _mapDispMapObj | large | 1588 | yes | 100 | 7 | 3d3ae56 | loop counter declared before cam fixed the registers; strings 0x1b9-0x235 added to the temporary string order helper, cull table at file scope |
| 2891 | mapdrv.c | mapLoad | large | 8840 | incomplete | 99.79 | 30 | wip/mapLoad-4 ff79e24 | gave up at 30/30: case 10 block fixed by local declaration order (77 register lines left, was 124); all six chunk searches as inline calls exceed MWCC's inlining limit, two written out by hand; left: ctx r29/r26 numbering in the chunk searches and size/obj registers around the inlined mapEntrySub |
| 2892 | mapdrv.c | mapSetMaterialTev | large | 10212 | yes | 100 | 17 | 89a03f1 | fixed by: tex is the parameter itself, u32 coord, texMtxIds[tex] written out at each use, case-local stg/tex/coord temporaries in the two-texture cases, compound literals for colours, /2.0f |
| 2893 | framedrv.c | func_8006a3ac | large | 2544 | yes | 100 | 24 | 08fb534 | mapName r23 vs r24 fixed: separate loop counter k for the draw loop, plus declaration order count, mapName, j, cam, k, i, positions, line |
| 2894 | framedrv.c | func_8006a1b0 | medium | 508 | yes | 100 | 12 | ac49ac6 | shadow GXColor passed as a compound literal (like the white one) instead of a named local: fixes the 0x10/0x14 stack slot swap |
| 2895 | framedrv.c | func_800680a4 | medium | 432 | yes | 100 | 8 | 2873e89 | store height straight into the field and compute x58 before y5c (no f64 temp) |
| 2896 | seq_load_sub.c | func_8017e880 | large | 9296 | yes | 100 | 27 | 96f005a | FP order: x/2 not x*0.5, *= 0.75f, ly/y assigned inside call args, inline scale*width temp, separate w per use, 130.0f as variable, dead dstCol conversion |
| 2897 | seq_load_sub.c | func_8017e320 | large | 728 | yes | 100 | 7 | 6893ebe | corner coordinates written as w / 2.0f (not * 0.5f) fixed the register order; .rodata head definition moved above it, order helper removed |
| 2898 | hud.c | hudDisp | large | 3612 | incomplete | 99.38 | 23 | wip/hudDisp-2 31d9873 | gave up at 23/23: same source as wip/hudDisp; ~70 variants (decl order, w aliases/ref/getter, number helper as macro/inline forms, file-scope tables, inlined pinch block, scopes) none moved the wp(r30)/rodata base(r29) swap; also left: r3/r4 load of wp at unknown_0x188; last build (section inlines) failed to compile, untested |
| 2899 | hud.c | func_8019b0dc | large | 3496 | yes | 100 | 21 | 62433c5 | loop locals bx,by,x,y at function scope before w,fade fixed f18/f19; icon block: sw,sh with wp->0x80 read directly, then bx,by; string order helper extended by 3 strings |
| 2900 | hud.c | hudDisp | large | 3612 | incomplete | 99.61 | 33 | wip/hudDisp-3 d385e2f | gave up at 33/33: near-miss 33/33: only the register swap w(r30)/rodata base(r29) left. Fixed: separate white constant per number call (GXColor literal inside the inline number helper), wp->0x188 load r3/schedule (block locals tx,ty in the token section). Swap not moved by ~75 more variants (w as param/struct/array/multi-def, tables, dead Vec3, section inlines, pragmas) |
| 2901 | msgdrv.c | msgWindow_disp | large | 2024 | yes | 100 | 19 | c78ef38 | void * param copied to a local, separate height local per case, compound-literal GXColors |
| 2902 | msgdrv.c | selectWindow_Disp | medium | 568 | yes | 100 | 12 | 1b8ea8c | compound GXColor literals (constant colour bytes) fixed the stack slots; selY stored then re-read |
| 2903 | msgdrv.c | msgAnalize | large | 6800 | incomplete | 99.54 | 24 | wip/msgAnalize-2 8dfac14 | instruction shape now identical, only saved-register numbering left; u16 total with implicit float narrowing (-=) forces the skip spill |
| 2904 | msgdrv.c | msgAnalize | large | 6800 | yes | 100 | 27 | 5fc4af1 | u16 total with -= (implicit narrowing), str[j] indexing, separate loop counter and code variables, str declared after flags, if/else for the language check |
| 2905 | msgdrv.c | msgDisp | large | 3276 | yes | 100 | 25 | 4a0b5d0 | fixed by: white GXColor from an inline helper at function top, block-scoped angle/nx locals, dx declared before dy, &((s32 *) sp)[idx] + 0x3c11 for lwzux, scroll + y + unkA order, compound literal for the icon colour |
| 2906 | framedrv.c | func_80067c94 | large | 1040 | yes | 100 | 21 | a3b4d6f | case 0: both flag clears before the timer store; capture args: y computed as 0xF0 - y in its local, x+0x130 at use; locals ordered ix,il,ih,iy, with a second set for the second capture (second commit only removes unused test helpers) |
| 2907 | framedrv.c | func_80069a48 | medium | 324 | yes | 100 | 18 | b37531e | projection array is f32 p[7] (stack at 0x14), divisor kept in its own local wc, one-expression depth |
| 2908 | mario.c | marioReInit | large | 2140 | yes | 100 | 24 | a5f5b94 | declaration order from original registers (id0, wp, ids, rest), id2 read last, loop via second work pointer, rodata order helpers |
| 2909 | animdrv.c | renderProc | large | 3420 | yes | 100 | 24 | 59e33f9 | index computed as a local with texMap[idx] used twice through a texBase pointer; RWORK->data re-read per index array; locals in saved-register order with separate loop counters; first = result copy; dont_inline |
| 2910 | npcdrv.c | func_801ad058 | large | 3404 | yes | 100 | 6 | 0dd6793 | m2c structure with goto done; moveMode=0x10 stored before the reason (hoisted constant); tail (sounds + template callback) as a static inline fixed all register numbering |
| 2911 | npcdrv.c | func_801bba3c | large | 2964 | yes | 100 | 4 | c866ed6 | gravity offsets needed one inline per direction (own constant, stack order); z-axis test written in the loop body for register order; order3 filler 0x1e4 to 0x1b4 |
| 2912 | npcdrv.c | npcHitboxDisp | large | 2876 | yes | 100 | 4 | 64ee5c4 | line ends are Vec3 literals passed by address, colour by value; void * param with local part fixes registers; / 2.0f fixes fmuls order |
| 2913 | npcdrv.c | func_801c8d70 | large | 2724 | yes | 100 | 7 | cea660b | npcDelete chain inlined 3 deep; Mario distance inlines as nested ternaries taking the 1000.0f 'far' value as a parameter declared first in the loop (fixes hoisted constant order) |
| 2914 | npcdrv.c | func_801d0640 | large | 2584 | yes | 100 | 5 | 2ee5924 | separate counter k and local copy of best in the insertion loop; partMin = partMax = pos copy gives the frsp; box corners are by-value Vec3 |
| 2915 | npcdrv.c | func_801af4fc | large | 2560 | yes | 100 | 3 | 2b9cb3f | m2c draft plus 64-bit OSTime overlay structs; writing 1000 / gp->fps twice (CSE) instead of a local fixed the last registers |
| 2916 | npcdrv.c | func_801b0480 | large | 2192 | yes | 100 | 4 | d9a94fe | m2c draft plus npcHeight inline (stops fmadds) and calls to npcFreezeAll/func_801d2384, which the compiler inlines, for the two flag loops |
| 2917 | npcdrv.c | func_801cb754 | large | 2096 | yes | 100 | 11 | 5d94f30 | shift loop j >= 1 from a separate counter gives the x8 unroll; temp assigned not initialised; slot/counter/prev/saves declared first and last loop locals in register order |
| 2918 | npcdrv.c | func_801c3d94 | large | 2064 | yes | 100 | 2 | 901b602 | standing-on-part check; shared inlines npcPartGetDefense/npcPartHitPos/npcPartHitHeight gave the exact shape, separate local for the width before each func_801317a0 call |
| 2919 | npcdrv.c | func_801b19e4 | large | 1784 | yes | 100 | 12 | 227f0e6 | local order (loop npc/n after i) fixed the loop registers; key//ctrl in one test |
| 2920 | npcdrv.c | func_801beed4 | large | 1664 | yes | 100 | 11 | 6c06fbb | npcAbs (f64 inline) for the x distance, Vec3 initialised copy, separate return for case 2, !timer for the zero test |
| 2921 | npcdrv.c | func_801cab2c | large | 1852 | yes | 100 | 13 | 394a10a | separate local for the value negated into is2d fixed the saved-register order; goto for the dimension test |
| 2922 | npcdrv.c | func_801b73cc | large | 1620 | yes | 100 | 9 | 62aeacd | shared npcPart inlines and an is2d local declared first; matched on the first build of this structure |
| 2923 | npcdrv.c | func_801bce2c | large | 1664 | incomplete | 99.95 | 14 | wip/func_801bce2c-2 3cc3d4a | structure and stack exact; only one saved fp register number (base.y in f4 instead of f0) differs |
| 2924 | npcdrv.c | func_801c9ae4 | large | 1644 | yes | 100 | 13 | 034b4b5 | part height helper used twice, mario checks as early returns; plain truth test of the invincibility timer fixed the last compare |
| 2925 | npcdrv.c | func_801b7a20 | large | 1604 | yes | 100 | 10 | e13a01d | shared inlines npcIs3d/npcPartHitPos/npcPartGetDefense; locals in saved-register order |
| 2926 | npcdrv.c | func_801bd86c | large | 1460 | yes | 100 | 14 | 18af687 | ray start is a compound literal assignment (stack order); fabs through an f64 inline; position updated before the zeroes; fall assigned late |
| 2927 | npcdrv.c | func_801c3050 | large | 1452 | yes | 100 | 11 | 0025947 | centre as an initialised Vec3 copy; two separate radius halves with / 2.0f; also shrinks npcdrv_c_const_order3 by 0x18 (constants of func_801bd86c) |
| 2928 | npcdrv.c | func_801c4afc | large | 1604 | yes | 100 | 14 | 43ab0dc | switch tree pivots gave away an explicit empty case 0xb2-0xb3; w/d swap through a temp |
| 2929 | npcdrv.c | func_801d1580 | large | 1564 | yes | 100 | 12 | fae3fa9 | struct {delta, query} for the frame, reversed inline args for load order, pool filler const_order4 |
| 2930 | npcdrv.c | npcUpdateSetupFile5To6 | large | 1304 | yes | 100 | 9 | 6caec56 | version 5 enemy needs a nested misc struct (memberwise copy, which makes the compiler unroll the copy loop by 8); inner loop for unitWork |
| 2931 | animdrv.c | animPoseDrawShape | large | 852 | yes | 100 | 4 | b56f2db | same shape as func_8004d96c with renderProc instead of dispProc |
| 2932 | animdrv.c | animPoseEntry | large | 2380 | yes | 100 | 19 | 2827d21 | pragmas for no CSE/invariant/strength reduction; switch-shaped assert; find helper with id and pose out-parameters |
| 2933 | animdrv.c | animPoseMain | large | 5180 | yes | 100 | 14 | c24bacd | hand-expanded delta loops, declaration order, explicit byte offset for the next keyframe |
| 2934 | animdrv.c | animPaperPoseDispSub | large | 2336 | yes | 100 | 12 | ef041e8 | whole-struct GXColor copies keep the saved colours on the stack; const local copy of the pose parameter fixes the register order |
| 2935 | animdrv.c | _animPoseDrawMtx | large | 1888 | yes | 100 | 8 | 5f0c4a2 | reused wip -2; else-branch zero test is if (rotY): swaps the fcmpu operands |
| 2936 | animdrv.c | animPoseSetEffect | large | 1412 | yes | 100 | 8 | 890e9e4 | two-level checked-pointer inline (check + getter) and the release step taking the pose pointer fixed the last register swap |
| 2937 | animdrv.c | animPoseSetEffectAnim | medium | 540 | yes | 100 | 3 | 2637d40 | animPoseSetAnim body as a static inline; the effect id is read from pose->unknown_0x98 twice, not kept in a local |
| 2938 | animdrv.c | animPoseSetLocalTime | medium | 520 | yes | 100 | 3 | 89d6e72 | pose pointers come from the checked-pointer inline and wp is not cached by hand (the compiler caches it) |
| 2939 | animdrv.c | textureGroupEntry | medium | 320 | yes | 100 | 8 | 8212bd5 | the free slot has its own pointer local (freeGroup, declared last), not the search loop's group |
| 2940 | animdrv.c | animGroupBaseAsync | medium | 328 | yes | 100 | 6 | bf54be7 | name lookup is an inline; loop steps the entry pointer before the counter |
| 2941 | animdrv.c | animPoseDisp_MakeExtTexture | large | 4372 | yes | 100 | 7 | ff134fd | whole AnimPose saved by a member by member struct copy (needs the fully typed struct); search helper keeps the release type as bool |
| 2942 | animdrv.c | animSetMaterial_ChangeTexture | medium | 324 | yes | 100 | 10 | 1e418de | printf takes the texture offset as argument; texture type kept in a local for the compare order |
| 2943 | animdrv.c | animSetMaterial_Texture | large | 1644 | yes | 100 | 14 | f0acad9 | printf takes two more arguments (texture offset, texture id); locals at function scope in register order; unsigned k * 3 matrix index |
| 2944 | animdrv.c | dispProc | large | 948 | yes | 100 | 4 | 042b44d | 3x3 smoothing matrix update is a nested loop that MWCC unrolls; that fixed the float registers |
| 2945 | animdrv.c | func_8004cfa8 | medium | 288 | yes | 100 | 4 | 8847a67 | rotY tested as a plain float truth value, as in _animPoseDrawMtx |
| 2946 | npcdrv.c | func_801be9c4 | large | 1296 | functionally complete | 99.91 | 10 | wip/func_801be9c4-2 0f9e6ae | dead-store Vec3 mids, npcHitWidth/Depth inline inside the sums, !(a < b) compare |
| 2947 | npcdrv.c | npcUpdateSetupFile2To3 | large | 1180 | yes | 100 | 9 | 645fea3 | same pattern as 3To4/5To6: nested misc struct |
| 2948 | npcdrv.c | npcUpdateSetupFile3To4 | large | 1284 | yes | 100 | 9 | 50d2168 | nested misc struct in the old enemy type gives the 8x unrolled copy |
| 2949 | npcdrv.c | npcUpdateSetupFile4To5 | large | 1196 | yes | 100 | 9 | 6647531 | same pattern as 3To4/5To6: nested misc struct |
| 2950 | npcdrv.c | func_801bce2c | large | 1664 | yes | 100 | 16 | e32fd1e | a separate local for the 0.1f added to base.y gives the original fp register numbering |
| 2951 | npcdrv.c | func_801be9c4 | large | 1296 | yes | 100 | 13 | ed7fea4 | separate locals for the sine and for limit - dist; constant pool offset fixed with a filler |
| 2952 | npcdrv.c | func_801cb274 | large | 1248 | yes | 100 | 10 | 4a1c8c0 | typed parameter and a next pointer in the shift-down loop |
| 2953 | npcdrv.c | func_801cc150 | large | 1268 | yes | 100 | 11 | 89dba0b | rewritten with the shared hitbox/defense/timer inlines |
| 2954 | npcdrv.c | npcEntryFromTemplate | large | 1184 | yes | 100 | 11 | 855b238 | drop item loop counts with its own index, total added before the id is stored |
| 2955 | npcdrv.c | func_801b5214 | large | 1120 | incomplete | 99.96 | 14 | wip/func_801b5214-2 9752d34 | gave up at 14/14: colours passed by value as compound literals, halves written as / 2.0f, width and height computed before the flip offsets; statement order of the last edit chosen from the variant diffs |
| 2956 | npcdrv.c | func_801b8064 | large | 1136 | yes | 100 | 8 | 70edd07 | shared part inlines (hit pos, defense, hit size) gave the exact code on the first try |
| 2957 | npcdrv.c | func_801c45a4 | large | 1000 | yes | 100 | 10 | da0f5fc | explicit case 0/1 next to default gave the branch order; square root in its own local fixed the product operand order |
| 2958 | npcdrv.c | func_801c8760 | large | 996 | yes | 100 | 9 | 441e33e | shared inline for the end-of-spin check; absolute value through npcAbs (separate register for the double result) |
| 2959 | npcdrv.c | func_801ceb08 | large | 932 | yes | 100 | 11 | 6932e07 | floating step in its own inline (local order fixed the stack slots); plain truth tests on the timers fixed the compare order; shake / 8.0f |
| 2960 | npcdrv.c | npcEntryFromSetupEnemy | large | 1128 | yes | 100 | 13 | 957bfde | whole struct assignment to an uninitialised local, local tribe id set in a switch with default, local direction; template and anim fields typed s32 |
| 2961 | npcdrv.c | func_801b20dc | large | 900 | yes | 100 | 13 | 46d32d7 | near-miss 94.69%; fabs casts, zero-first compare, and storing the distance back into the limit before keeping the player |
| 2962 | npcdrv.c | func_801b5214 | large | 1120 | yes | 100 | 17 | 36be808 | near-miss 99.96%; the half-height local had to be assigned twice (difference, then fabsf/2) so it gets f31 |
| 2963 | npcdrv.c | func_801bb6fc | large | 832 | yes | 100 | 10 | da0cf7e | near-miss 92.65%; the shared npcPartHitPos/npcPartFind inlines and declaring the part pointer after the best-hit values fixed it |
| 2964 | npcdrv.c | func_801bde20 | large | 812 | yes | 100 | 10 | 595809c | near-miss 74.82%; compound literals for the start position and direction of each of the three hit checks |
| 2965 | npcdrv.c | func_801c5140 | large | 5288 | yes | 100 | 6 | 8911b31 | re-measured after npcReadSetupFile: const_order3 filler 0x16c -> 0x14f restores the constant pool offsets |
| 2966 | npcdrv.c | npcDelete | large | 872 | incomplete | 99.86 | 14 | wip/npcDelete-3 d39a542 | gave up at 14/14: all instructions match; the npc work pointer and the entry count sit in each other's registers (r28/r27) in the name search, over 500 variants tried |
| 2967 | npcdrv.c | npcReadSetupFile | large | 800 | yes | 100 | 9 | 062674b | near-miss 95.97%; -1 compare as s32 and counter declared before the enemy pointer; also drops the constant-order filler that func_801bde20 now replaces |
| 2968 | npcdrv.c | func_801cc644 | large | 652 | yes | 100 | 11 | f3cebee | npcPartHitPos inline, right target field (0x65c), / 2.0f, s8 character; const_order4 filler shrunk by 0x18 for its two vectors |
| 2969 | npcdrv.c | npcAddPart | medium | 616 | yes | 100 | 8 | 01b7b43 | npcEntry's colour/scale idioms, mode copied as u16; const_order3 filler shrunk by 0x18 for its two vectors |
| 2970 | npcdrv.c | npcDelete | large | 872 | incomplete | - | 24 | wip/npcDelete-4 8255561 | gave up at 24/24: about 1000 more variants: only wp/num swapped (r28/r27) in the name search. Closest other form: npcWorkGetNum(wp) for the count plus a block-local stepping pointer in the sfx loop puts wp in r28 and the sfx loop right, but then i and num swap (r30/r27) |
| 2971 | npcdrv.c | npcDispSub | large | 740 | incomplete | 99.89 | 14 | wip/npcDispSub-2 a7be029 | gave up at 14/14: gave up at 14/14: only the order of two parameter copies at entry differs (original mr r25,r4 before mr r31,r3). Fixed on the way: ((char *) (name = buf))[len - 1] = 0, colour passed by address |
| 2972 | npcdrv.c | npcUpdateSetupFile0To1 | large | 788 | functionally complete | 99.47 | 9 | wip/npcUpdateSetupFile0To1-2 d17a291 | sibling pattern with SetupEnemyV0/V1; only r5/r6 swapped in the unrolled copy's remainder (index scaled in place vs into a new register) |
| 2973 | npcdrv.c | npcUpdateSetupFile1To2 | medium | 640 | yes | 100 | 7 | f0bd6ab | sibling pattern: whole-struct copy to a local array, plain nested loops (the compiler unrolls) |
| 2974 | npcdrv.c | _npcSetAnim | medium | 564 | yes | 100 | 10 | 7c2be62 | gave up at 10/10: inline lookup taking the anim, result cleared before it; inline left/right name helper; the exact variant was built, the last build failed only on implicit conversions |
| 2975 | npcdrv.c | func_801b2640 | medium | 540 | yes | 100 | 10 | d54a787 | zero/timer locals declared before dx/dy/dz, shared goto out at the end, npcGravityAngle inline |
| 2976 | npcdrv.c | func_801bd584 | medium | 600 | yes | 100 | 9 | 01cc11e | field-wise vector math instead of PSVECAdd/PSVECSubtract, Vec3 z = {0,0,0} initialiser, stack order of locals |
| 2977 | npcdrv.c | npcDelete | large | 872 | incomplete | 99.86 | 33 | wip/npcDelete-5 cd53bb3 | gave up at 33/34: only wp/num registers swapped (r28/r27); colouring depends on the sfx loop shape and wp/num/i declaration order, about 700 variants tried |
| 2978 | npcdrv.c | npcDispSub | large | 740 | incomplete | 99.89 | 24 | wip/npcDispSub-3 59e11be | gave up at 24/24: only the order of two parameter copies at entry (mr r25,r4 before mr r31,r3); ~290 variants of copies, types, inlines, reuse tried; only an extra 2nd call argument computed from npc moves it |
| 2979 | npcdrv.c | npcUpdateSetupFile0To1 | large | 788 | yes | 100 | 13 | faf13cb | an oldFile pointer local fixed the r5/r6 swap in the remainder loop |
| 2980 | npcdrv.c | func_801b0264 | medium | 540 | functionally complete | 99.70 | 8 | wip/func_801b0264-2 4a7bef0 | gave up at 8/8: only r30/r31 swapped (mp and flip); locked by good-enough before the 84-variant build ran |
| 2981 | npcdrv.c | func_801b33a0 | medium | 476 | yes | 100 | 9 | 0751301 | angle in a local stored before and after the timers; npcPartFind inline; chained zero |
| 2982 | npcdrv.c | func_801be7c8 | medium | 508 | yes | 100 | 8 | bbc243d | npcIs3d inline twice; moveMode 5/6/7 as an or-list |
| 2983 | npcdrv.c | func_801cd404 | medium | 484 | yes | 100 | 9 | 94a0665 | hit position dead stores (inline with y/z locals declared before v); compound literals; const_order4 filler -0x18 |
| 2984 | npcdrv.c | func_801ceeac | medium | 500 | yes | 100 | 8 | 9d2431b | locals initialised after the early return; range switch on tribeId; if/else instead of ?: |
| 2985 | npcdrv.c | func_801d1240 | medium | 484 | yes | 100 | 9 | 4f65737 | npcPartGetDefense inline; result local declared last |
| 2986 | npcdrv.c | npcTimerDisp | medium | 464 | yes | 100 | 9 | 2d4db12 | NPCText entries; compound literal; const_order4 filler 0xdac to 0xd9f (odd size keeps 4-byte alignment) |
| 2987 | npcdrv.c | npcTimerMain | medium | 476 | yes | 100 | 10 | cc3c502 | gave up at 10/10: u32 clock/milli/micro locals, gp read through a cast into its own local declared after clock |
