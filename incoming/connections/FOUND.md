# What the checks found, by job
Made 2026-12-26 with `attach.py` on the engine bay and all jobs handed over so far. Passenger-side twins that fail like the driver's side are left out.
Nobody has to stop for this. Fix a line when its part is next remodeled or merged.

Reading it: IN PIECES, FLOATS and POKES IN are faults in the shape or place. NOT HELD only means that the joint lacks `by`: write down what holds the part.
The number is cm. A roof header, trunk panel or door that floats only waits for the body there.

## body and crossmember (11)
- FLOATS | engine_mounts | 1.00 | at (0.0, 22.4, -46.7). no joint to the rest of the car
- IN PIECES | body | 1.37 | 2 pieces that don't touch, the gap is the largest between them: (-89.8, -48.5, -51.0) to (89.8, 68.0, 3.2); (46.4, 21.4, -6.2) to (54.4, 29.4, -4.5)
- IN PIECES | strut_bar | 0.25 | 3 pieces that don't touch, the gap is the largest between them: (-51.5, 19.1, -5.5) to (52.1, 31.9, 4.7); (-48.9, 26.2, -4.9) to (-46.2, 29.0, -3.7); (44.7, 26.9, -4.9) to (47.3, 29.6, -3.7)
- IN PIECES | subframe | 19.50 | 4 pieces that don't touch, the gap is the largest between them: (-46.4, -29.0, -64.4) to (46.4, -22.5, -49.5); (-45.0, -3.9, -59.0) to (45.0, 8.7, -49.0); (-43.7, 18.6, -56.8) to (-23.2, 26.2, -50.8); (23.2, 18.6, -56.8) to (43.7, 26.2, -50.8)
- NOT HELD | front_bracket | 0.00 | no joint says what holds it (`by`): body.front_bracket
- NOT HELD | strut_bar | 0.00 | no joint says what holds it (`by`): body.strut_bar.1, body.strut_bar.2
- POKES IN | body.abs_unit | 0.60 | abs_unit goes 0.60 into body
- POKES IN | body.brake_booster | 0.40 | body goes 0.40 into brake_booster
- POKES IN | body.brake_pipe_joint | 0.40 | brake_pipe_joint goes 0.40 into body
- POKES IN | body.fuse_box | 0.50 | fuse_box goes 0.50 into body
- POKES IN | body.washer_tank | 0.40 | washer_tank goes 0.40 into body

## cluster (12)
- FLOATS | cluster_new_circuit | 1.00 | at (31.0, 83.3, 1.0). failing joints: cluster.new.circuit (no contact)
- FLOATS | cluster_new_glass | 1.00 | at (31.0, 90.4, 4.6). failing joints: cluster.new.glass (no contact)
- FLOATS | cluster_new_odometer | 1.00 | at (30.2, 91.3, -1.1). failing joints: cluster.new.odometer (no contact)
- FLOATS | cluster_old_circuit | 4.00 | 1 of its 3 pieces and 3 parts on it (cluster_plug_2, cluster_plug_1, cluster_plug_3) at (31.0, 81.8, 1.0). failing joints: cluster.old.circuit (no contact). Only held by cluster_harness
- FLOATS | cluster_old_glass | 1.00 | at (31.0, 90.4, 4.6). failing joints: cluster.old.glass (no contact)
- FLOATS | cluster_old_odometer | 1.00 | at (30.2, 91.3, -1.1). failing joints: cluster.old.odometer (no contact)
- FLOATS | cluster_steering_wheel | 1.00 | 1 of its 2 pieces at (31.0, 118.1, 14.8). no joint to the rest of the car
- FLOATS | cluster_switch | 3.00 | and 2 parts on it (cluster_stalk_wiper, cluster_stalk_lights) at (31.0, 105.1, -6.7). failing joints: cluster.switch_on_column (no contact)
- IN PIECES | cluster_new_circuit | 0.22 | 3 pieces that don't touch, the gap is the largest between them: (16.9, 81.3, -4.3) to (45.1, 85.3, 6.2); (26.3, 84.1, -3.1) to (29.2, 84.9, -2.2); (32.8, 84.1, -3.1) to (35.7, 84.9, -2.2)
- IN PIECES | cluster_old_circuit | 0.22 | 3 pieces that don't touch, the gap is the largest between them: (16.9, 81.3, -4.3) to (45.1, 85.3, 6.2); (26.3, 84.1, -3.1) to (29.2, 84.9, -2.2); (32.8, 84.1, -3.1) to (35.7, 84.9, -2.2)
- IN PIECES | cluster_steering_wheel | 0.21 | 2 pieces that don't touch, the gap is the largest between them: (12.5, 117.5, -16.0) to (49.5, 132.0, 14.0); (19.0, 116.0, 11.7) to (43.0, 120.2, 18.0)
- NOT HELD | cluster_new_case | 0.00 | no joint says what holds it (`by`): cluster.new.place

