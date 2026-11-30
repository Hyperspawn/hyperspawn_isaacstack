# Copyright (c) 2024, Hyperspawn Robotics. All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Configuration for Dropbear humanoid robot."""

import os
from isaaclab.assets.articulation import ArticulationCfg
from isaaclab.sim import RigidBodyPropertiesCfg, ArticulationRootPropertiesCfg, UsdFileCfg
from isaaclab.actuators import ImplicitActuatorCfg

##
# Configuration
##

# Get the current directory path
HYPERSPAWN_DROPBEAR_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DROPBEAR_USD_PATH = os.path.join(HYPERSPAWN_DROPBEAR_DIR, "../../isaac_assets/dropbear.usd")

# Joint definitions for Dropbear humanoid robot
# 22 actuated joints in action order
DROPBEAR_JOINTS = [
    # Left Hand/Arm (5 DOF)
    "LH_yaw", "LH_pitch", "LH_roll", "LH_elbow_joint", "LH_wrist_roll",
    # Right Hand/Arm (5 DOF)
    "RH_yaw", "RH_pitch", "RH_roll", "RH_elbow_joint", "RH_wrist_roll",
    # Pelvic Girdle (4 DOF)
    "PG_left_leg_pitch", "PG_left_leg_roll", "PG_right_leg_pitch", "PG_right_leg_roll",
    # Left Leg (4 DOF)
    "LL_hip_joint", "LL_knee_actuator_joint", "LL_Revolute87", "LL_Revolute88",
    # Right Leg (4 DOF)
    "RL_hip_joint", "RL_knee_actuator_joint", "RL_Revolute87", "RL_Revolute88",
]

# Neck joints (6 DOF) - optional for control
DROPBEAR_NECK_JOINTS = [
    "head_LeadScrew1", "head_LeadScrew2", "head_LeadScrew3",
    "head_LeadScrew4", "head_LeadScrew5", "head_LeadScrew6",
]

##
# Robot Configurations
##

DROPBEAR_CFG = ArticulationCfg(
    prim_path="/World/Robot",
    spawn=UsdFileCfg(
        usd_path=DROPBEAR_USD_PATH,
        rigid_props=RigidBodyPropertiesCfg(
            disable_gravity=False,
            max_depenetration_velocity=10.0,
            enable_gyroscopic_forces=True,
        ),
        articulation_props=ArticulationRootPropertiesCfg(
            enabled_self_collisions=True,
            solver_position_iteration_count=8,
            solver_velocity_iteration_count=1,
            fix_root_link=False,  # Free-floating base for locomotion
        ),
    ),
    init_state=ArticulationCfg.InitialStateCfg(
        joint_pos={
            # Arms in neutral position
            "LH_yaw": 0.0, "LH_pitch": 0.0, "LH_roll": 0.0, 
            "LH_elbow_joint": -0.5, "LH_wrist_roll": 0.0,
            "RH_yaw": 0.0, "RH_pitch": 0.0, "RH_roll": 0.0,
            "RH_elbow_joint": -0.5, "RH_wrist_roll": 0.0,
            # Pelvic girdle neutral
            "PG_left_leg_pitch": 0.0, "PG_left_leg_roll": 0.0,
            "PG_right_leg_pitch": 0.0, "PG_right_leg_roll": 0.0,
            # Legs in standing position
            "LL_hip_joint": -0.2, "LL_knee_actuator_joint": 0.4,
            "LL_Revolute87": -0.2, "LL_Revolute88": 0.0,
            "RL_hip_joint": -0.2, "RL_knee_actuator_joint": 0.4,
            "RL_Revolute87": -0.2, "RL_Revolute88": 0.0,
            # Neck neutral
            **{joint: 0.0 for joint in DROPBEAR_NECK_JOINTS}
        },
        pos=(0.0, 0.0, 1.0),  # Start 1m above ground
        rot=(1.0, 0.0, 0.0, 0.0),  # Identity quaternion
    ),
    actuators={
        "body": ImplicitActuatorCfg(
            joint_names_expr=DROPBEAR_JOINTS,
            effort_limit=150.0,
            velocity_limit=100.0,
            stiffness=80.0,
            damping=4.0,
            friction=0.01,
        ),
        "neck": ImplicitActuatorCfg(
            joint_names_expr=DROPBEAR_NECK_JOINTS,
            effort_limit=50.0,
            velocity_limit=50.0,
            stiffness=100.0,
            damping=5.0,
            friction=0.01,
        ),
    },
    soft_joint_pos_limit_factor=0.95,
)

# Fixed base configuration for standing tasks
DROPBEAR_FIXED_CFG = DROPBEAR_CFG.copy()
DROPBEAR_FIXED_CFG.spawn.articulation_props.fix_root_link = True
DROPBEAR_FIXED_CFG.init_state.pos = (0.0, 0.0, 0.0)









