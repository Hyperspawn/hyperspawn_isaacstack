# Copyright (c) 2024, Hyperspawn Robotics. All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Environment for Dropbear humanoid locomotion with velocity tracking."""

import math
import torch
from typing import Dict, Any

import isaaclab.envs.mdp as mdp
from isaaclab.envs import ManagerBasedRLEnv, ManagerBasedRLEnvCfg
from isaaclab.managers import ActionTermCfg, ObservationTermCfg, RewardTermCfg, TerminationTermCfg, CurriculumTermCfg
from isaaclab.scene import InteractiveSceneCfg
from isaaclab.utils import configclass
from isaaclab.assets import AssetBaseCfg
from isaaclab.sim import SimulationCfg

from hyperspawn_dropbear.assets.robots.dropbear import DROPBEAR_CFG

##
# Pre-defined configs
##
from isaaclab.terrains import TerrainImporterCfg
from isaaclab.terrains.config.rough import ROUGH_TERRAINS_CFG

@configclass
class DropbearVelocityCfg(ManagerBasedRLEnvCfg):
    """Configuration for Dropbear velocity tracking environment."""
    
    # Environment settings
    episode_length_s: float = 20.0
    decimation: int = 4
    action_scale: float = 0.25
    action_space: int = 22  # Number of actuated joints
    observation_space: int = 48  # Will be computed based on observation terms
    
    # Simulation settings
    sim: SimulationCfg = SimulationCfg(
        dt=1.0 / 200.0,
        render_interval=decimation,
    )
    
    # Scene settings
    scene: InteractiveSceneCfg = InteractiveSceneCfg(
        num_envs=4096, env_spacing=4.0, replicate_physics=True
    )
    
    # Terrain
    terrain = TerrainImporterCfg(
        prim_path="/World/ground",
        terrain_type="generator",
        terrain_generator=ROUGH_TERRAINS_CFG,
        max_init_terrain_level=5,
        collision_group=-1,
        physics_material=None,
        visual_material=None,
        debug_vis=False,
    )
    
    def __post_init__(self):
        """Post initialization."""
        # Add robot to scene
        self.scene.articulations = {"robot": DROPBEAR_CFG}
        
        # Add lights
        self.scene.lights = {
            "sun_light": AssetBaseCfg(
                prim_path="/World/skyLight",
                spawn=None,  # Use default sky light
            ),
        }

    # MDP settings
    actions: Dict[str, ActionTermCfg] = {
        "joint_pos": ActionTermCfg(
            class_type=mdp.JointPositionActionCfg,
            asset_name="robot",
            joint_names=[".*"],  # All joints
            scale=action_scale,
            use_default_offset=True,
        )
    }

    observations: Dict[str, ObservationTermCfg] = {
        "policy": ObservationTermCfg(
            func=mdp.concatenate_terms,
            terms=[
                # Base state
                ("base_lin_vel", {"func": mdp.base_lin_vel, "params": {"asset_cfg": {"name": "robot"}}}),
                ("base_ang_vel", {"func": mdp.base_ang_vel, "params": {"asset_cfg": {"name": "robot"}}}),
                ("projected_gravity", {"func": mdp.projected_gravity, "params": {"asset_cfg": {"name": "robot"}}}),
                # Joint state
                ("joint_pos", {"func": mdp.joint_pos_rel, "params": {"asset_cfg": {"name": "robot"}}}),
                ("joint_vel", {"func": mdp.joint_vel_rel, "params": {"asset_cfg": {"name": "robot"}}}),
                # Command
                ("velocity_commands", {"func": mdp.generated_commands, "params": {"command_name": "base_velocity"}}),
                # Previous actions
                ("last_action", {"func": mdp.last_action}),
            ],
        )
    }

    # Reward settings
    rewards: Dict[str, RewardTermCfg] = {
        # Locomotion rewards
        "track_lin_vel_xy_exp": RewardTermCfg(
            func=mdp.track_lin_vel_xy_exp, weight=1.5, params={"command_name": "base_velocity", "std": math.sqrt(0.25)}
        ),
        "track_ang_vel_z_exp": RewardTermCfg(
            func=mdp.track_ang_vel_z_exp, weight=0.75, params={"command_name": "base_velocity", "std": math.sqrt(0.25)}
        ),
        # Regularization rewards
        "lin_vel_z_l2": RewardTermCfg(func=mdp.lin_vel_z_l2, weight=-2.0),
        "ang_vel_xy_l2": RewardTermCfg(func=mdp.ang_vel_xy_l2, weight=-0.05),
        "dof_torques_l2": RewardTermCfg(func=mdp.joint_torques_l2, weight=-1e-5),
        "dof_acc_l2": RewardTermCfg(func=mdp.joint_acc_l2, weight=-2.5e-7),
        "action_rate_l2": RewardTermCfg(func=mdp.action_rate_l2, weight=-0.01),
        # Penalty rewards
        "feet_air_time": RewardTermCfg(
            func=mdp.feet_air_time,
            weight=0.125,
            params={
                "sensor_cfg": {"name": "contact_forces", "body_names": ["LL_Revolute88", "RL_Revolute88"]},
                "command_name": "base_velocity",
                "threshold": 0.5,
            },
        ),
        "undesired_contacts": RewardTermCfg(
            func=mdp.undesired_contacts,
            weight=-1.0,
            params={"sensor_cfg": {"name": "contact_forces", "body_names": ["base_link", "torso.*", "LH_.*", "RH_.*"]}},
        ),
        # Orientation reward
        "flat_orientation_l2": RewardTermCfg(func=mdp.flat_orientation_l2, weight=-5.0),
        # Base height reward
        "base_height_l2": RewardTermCfg(
            func=mdp.base_height_l2, weight=-0.5, params={"target_height": 1.0}
        ),
    }

    # Termination settings
    terminations: Dict[str, TerminationTermCfg] = {
        "time_out": TerminationTermCfg(func=mdp.time_out, time_out=True),
        "base_contact": TerminationTermCfg(
            func=mdp.illegal_contact,
            params={"sensor_cfg": {"name": "contact_forces", "body_names": ["base_link"]}, "threshold": 1.0},
        ),
        "base_height": TerminationTermCfg(
            func=mdp.base_height, params={"minimum_height": 0.3, "maximum_height": 2.0}
        ),
    }

    # Command settings
    commands: Dict[str, Any] = {
        "base_velocity": mdp.UniformVelocityCommandCfg(
            asset_name="robot",
            heading_command=True,
            heading_control_stiffness=0.5,
            rel_standing_envs=0.02,
            rel_heading_envs=1.0,
            ranges={
                "lin_vel_x": [-1.0, 1.0],
                "lin_vel_y": [-1.0, 1.0],
                "ang_vel_z": [-1.0, 1.0],
                "heading": [-math.pi, math.pi],
            },
        )
    }

    # Curriculum settings
    curriculum: Dict[str, CurriculumTermCfg] = {
        "terrain": CurriculumTermCfg(func=mdp.terrain_levels_vel)
    }

class DropbearVelocityEnv(ManagerBasedRLEnv):
    """Environment for Dropbear humanoid velocity tracking."""
    
    cfg: DropbearVelocityCfg

    def __init__(self, cfg: DropbearVelocityCfg, render_mode: str | None = None, **kwargs):
        """Initialize the environment."""
        super().__init__(cfg, render_mode, **kwargs)

    def _get_observations(self) -> dict:
        """Compute observations."""
        obs = super()._get_observations()
        # Add any custom observation processing here if needed
        return obs