## door (7)
- FLOATS | door_grease | 1.00 | at (74.5, 131.4, -25.3). failing joints: door.grease (no contact)
- FLOATS | door_outer_handle_lever | 1.00 | at (81.0, 173.3, -13.0). failing joints: trim_outer_lever (no contact)
- FLOATS | door_shell | 134.00 | and 133 parts on it (door_weatherstrip, door_trim, door_belt_molding, door_screen ...) at (79.3, 137.0, -7.9). failing joints: cable.base (no contact), door.grease (no contact), pillar.body (apart), striker.screws (no contact), switch.loom_clip:r (apart). Only held by mirror_head_wires
- IN PIECES | door_grease | 6.51 | 8 pieces that don't touch, the gap is the largest between them: (73.0, 146.8, -7.2) to (74.1, 151.4, -2.6); (73.1, 116.0, -27.1) to (73.6, 117.1, -25.9); (73.5, 116.1, -25.7) to (74.1, 117.1, -24.6); (74.2, 143.0, -44.9) to (75.0, 150.0, -13.7); (74.4, 140.4, -48.1) to (74.7, 142.9, -46.6)
- IN PIECES | door_grease_carrier | 0.12 | 3 pieces that don't touch, the gap is the largest between them: (73.9, 150.3, -9.1) to (74.4, 150.8, -8.5); (74.0, 150.0, -10.5) to (74.5, 150.5, -9.8); (74.0, 150.2, -9.8) to (74.3, 150.6, -9.1)
- NOT HELD | door_regulator_pulley | 0.00 | no joint says what holds it (`by`): door.cable.up.pulley
- NOT HELD | tray_trap_door | 0.00 | no joint says what holds it (`by`): tray_cover.tray_trap_door.bolt, tray_cover.tray_trap_door.hooks

