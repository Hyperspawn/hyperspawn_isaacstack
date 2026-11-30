#!/usr/bin/env python3

# Copyright (c) 2024, Hyperspawn Robotics. All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Script to list all registered environments."""

import sys
import os

# Add the source directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))

import gymnasium as gym

# Import extensions to register environments
import hyperspawn_dropbear  # noqa: F401


def main():
    """List all registered environments."""
    print("\n" + "=" * 50)
    print("Available Dropbear Environments:")
    print("=" * 50)
    
    # Get all registered environments
    registry = gym.envs.registry
    
    # Filter for Dropbear environments
    dropbear_envs = [env_spec for env_id, env_spec in registry.items() if env_id.startswith("Dropbear")]
    
    if not dropbear_envs:
        print("No Dropbear environments found!")
        return
    
    for env_id, env_spec in sorted([(env_id, env_spec) for env_id, env_spec in registry.items() if env_id.startswith("Dropbear")]):
        print(f"  {env_id}")
        if hasattr(env_spec, 'kwargs') and env_spec.kwargs:
            cfg_entry_point = env_spec.kwargs.get('env_cfg_entry_point')
            if cfg_entry_point:
                print(f"    Config: {cfg_entry_point}")
    
    print("\n" + "=" * 50)
    print("Usage Examples:")
    print("=" * 50)
    print("Training:")
    for env_id, _ in sorted([(env_id, env_spec) for env_id, env_spec in registry.items() if env_id.startswith("Dropbear")]):
        print(f"  python scripts/rsl_rl/train.py --task {env_id}")
    
    print("\nInference:")
    for env_id, _ in sorted([(env_id, env_spec) for env_id, env_spec in registry.items() if env_id.startswith("Dropbear")]):
        print(f"  python scripts/rsl_rl/play.py --task {env_id}")
    print()


if __name__ == "__main__":
    main()
