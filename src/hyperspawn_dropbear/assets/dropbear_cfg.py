# src/hyperspawn_dropbear/assets/dropbear_cfg.py
from isaaclab.assets.articulation import ArticulationCfg
from isaaclab.sim import RigidBodyPropertiesCfg, ArticulationRootPropertiesCfg, UsdFileCfg
from isaaclab.actuators import ImplicitActuatorCfg

DROPBEAR_USD = r"H:\dropbear\hyperspawn_isaacstack\isaac_assets\dropbear.usd"
DROPBEAR_PRIM = "/World/Dropbear"

# 22 actuated joints in YOUR action order (update these names to match your USD)
ACTIVE_22 = [
    "LH_yaw", "LH_pitch", "LH_roll", "LH_elbow_joint", "LH_wrist_roll",
    "RH_yaw", "RH_pitch", "RH_roll", "RH_elbow_joint", "RH_wrist_roll",
    "PG_left_leg_pitch", "PG_left_leg_roll", "PG_right_leg_pitch", "PG_right_leg_roll",
    "LL_hip_joint", "LL_knee_actuator_joint", "RL_hip_joint", "RL_knee_actuator_joint",
    "LL_Revolute87", "LL_Revolute88", "RL_Revolute87", "RL_Revolute88",
]

# Optional 6 neck steppers (not part of action unless you add them)
NECK_6 = [
    "head_LeadScrew1", "head_LeadScrew2", "head_LeadScrew3",
    "head_LeadScrew4", "head_LeadScrew5", "head_LeadScrew6",
]

DropbearCfg = ArticulationCfg(
    prim_path=DROPBEAR_PRIM,
    spawn=UsdFileCfg(
        usd_path=DROPBEAR_USD,
        rigid_props=RigidBodyPropertiesCfg(
            disable_gravity=False,
            max_depenetration_velocity=5.0,
        ),
        articulation_props=ArticulationRootPropertiesCfg(
            enabled_self_collisions=True,
            solver_position_iteration_count=8,
            solver_velocity_iteration_count=1,
            fix_root_link=True,   # fixed base for now
        ),
    ),
    init_state=ArticulationCfg.InitialStateCfg(
        joint_pos={j: 0.0 for j in (ACTIVE_22 + NECK_6)},
        pos=(0.0, 0.0, 0.0),
        rot=(1.0, 0.0, 0.0, 0.0),
    ),
    actuators={
        "main_pd": ImplicitActuatorCfg(
            joint_names_expr=ACTIVE_22,
            effort_limit_sim=120.0, velocity_limit_sim=100.0,
            stiffness=8000.0, damping=120.0,
        ),
        "neck_pd": ImplicitActuatorCfg(
            joint_names_expr=NECK_6,
            effort_limit_sim=80.0, velocity_limit_sim=60.0,
            stiffness=12000.0, damping=150.0,
        ),
    },
)