## engine bay parts (122)
- FLOATS | ac_cooler_pipe_1_fittings | 1.00 | 1 of its 3 pieces at (-61.5, 3.0, -22.6). no joint to the rest of the car
- FLOATS | brake_master_cylinder | 1.00 | 1 of its 2 pieces at (48.1, 48.3, -3.1). no joint to the rest of the car
- FLOATS | cam_sensor | 1.00 | 1 of its 2 pieces at (-9.3, -5.3, -7.8). no joint to the rest of the car. Only held by cam_sensor_lead, cam_sensor_lead_fittings
- FLOATS | intake_manifold | 1.00 | 1 of its 2 pieces at (-18.0, 39.7, -5.0). no joint to the rest of the car. Only held by brake_vacuum_hose_engine
- FLOATS | valve_cover_gasket | 1.00 | 1 of its 5 pieces at (1.0, 35.1, -7.0). no joint to the rest of the car
- FLOATS | valve_cover_lettering | 1.00 | 9 of its 22 pieces at (-5.5, 23.3, -0.0). no joint to the rest of the car
- FLOATS | vtcs_valves | 1.00 | 1 of its 3 pieces at (-16.6, 30.9, -13.1). no joint to the rest of the car. Only held by vtcs_supply_hose
- IN PIECES | air_pipe_4 | 0.47 | 2 pieces that don't touch, the gap is the largest between them: (22.2, -44.6, -49.5) to (59.7, -11.9, -30.5); (56.2, -20.7, -31.7) to (57.8, -19.1, -30.9)
- IN PIECES | brake_master_cylinder | 0.07 | 2 pieces that don't touch, the gap is the largest between them: (44.2, 44.4, -4.6) to (52.1, 52.2, -1.6); (44.4, 44.6, -19.7) to (51.8, 52.0, -4.6)
- IN PIECES | cam_sensor | 0.39 | 2 pieces that don't touch, the gap is the largest between them: (-11.7, -4.5, -10.0) to (-7.0, 5.7, -5.5); (-9.9, -5.9, -8.6) to (-8.7, -4.6, -6.9)
- IN PIECES | exhaust_heat_shield | 1.22 | 2 pieces that don't touch, the gap is the largest between them: (12.0, 8.9, -21.7) to (24.8, 37.1, -8.0); (24.2, 25.8, -51.5) to (28.8, 46.3, -20.0)
- IN PIECES | intake_manifold | 2.47 | 2 pieces that don't touch, the gap is the largest between them: (-33.7, 3.9, -24.4) to (-10.5, 39.6, -1.9); (-19.1, 37.3, -7.3) to (-16.9, 42.1, -2.7)
- IN PIECES | power_steering_adjuster | 0.45 | 2 pieces that don't touch, the gap is the largest between them: (8.8, -2.5, -31.1) to (15.8, 7.2, -20.7); (13.3, -6.2, -27.5) to (26.0, -2.4, -20.4)
- IN PIECES | timing_backplate | 22.03 | 2 pieces that don't touch, the gap is the largest between them: (-3.0, 2.5, -47.9) to (4.1, 3.0, -41.0); (-1.3, 1.9, -18.9) to (3.3, 2.9, -15.7)
- IN PIECES | valve_cover_gasket | 5.08 | 5 pieces that don't touch, the gap is the largest between them: (-10.6, 3.5, -7.1) to (12.6, 40.6, -6.9); (-1.0, 6.1, -7.1) to (3.0, 10.1, -6.9); (-1.0, 15.1, -7.1) to (3.0, 19.1, -6.9); (-1.0, 24.1, -7.1) to (3.0, 28.1, -6.9); (-1.0, 33.1, -7.1) to (3.0, 37.1, -6.9)
- IN PIECES | valve_cover_lettering | 0.65 | 22 pieces that don't touch, the gap is the largest between them: (-6.2, 12.7, -0.1) to (-4.8, 14.0, 0.1); (-6.2, 15.7, -0.1) to (-4.8, 17.1, 0.1); (-6.2, 19.0, -0.1) to (-4.8, 20.2, 0.1); (-6.2, 34.1, -0.1) to (-4.8, 35.5, 0.1); (-6.1, 11.2, -0.1) to (-4.8, 12.5, 0.1)
- NOT HELD | abs_unit | 0.00 | no joint says what holds it (`by`): body.abs_unit
- NOT HELD | ac_compressor | 0.00 | no joint says what holds it (`by`): ac_compressor_bracket.ac_compressor
- NOT HELD | ac_compressor_bracket | 0.00 | no joint says what holds it (`by`): engine_block.ac_compressor_bracket
- NOT HELD | ac_condenser | 0.00 | no joint says what holds it (`by`): body.ac_condenser.1, body.ac_condenser.2
- NOT HELD | ac_pulley | 0.00 | no joint says what holds it (`by`): ac_compressor.ac_pulley
- NOT HELD | air_box | 0.00 | no joint says what holds it (`by`): body.air_box
- NOT HELD | air_bypass_valve | 0.00 | no joint says what holds it (`by`): timing_cover_upper.air_bypass_valve
- NOT HELD | alternator_adjuster | 0.00 | no joint says what holds it (`by`): engine_block.alternator_adjuster
- NOT HELD | alternator_pivot | 0.00 | no joint says what holds it (`by`): engine_block.alternator_pivot
- NOT HELD | alternator_pulley | 0.00 | no joint says what holds it (`by`): alternator.pulley, alternator_belt.alternator_pulley
- NOT HELD | boost_sensor | 0.00 | no joint says what holds it (`by`): valve_bracket.boost_sensor
- NOT HELD | brake_booster | 0.00 | no joint says what holds it (`by`): body.brake_booster
- NOT HELD | brake_master_cylinder | 0.00 | no joint says what holds it (`by`): brake_booster.brake_master_cylinder
- NOT HELD | brake_pipe_joint | 0.00 | no joint says what holds it (`by`): body.brake_pipe_joint
- NOT HELD | cam_sensor | 0.00 | no joint says what holds it (`by`): cylinder_head.cam_sensor
- NOT HELD | cam_sprocket_exhaust | 0.00 | no joint says what holds it (`by`): cylinder_head.cam_sprocket_exhaust
- NOT HELD | cam_sprocket_intake | 0.00 | no joint says what holds it (`by`): cylinder_head.cam_sprocket_intake
- NOT HELD | charge_air_cooler | 0.00 | no joint says what holds it (`by`): body.charge_air_cooler.1, body.charge_air_cooler.2
- NOT HELD | clutch_master_cylinder | 0.00 | no joint says what holds it (`by`): body.clutch_master_cylinder
- NOT HELD | clutch_release_cylinder | 0.00 | no joint says what holds it (`by`): gearbox.clutch_release_cylinder
- NOT HELD | coolant_reservoir | 0.00 | no joint says what holds it (`by`): body.coolant_reservoir.1, body.coolant_reservoir.2
- NOT HELD | cooling_fans | 0.00 | no joint says what holds it (`by`): radiator.cooling_fans.1, radiator.cooling_fans.2, radiator.cooling_fans.3, radiator.cooling_fans.4
- NOT HELD | crank_sensor_connector | 0.00 | no joint says what holds it (`by`): timing_cover_upper.crank_sensor_connector
- NOT HELD | crank_sensor_plate | 0.00 | no joint says what holds it (`by`): crank_pulley_boss.sensor_plate
- NOT HELD | cylinder_head | 0.00 | no joint says what holds it (`by`): head.deck
- NOT HELD | duct_bracket | 0.00 | no joint says what holds it (`by`): body.duct_bracket
- NOT HELD | egr_boost_solenoid | 0.00 | no joint says what holds it (`by`): valve_bracket.egr_boost_solenoid
- NOT HELD | exhaust_heat_shield | 0.00 | no joint says what holds it (`by`): exhaust_manifold.exhaust_heat_shield.1, exhaust_manifold.exhaust_heat_shield.2, exhaust_manifold.exhaust_heat_shield.3, exhaust_manifold.exhaust_heat_shield.4
- NOT HELD | exhaust_manifold | 0.00 | no joint says what holds it (`by`): cylinder_head.exhaust_manifold
- NOT HELD | fuse_box | 0.00 | no joint says what holds it (`by`): body.fuse_box
- NOT HELD | headlamps | 0.00 | no joint says what holds it (`by`): body.headlamps.1, body.headlamps.2
- NOT HELD | ignition_coils | 0.00 | no joint says what holds it (`by`): valve_cover.ignition_coils.1, valve_cover.ignition_coils.2, valve_cover.ignition_coils.3, valve_cover.ignition_coils.4
- NOT HELD | intake_manifold | 0.00 | no joint says what holds it (`by`): head.intake, head.intake.1, head.intake.2, head.intake.3
- NOT HELD | joint_pipe | 0.00 | no joint says what holds it (`by`): catalytic_converter.joint_pipe, exhaust_heat_shield.joint_pipe.1, exhaust_heat_shield.joint_pipe.2, turbocharger.joint_pipe
- NOT HELD | maf_sensor | 0.00 | no joint says what holds it (`by`): air_box.maf_sensor
- NOT HELD | oil_cap | 0.00 | no joint says what holds it (`by`): valve_cover.oil_cap
- NOT HELD | oil_cooler | 0.00 | no joint says what holds it (`by`): engine_block.oil_cooler
- NOT HELD | oil_separator | 0.00 | no joint says what holds it (`by`): body.oil_separator
- NOT HELD | power_steering_adjuster | 0.00 | no joint says what holds it (`by`): engine_block.power_steering_adjuster.1, engine_block.power_steering_adjuster.2
- NOT HELD | power_steering_pulley | 0.00 | no joint says what holds it (`by`): power_steering_pump.pulley
- NOT HELD | power_steering_reservoir | 0.00 | no joint says what holds it (`by`): body.power_steering_reservoir
- NOT HELD | pulsation_damper | 0.00 | no joint says what holds it (`by`): body.pulsation_damper
- NOT HELD | purge_canister | 0.00 | no joint says what holds it (`by`): body.purge_canister
- NOT HELD | purge_solenoid | 0.00 | no joint says what holds it (`by`): valve_bracket.purge_solenoid
- NOT HELD | radiator | 0.00 | no joint says what holds it (`by`): radiator_mounts.radiator.1, radiator_mounts.radiator.2, radiator_mounts.radiator.3
- NOT HELD | radiator_cap | 0.00 | no joint says what holds it (`by`): radiator.cap
- NOT HELD | radiator_mounts | 0.00 | no joint says what holds it (`by`): body.radiator_mounts.1, body.radiator_mounts.2
- NOT HELD | solenoid_bracket | 0.00 | no joint says what holds it (`by`): valve_cover.solenoid_bracket
- NOT HELD | thermostat_cover | 0.00 | no joint says what holds it (`by`): thermostat_housing.thermostat_cover
- NOT HELD | timing_backplate | 0.00 | no joint says what holds it (`by`): cylinder_head.timing_backplate, engine_block.timing_backplate
- NOT HELD | timing_tensioner_spring | 0.00 | no joint says what holds it (`by`): engine_block.timing_tensioner_spring, timing_tensioner.spring
- NOT HELD | turbocharger | 0.00 | no joint says what holds it (`by`): exhaust_heat_shield.turbocharger.1, exhaust_heat_shield.turbocharger.2, exhaust_manifold.turbocharger
- NOT HELD | valve_bracket | 0.00 | no joint says what holds it (`by`): body.valve_bracket
- NOT HELD | valve_cover | 0.00 | no joint says what holds it (`by`): cylinder_head.valve_cover, cam_sensor.valve_cover.1, cam_sensor.valve_cover.2, timing_cover_upper.valve_cover.1
- NOT HELD | vtcs_switch | 0.00 | no joint says what holds it (`by`): valve_bracket.vtcs_switch
- NOT HELD | vtcs_valves | 0.00 | no joint says what holds it (`by`): manifold.vtcs_valve, manifold.vtcs_actuator
- NOT HELD | washer_tank | 0.00 | no joint says what holds it (`by`): body.washer_tank
- NOT HELD | water_inlet_pipe | 0.00 | no joint says what holds it (`by`): water_inlet_gasket.water_inlet_pipe
- NOT HELD | xenon_ballast | 0.00 | no joint says what holds it (`by`): body.xenon_ballast
- NOT HELD | xenon_igniter | 0.00 | no joint says what holds it (`by`): xenon_ballast.xenon_igniter
- POKES IN | ac_cooler_pipe_1.fittings.2 | 0.40 | ac_cooler_pipe_1 goes 0.40 into ac_cooler_pipe_1_fittings
- POKES IN | ac_cooler_pipe_1.fittings.3 | 0.34 | ac_cooler_pipe_1 goes 0.34 into ac_cooler_pipe_1_fittings
- POKES IN | ac_cooler_pipe_2.fittings.2 | 0.39 | ac_cooler_pipe_2 goes 0.39 into ac_cooler_pipe_2_fittings
- POKES IN | ac_cooler_pipe_2.fittings.3 | 0.39 | ac_cooler_pipe_2 goes 0.39 into ac_cooler_pipe_2_fittings
- POKES IN | ac_flexible_hose_lo.fittings.1 | 0.42 | ac_flexible_hose_lo goes 0.42 into ac_flexible_hose_lo_fittings
- POKES IN | air_box.maf_sensor | 0.73 | air_box goes 0.73 into maf_sensor
- POKES IN | brake_booster.brake_master_cylinder | 0.40 | brake_booster goes 0.40 into brake_master_cylinder
- POKES IN | cam_sensor.valve_cover.1 | 1.47 | cam_sensor goes 1.47 into valve_cover
- POKES IN | cam_sensor.valve_cover.2 | 1.49 | cam_sensor goes 1.49 into valve_cover
- POKES IN | exhaust_manifold.exhaust_heat_shield.1 | 1.46 | exhaust_heat_shield goes 1.46 into exhaust_manifold
- POKES IN | exhaust_manifold.exhaust_heat_shield.2 | 1.87 | exhaust_heat_shield goes 1.87 into exhaust_manifold
- POKES IN | exhaust_manifold.exhaust_heat_shield.3 | 0.78 | exhaust_heat_shield goes 0.78 into exhaust_manifold
- POKES IN | exhaust_manifold.exhaust_heat_shield.4 | 2.17 | exhaust_heat_shield goes 2.17 into exhaust_manifold
- POKES IN | gearbox.clutch_release_cylinder | 0.99 | clutch_release_cylinder goes 0.99 into gearbox
- POKES IN | intake_manifold.accelerator_cable_fittings | 1.97 | accelerator_cable_fittings goes 1.97 into intake_manifold
- POKES IN | manifold.vtcs_actuator | 0.44 | vtcs_valves goes 0.44 into intake_manifold
- POKES IN | power_steering_reservoir.ps_reservoir_return_hose_fittings | 0.43 | power_steering_reservoir goes 0.43 into ps_reservoir_return_hose_fittings
- POKES IN | power_steering_reservoir.ps_suction_hose_fittings | 0.68 | power_steering_reservoir goes 0.68 into ps_suction_hose_fittings
- POKES IN | radiator.cap | 0.95 | radiator goes 0.95 into radiator_cap
- POKES IN | radiator.cooling_fans.1 | 0.50 | cooling_fans goes 0.50 into radiator
- POKES IN | radiator.cooling_fans.2 | 0.50 | radiator goes 0.50 into cooling_fans
- POKES IN | radiator.cooling_fans.3 | 0.50 | cooling_fans goes 0.50 into radiator
- POKES IN | radiator.cooling_fans.4 | 0.50 | cooling_fans goes 0.50 into radiator
- POKES IN | radiator.cooling_fans.5 | 0.60 | cooling_fans goes 0.60 into radiator
- POKES IN | radiator.cooling_fans.6 | 0.60 | cooling_fans goes 0.60 into radiator
- POKES IN | radiator.cooling_fans.7 | 0.60 | cooling_fans goes 0.60 into radiator
- POKES IN | radiator.cooling_fans.8 | 0.60 | radiator goes 0.60 into cooling_fans
- POKES IN | radiator_mounts.radiator.1 | 0.80 | radiator_mounts goes 0.80 into radiator
- POKES IN | radiator_mounts.radiator.2 | 0.80 | radiator_mounts goes 0.80 into radiator
- POKES IN | radiator_mounts.radiator.3 | 0.80 | radiator_mounts goes 0.80 into radiator
- POKES IN | rail.damper | 0.55 | fuel_distributor_fittings goes 0.55 into fuel_distributor
- POKES IN | thermostat_cover.thermostat_gasket | 0.53 | thermostat_gasket goes 0.53 into thermostat_cover
- POKES IN | thermostat_housing.thermostat_cover | 0.50 | thermostat_cover goes 0.50 into thermostat_housing
- POKES IN | throttle_body.accelerator_cable_fittings | 0.18 | accelerator_cable_fittings goes 0.18 into throttle_body
- POKES IN | throttle_elbow.elbow_fitting | 0.65 | throttle_elbow goes 0.65 into elbow_fitting
- POKES IN | turbocharger.turbo_coolant_in_fittings | 1.04 | turbocharger goes 1.04 into turbo_coolant_in_fittings
- POKES IN | turbocharger.turbo_coolant_out_fittings | 1.01 | turbo_coolant_out_fittings goes 1.01 into turbocharger
- POKES IN | valve_bracket.egr_boost_solenoid | 0.24 | egr_boost_solenoid goes 0.24 into valve_bracket
- POKES IN | valve_bracket.purge_solenoid | 0.20 | valve_bracket goes 0.20 into purge_solenoid
- POKES IN | valve_bracket.vtcs_switch | 0.34 | valve_bracket goes 0.34 into vtcs_switch
- POKES IN | valve_cover.ignition_coils.1 | 0.35 | valve_cover goes 0.35 into ignition_coils
- POKES IN | valve_cover.ignition_coils.2 | 0.20 | valve_cover goes 0.20 into ignition_coils
- POKES IN | valve_cover.ignition_coils.3 | 0.37 | valve_cover goes 0.37 into ignition_coils
- POKES IN | valve_cover.ignition_coils.4 | 0.20 | valve_cover goes 0.20 into ignition_coils
- POKES IN | valve_cover.oil_cap | 1.64 | valve_cover goes 1.64 into oil_cap
- POKES IN | valve_cover.solenoid_bracket | 0.19 | solenoid_bracket goes 0.19 into valve_cover

