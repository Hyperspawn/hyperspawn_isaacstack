#!/usr/bin/env python3

# Copyright (c) 2024, Hyperspawn Robotics. All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Script to play a checkpoint if an RL agent from RSL-RL."""

import argparse
import sys
import os

# Add the source directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../src"))

from isaaclab.app import AppLauncher

# Add argparse arguments
parser = argparse.ArgumentParser(description="Play policy from RSL-RL.")
parser.add_argument("--task", type=str, default=None, help="Name of the task.")
parser.add_argument("--checkpoint", type=str, default=None, help="Pytorch model checkpoint to load.")
parser.add_argument(
    "--checkpoint_path",
    type=str,
    default=None,
    help="Path to the directory containing checkpoints. Defaults to 'logs/rsl_rl/<task>'.",
)
parser.add_argument("--num_envs", type=int, default=None, help="Number of environments to simulate.")
parser.add_argument("--use_last_checkpoint", action="store_true", help="Use the last saved checkpoint.")

# append AppLauncher cli args
AppLauncher.add_app_launcher_args(parser)
# parse the arguments
args_cli = parser.parse_args()

# launch omniverse app
app_launcher = AppLauncher(args_cli)
simulation_app = app_launcher.app

"""Rest everything follows."""

import gymnasium as gym
import os
import torch

from rsl_rl.runners import OnPolicyRunner

# Import extensions to set up environment tasks
import hyperspawn_dropbear.tasks  # noqa: F401
import hyperspawn_dropbear  # noqa: F401

from isaaclab.envs import ManagerBasedRLEnv, ManagerBasedRLEnvCfg
from isaaclab.envs.ui import RslRlVecEnvWrapper
from isaaclab.utils.dict import print_dict
from isaaclab.utils.io import load_pickle, load_yaml


def main():
    """Play with RSL-RL agent."""
    # parse configuration
    env_cfg: ManagerBasedRLEnvCfg = gym.make(args_cli.task, cfg=None).unwrapped.cfg
    agent_cfg = gym.make(args_cli.task, cfg=None).unwrapped.agent_cfg

    # override configurations with non-hydra CLI arguments
    if args_cli.num_envs is not None:
        env_cfg.scene.num_envs = args_cli.num_envs

    # create isaac environment
    env = gym.make(args_cli.task, cfg=env_cfg)
    # wrap around environment for rsl-rl
    env = RslRlVecEnvWrapper(env)

    # specify directory for logging experiments
    if args_cli.checkpoint_path is None:
        log_root_path = os.path.join("logs", "rsl_rl", args_cli.task)
        log_root_path = os.path.abspath(log_root_path)
        print(f"[INFO] Loading experiment from directory: {log_root_path}")
        resume_path = get_checkpoint_path(log_root_path, args_cli.checkpoint, args_cli.use_last_checkpoint)
    else:
        resume_path = args_cli.checkpoint_path

    # load previously trained model
    print(f"[INFO] Loading model checkpoint from: {resume_path}")

    # create runner from rsl-rl
    runner = OnPolicyRunner(env, agent_cfg, device=env.unwrapped.device)
    runner.load(resume_path)

    # obtain the trained policy for inference
    policy = runner.get_inference_policy(device=env.unwrapped.device)

    # reset environment
    env.reset()
    # simulate environment
    while simulation_app.is_running():
        # run everything in inference mode
        with torch.inference_mode():
            # agent stepping
            actions = policy(env.get_observations())
            # env stepping
            env.step(actions)


def get_checkpoint_path(log_root_path: str, checkpoint: str = None, use_last_checkpoint: bool = True) -> str:
    """Get path to the checkpoint file."""
    if use_last_checkpoint:
        # find the last checkpoint
        checkpoints = [d for d in os.listdir(log_root_path) if os.path.isdir(os.path.join(log_root_path, d))]
        checkpoints.sort()
        checkpoint_dir = checkpoints[-1]
        checkpoint_path = os.path.join(log_root_path, checkpoint_dir)
        # find the last checkpoint file
        checkpoint_files = [f for f in os.listdir(checkpoint_path) if f.endswith(".pth")]
        checkpoint_files.sort()
        checkpoint_file = checkpoint_files[-1]
        checkpoint_path = os.path.join(checkpoint_path, checkpoint_file)
    else:
        checkpoint_path = os.path.join(log_root_path, checkpoint)

    return checkpoint_path


if __name__ == "__main__":
    # run the main function
    main()
    # close sim app
    simulation_app.close()
