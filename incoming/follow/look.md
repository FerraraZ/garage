# Steps to look at, big update (2026-12-26)
From `APP=app node see.mjs`: 1840 steps and checks, 1591 good, 79 to look at, 170 without a part. Seen from the step's own camera at 1280 x 720, with everything off that is off by then.

- **Air vent clips**: 100 % hidden behind dash_upper and vent_cl_housing. airVent/newStrips step 3; airVent/newStrips step 2
- **Bleed hose, front**: 93 % hidden behind front_pillar_right and front_brake_caliper_r. brakeFluid step 50; brakeFluid step 53; brakeFluid step 54
- **Front bleeder screw**: 83 % hidden behind front_caliper_guide_pin_r and bleed_hose_front_r. brakeFluid step 51; brakeFluid step 52
- **Front bleeder screw**: 83 % hidden behind front_caliper_guide_pin and bleed_hose_front. brakeFluid step 59; brakeFluid step 60
- **Bleed hose, front**: 93 % hidden behind front_pillar_left and front_brake_caliper. brakeFluid step 62; brakeFluid step 58; brakeFluid step 61
- **Lower hose clamp**: 100 % hidden behind radiator. bypassHose step 10; bypassHose step 14
- **Trunk lock**: 100 % hidden behind trunk_lid and trunk_emblem. centralLocking check trunkRemote
- **Door lock**: not in the picture. centralLocking/stiffLatch_d step 4; centralLocking/stiffLatch_p step 4
- **Console lid**: 98 % hidden behind conlock_lid_inner and conlock_latch. consoleLock/brokenLatch step 5; consoleLock/brokenLatch step 12; consoleLock/brokenLatch step 13
- **Console lid**: 91 % hidden behind conlock_lid_inner and conlock_latch. consoleLock/brokenLatch step 6
- **Shift lever**: 88 % hidden behind dash_shift_boot and dash_console. consoleLock/looseLock step 7; consoleLock/looseLock step 31; centerPanel/factory step 7; centerPanel/factory step 53
- **Mirror switch**: 97 % hidden behind dash_lower. mirrors check continuity (passenger); mirrors check continuity
- **Mirror switch connector**: 94 % hidden behind mirror_switch and dash_lower. mirrors/badSwitch step 8 (passenger); mirrors/badSwitch step 7; mirrors/badSwitch step 8; mirrors/badSwitch step 7 (passenger)
- **Mirror glass holder**: 92 % hidden behind mirror_glass. mirrors/brokenClips step 4
- **Mirror glass holder**: 92 % hidden behind mirror_glass_r. mirrors/brokenClips step 4 (passenger)
- **Speaker screws**: 100 % hidden behind dash_lower. mirrors/wornActuator step 15 (passenger)
- **Door speaker**: 100 % hidden behind dash_lower. mirrors/wornActuator step 16 (passenger); mirrors/wornActuator step 28 (passenger); mirrors/wornActuator step 17 (passenger)
- **Rear mirror screw**: 84 % hidden behind mirror_base and mirror_base_gasket. mirrors/wornActuator step 20
- **Rear mirror screw**: 71 % hidden behind mirror_base_r. mirrors/wornActuator step 20 (passenger)
- **Speaker screws**: not in the picture. mirrors/wornActuator step 29 (passenger)
- **Rail and pulley grease**: 100 % hidden behind door_regulator_rail and door_window_motor. powerWindows/dryRail step 26
- **Rail and pulley grease**: 100 % hidden behind door_regulator_rail_r and door_window_motor_r. powerWindows/dryRail step 26 (passenger)
- **Trim screw, cup holder**: 100 % hidden behind door_trim_r. powerWindows/looseGlass step 43 (passenger); centralLocking/looseCable_p step 6; mirrors/wornActuator step 9 (passenger); mirrors/wornActuator step 34 (passenger); powerWindows/looseGlass step 6 (passenger); centralLocking/looseCable_p step 29
- **Trim screw, cup holder**: 100 % hidden behind door_trim. powerWindows/looseGlass step 6; mirrors/wornActuator step 34; powerWindows/looseGlass step 43; centralLocking/looseCable_d step 29; centralLocking/looseCable_d step 6; mirrors/wornActuator step 9
- **Window switch connector**: 90 % hidden behind door_window_switch. powerWindows/weakSupply step 21; powerWindows check supply (passenger); powerWindows/weakSupply step 22 (passenger); powerWindows check supply; powerWindows/weakSupply step 22; powerWindows check output (passenger); powerWindows check output; powerWindows/weakSupply step 21 (passenger)
- **Regulator nuts**: 83 % hidden behind door_weatherstrip and door_regulator_rail. powerWindows/wornRegulator step 54; powerWindows/outOfLine step 33
- **Regulator nuts**: 83 % hidden behind door_weatherstrip_r and door_regulator_rail_r. powerWindows/wornRegulator step 54 (passenger); powerWindows/outOfLine step 33 (passenger)
- **Front guide screw**: not in the picture. powerWindows/wornRegulator step 57 (passenger); powerWindows/wornRegulator step 57
- **Wastegate hose tee**: 81 % hidden behind wastegate_valve_hose and idle_air_hose_clamps. timingBelt step 50; timingBelt step 102; waterPump step 142; waterPump step 50
- **Throttle body coolant hose**: 94 % hidden behind radiator and coolant_tee. waterPump step 43; timingBelt step 43; timingBelt step 112; waterPump step 152
- **Water pump rubber seal**: 100 % hidden behind radiator_support. waterPump step 93
- **Coolant bypass hose**: 100 % hidden behind radiator_support. waterPump step 99; waterPump step 86

The first one of each line is enough to fix the rest when they share a procedure. Expected, no fix needed: "Trunk lock" when the trunk lid is meant to be shut.

After changing a view by hand, delete the `was` beside it and run `node follow.mjs APP`.