## locks (7)
- FLOATS | lock_trunk_panel | 17.00 | and 16 parts on it (lock_trunk_lid, lock_trunk_cable, lock_trunk_trim, lock_trunk_trim_fasteners ...) at (0.1, 313.2, -7.6). failing joints: trunk.lid (apart), trunk.panel (apart)
- NOT HELD | conlock_latch_spring | 0.00 | no joint says what holds it (`by`): conlock.latch_spring_plate, conlock.latch_spring_handle
- NOT HELD | conlock_lid_outer | 0.00 | no joint says what holds it (`by`): conlock.lid_rest
- NOT HELD | lock_actuator | 0.00 | no joint says what holds it (`by`): latch.actuator
- NOT HELD | lock_key_switch | 0.00 | no joint says what holds it (`by`): key_switch.cylinder
- NOT HELD | lock_switch | 0.00 | no joint says what holds it (`by`): switch.seat, switch.loom_clip, switch.loom_clip:r
- NOT HELD | lock_trunk_lid | 0.00 | no joint says what holds it (`by`): trunk.lid

## mirrors (5)
- NOT HELD | mirror_actuator | 0.00 | no joint says what holds it (`by`): actuator.arm
- NOT HELD | mirror_base | 0.00 | no joint says what holds it (`by`): gasket.base
- NOT HELD | mirror_glass | 0.00 | no joint says what holds it (`by`): glass.holder
- NOT HELD | mirror_housing | 0.00 | no joint says what holds it (`by`): housing.arm
- NOT HELD | mirror_switch_knob | 0.00 | no joint says what holds it (`by`): switch.knob

