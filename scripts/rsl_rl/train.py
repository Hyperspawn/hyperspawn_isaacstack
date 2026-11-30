#!/usr/bin/env python3

# Copyright (c) 2024, Hyperspawn Robotics. All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Script to train RL policies with RSL-RL."""

import argparse
import sys
import os

# Add the source directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../src"))

from isaaclab.app import AppLauncher

# Add argparse arguments
parser = argparse.ArgumentParser(description="Train an RL agent with RSL-RL.")
parser.add_argument("--video", action="store_true", default=False, help="Record videos during training.")
parser.add_argument("--video_length", type=int, default=200, help="Length of the recorded video (in steps).")
parser.add_argument("--video_interval", type=int, default=2000, help="Interval between video recordings (in steps).")
parser.add_argument(
    "--disable_fabric", action="store_true", default=False, help="Disable fabric and use other PyTorch Lightning strategies."
)
parser.add_argument("--num_envs", type=int, default=None, help="Number of environments to simulate.")
parser.add_argument("--task", type=str, default=None, help="Name of the task.")
parser.add_argument("--seed", type=int, default=None, help="Seed used for the environment")
parser.add_argument(
    "--max_iterations", type=int, default=None, help="RL Policy training iterations. Overrides config file if provided."
)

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
from datetime import datetime

from rsl_rl.runners import OnPolicyRunner

# Import extensions to set up environment tasks
import hyperspawn_dropbear.tasks  # noqa: F401
import hyperspawn_dropbear  # noqa: F401

from isaaclab.envs import ManagerBasedRLEnv, ManagerBasedRLEnvCfg
from isaaclab.envs.ui import RslRlVecEnvWrapper
from isaaclab.utils.dict import print_dict
from isaaclab.utils.io import dump_pickle, dump_yaml


def main():
    """Train with RSL-RL agent."""
    # parse configuration
    env_cfg: ManagerBasedRLEnvCfg = gym.make(args_cli.task, cfg=None).unwrapped.cfg
    agent_cfg = gym.make(args_cli.task, cfg=None).unwrapped.agent_cfg

    # override configurations with non-hydra CLI arguments
    if args_cli.num_envs is not None:
        env_cfg.scene.num_envs = args_cli.num_envs
    if args_cli.seed is not None:
        env_cfg.seed = args_cli.seed

    # specify directory for logging experiments
    log_root_path = os.path.join("logs", "rsl_rl", args_cli.task)
    log_root_path = os.path.abspath(log_root_path)
    print(f"[INFO] Logging experiment in directory: {log_root_path}")
    # specify directory for logging runs: {time-stamp}_{run_name}
    log_dir = agent_cfg["experiment"]["logging"]["log_dir"]
    if log_dir is None:
        log_dir = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_dir = os.path.join(log_root_path, log_dir)

    # max iterations for training
    if args_cli.max_iterations is not None:
        agent_cfg["experiment"]["max_epochs"] = args_cli.max_iterations

    # create isaac environment
    env = gym.make(args_cli.task, cfg=env_cfg, render_mode="rgb_array" if args_cli.video else None)
    # wrap around environment for rsl-rl
    env = RslRlVecEnvWrapper(env)

    # create runner from rsl-rl
    runner = OnPolicyRunner(env, agent_cfg, log_dir=log_dir, device=env.unwrapped.device)
    # write git state to logs
    runner.add_git_repo_to_log(__file__)
    # save resume path before creating a new log_dir
    if agent_cfg["experiment"].get("resume_path", None) is not None:
        # get the root directory
        resume_path = agent_cfg["experiment"]["resume_path"]
        if resume_path.startswith("./"):
            resume_path = os.path.abspath(resume_path)
        # load previously trained model
        runner.load(resume_path)

    # set seed of the env
    env.seed(env_cfg.seed)

    # dump the configuration into log-directory
    dump_yaml(os.path.join(log_dir, "params", "env.yaml"), env_cfg)
    dump_yaml(os.path.join(log_dir, "params", "agent.yaml"), agent_cfg)
    dump_pickle(os.path.join(log_dir, "params", "env.pkl"), env_cfg)
    dump_pickle(os.path.join(log_dir, "params", "agent.pkl"), agent_cfg)

    # run training
    runner.learn(num_learning_iterations=agent_cfg["experiment"]["max_epochs"], init_at_random_ep_len=True)


if __name__ == "__main__":
    # run the main function
    main()
    # close sim app
    simulation_app.close()
