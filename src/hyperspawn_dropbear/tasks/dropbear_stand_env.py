from dataclasses import dataclass
import isaaclab.envs.mdp as mdp
from isaaclab.envs import ManagerBasedRLEnv, ManagerBasedRLEnvCfg
from isaaclab.managers import ActionTermCfg, ObservationTermCfg, RewardTermCfg, TerminationTermCfg
from isaaclab.scene import InteractiveSceneCfg
from isaaclab.utils import configclass
from hyperspawn_dropbear.assets import DropbearCfg

@configclass
class DropbearStandCfg(ManagerBasedRLEnvCfg):
    decimation: int = 2
    episode_length_s: float = 20.0
    sim_device: str = "cuda:0"   # or "cpu"
    action_scale: float = 0.4

    # Scene settings
    scene: InteractiveSceneCfg = InteractiveSceneCfg(
        num_envs=16,
        env_spacing=5.0,
        replicate_physics=True
    )

    def __post_init__(self):
        # Add robot to scene
        self.scene.articulations = {"robot": DropbearCfg}

    # Manager configurations with proper function references
    actions = {
        "pd_target": ActionTermCfg(
            class_type="JointPositionAction",
            asset_name="robot"
        )
    }

    observations = {
        "qpos": ObservationTermCfg(
            func=mdp.joint_pos,
            params={"asset_cfg": {"name": "robot"}}
        ),
        "qvel": ObservationTermCfg(
            func=mdp.joint_vel,
            params={"asset_cfg": {"name": "robot"}}
        ),
        "base_imu": ObservationTermCfg(
            func=mdp.base_lin_vel,
            params={"asset_cfg": {"name": "robot"}}
        )
    }

    rewards = {
        "upright": RewardTermCfg(
            func=mdp.base_height_l2,
            params={"asset_cfg": {"name": "robot"}},
            weight=2.0
        ),
        "action_reg": RewardTermCfg(
            func=mdp.action_l2,
            weight=-0.01
        ),
        "joint_limits": RewardTermCfg(
            func=mdp.joint_deviation_l1,
            params={"asset_cfg": {"name": "robot"}},
            weight=-0.5
        )
    }

    terminations = {
        "timeout": TerminationTermCfg(
            func=mdp.time_out,
            time_out=True
        )
    }

class DropbearStandEnv(ManagerBasedRLEnv):
    cfg: DropbearStandCfg