## roof (5)
- FLOATS | roof_header | 30.00 | and 29 parts on it (roof_fabric, roof_bow, roof_weatherstrip, roof_latch_base ...) at (0.0, 124.4, 36.0). failing joints: roof.body.header (apart)
- IN PIECES | roof_latch_spring | 1.83 | 2 pieces that don't touch, the gap is the largest between them: (43.4, 128.5, 36.5) to (43.8, 130.8, 36.9); (43.4, 132.4, 37.5) to (43.8, 133.3, 37.9)
- NOT HELD | roof_fabric | 0.00 | no joint says what holds it (`by`): roof.bow.fabric
- NOT HELD | roof_striker | 0.00 | no joint says what holds it (`by`): roof.striker.seat
- NOT HELD | roof_weatherstrip | 0.00 | no joint says what holds it (`by`): roof.bow.weatherstrip, roof.header.weatherstrip

## speakers (9)
- FLOATS | speaker_deck | 27.00 | and 26 parts on it (speaker_housing, speaker_net, speaker_harness, speaker_lid ...) at (0.0, 216.2, -10.7). no joint to the rest of the car
- NOT HELD | speaker_amp_cover | 0.00 | no joint says what holds it (`by`): housing.amp_cover
- NOT HELD | speaker_connector | 0.00 | no joint says what holds it (`by`): housing.connector
- NOT HELD | speaker_end_cover_L | 0.00 | no joint says what holds it (`by`): housing.end_cover_L
- NOT HELD | speaker_end_cover_R | 0.00 | no joint says what holds it (`by`): housing.end_cover_R
- NOT HELD | speaker_grille_L | 0.00 | no joint says what holds it (`by`): housing.grille_L
- NOT HELD | speaker_grille_R | 0.00 | no joint says what holds it (`by`): housing.grille_R
- NOT HELD | speaker_net | 0.00 | no joint says what holds it (`by`): housing.net_cap_L, housing.net_cap_R, housing.net_hem, housing.net_edge
- NOT HELD | speaker_net_strap | 0.00 | no joint says what holds it (`by`): housing.strap, net.strap

## undertray (3)
- NOT HELD | tray_cut_lines | 0.00 | no joint says what holds it (`by`): tray_cover.tray_cut_lines.d, tray_cover.tray_cut_lines.p
- NOT HELD | tray_offcut_d | 0.00 | no joint says what holds it (`by`): tray_cover.tray_offcut_d
- NOT HELD | tray_offcut_p | 0.00 | no joint says what holds it (`by`): tray_cover.tray_offcut_p

## vents (10)
- NOT HELD | vent_cl_ball | 0.00 | no joint says what holds it (`by`): vent_cl.ball, vent_cl.ball.felt, vent_cl.ball.ring
- NOT HELD | vent_cl_pad_bottom | 0.00 | no joint says what holds it (`by`): vent_cl.pad_bottom
- NOT HELD | vent_cl_pad_top | 0.00 | no joint says what holds it (`by`): vent_cl.pad_top
- NOT HELD | vent_cl_ring | 0.00 | no joint says what holds it (`by`): vent_cl.dash, vent_cl.ring
- NOT HELD | vent_cr_ball | 0.00 | no joint says what holds it (`by`): vent_cr.ball, vent_cr.ball.felt, vent_cr.ball.ring
- NOT HELD | vent_cr_ring | 0.00 | no joint says what holds it (`by`): vent_cr.dash, vent_cr.ring
- NOT HELD | vent_l_ball | 0.00 | no joint says what holds it (`by`): vent_l.ball, vent_l.ball.felt, vent_l.ball.ring
- NOT HELD | vent_l_ring | 0.00 | no joint says what holds it (`by`): vent_l.dash, vent_l.ring
- NOT HELD | vent_r_ball | 0.00 | no joint says what holds it (`by`): vent_r.ball, vent_r.ball.felt, vent_r.ball.ring
- NOT HELD | vent_r_ring | 0.00 | no joint says what holds it (`by`): vent_r.dash, vent_r.ring

## Only on the passenger's side (3)
- FLOATS | door_trim_handle_pull_r | 1.00 | at (-63.7, 118.4, -21.2). failing joints: trim_pull_top_r (apart), trim_pull_top_r:r (no contact)
- FLOATS | door_trim_pull_cover_r | 1.00 | at (-62.1, 115.4, -12.9). failing joints: trim_pull_cover:r (apart)
- NOT HELD | door_trim_handle_pull_r | 0.00 | no joint says what holds it (`by`): trim_pull_top_r, trim_pull_top_r:r
