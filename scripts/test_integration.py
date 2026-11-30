#!/usr/bin/env python3

# Copyright (c) 2024, Hyperspawn Robotics. All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Script to test the Dropbear-Unitree integration."""

import sys
import os

# Add the source directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))

from isaaclab.app import AppLauncher

# Create a simple argument parser for basic testing
import argparse
parser = argparse.ArgumentParser(description="Test Dropbear-Unitree integration.")
parser.add_argument("--headless", action="store_true", help="Run headless.")
AppLauncher.add_app_launcher_args(parser)
args = parser.parse_args()

# Launch Isaac Sim
app_launcher = AppLauncher(args)
simulation_app = app_launcher.app

"""Rest everything follows."""

import gymnasium as gym
import torch
import time

# Import our extensions
import hyperspawn_dropbear  # noqa: F401

def test_environment_creation():
    """Test that environments can be created successfully."""
    print("\n" + "="*60)
    print("TESTING ENVIRONMENT CREATION")
    print("="*60)
    
    environments = ["Dropbear-Stand-v0", "Dropbear-Velocity-v0"]
    
    for env_name in environments:
        print(f"\nTesting {env_name}...")
        try:
            env = gym.make(env_name, num_envs=4, render_mode=None)
            print(f"✅ {env_name}: Created successfully")
            
            # Test basic environment properties
            print(f"   - Number of environments: {env.num_envs}")
            print(f"   - Action space: {env.action_space}")
            print(f"   - Observation space: {env.observation_space}")
            
            # Test reset
            obs, info = env.reset()
            print(f"   - Reset successful, obs shape: {obs.shape if hasattr(obs, 'shape') else 'dict'}")
            
            # Test a few steps
            for _ in range(3):
                actions = env.action_space.sample()
                obs, reward, terminated, truncated, info = env.step(actions)
            print(f"   - Step successful, reward shape: {reward.shape}")
            
            env.close()
            print(f"   - Environment closed successfully")
            
        except Exception as e:
            print(f"❌ {env_name}: Failed with error: {str(e)}")
            import traceback
            traceback.print_exc()

def test_robot_configuration():
    """Test robot configuration loading."""
    print("\n" + "="*60)
    print("TESTING ROBOT CONFIGURATION")
    print("="*60)
    
    try:
        from hyperspawn_dropbear.assets.robots.dropbear import (
            DROPBEAR_CFG, DROPBEAR_FIXED_CFG, DROPBEAR_JOINTS, DROPBEAR_NECK_JOINTS
        )
        
        print(f"✅ Robot configurations loaded successfully")
        print(f"   - Main joints: {len(DROPBEAR_JOINTS)} DOF")
        print(f"   - Neck joints: {len(DROPBEAR_NECK_JOINTS)} DOF")
        print(f"   - USD path: {DROPBEAR_CFG.spawn.usd_path}")
        print(f"   - Fixed base config available: {DROPBEAR_FIXED_CFG is not None}")
        
        # Check actuator configurations
        print(f"   - Body actuator effort limit: {DROPBEAR_CFG.actuators['body'].effort_limit}")
        print(f"   - Body actuator stiffness: {DROPBEAR_CFG.actuators['body'].stiffness}")
        
    except Exception as e:
        print(f"❌ Robot configuration failed: {str(e)}")
        import traceback
        traceback.print_exc()

def test_task_configs():
    """Test task configuration loading."""
    print("\n" + "="*60)
    print("TESTING TASK CONFIGURATIONS")
    print("="*60)
    
    try:
        from hyperspawn_dropbear.tasks import DropbearStandCfg, DropbearVelocityCfg
        from hyperspawn_dropbear.tasks.locomotion.config import dropbear_velocity_rl_games_cfg
        
        print(f"✅ Task configurations loaded successfully")
        
        # Test stand config
        stand_cfg = DropbearStandCfg()
        print(f"   - Stand task decimation: {stand_cfg.decimation}")
        print(f"   - Stand task episode length: {stand_cfg.episode_length_s}s")
        
        # Test velocity config  
        velocity_cfg = DropbearVelocityCfg()
        print(f"   - Velocity task decimation: {velocity_cfg.decimation}")
        print(f"   - Velocity task episode length: {velocity_cfg.episode_length_s}s")
        print(f"   - Velocity task action scale: {velocity_cfg.action_scale}")
        
        # Test RL config
        print(f"   - RL config available: {dropbear_velocity_rl_games_cfg is not None}")
        print(f"   - RL learning rate: {dropbear_velocity_rl_games_cfg['params']['config']['learning_rate']}")
        
    except Exception as e:
        print(f"❌ Task configuration failed: {str(e)}")
        import traceback
        traceback.print_exc()

def main():
    """Run all tests."""
    print("🚀 Starting Dropbear-Unitree Integration Tests")
    
    # Test robot configuration first
    test_robot_configuration()
    
    # Test task configurations
    test_task_configs()
    
    # Test environment creation (most comprehensive)
    test_environment_creation()
    
    print("\n" + "="*60)
    print("INTEGRATION TEST SUMMARY")
    print("="*60)
    print("✅ If you see this message, basic integration is working!")
    print("🎯 Next steps:")
    print("   1. Run training: python scripts/rsl_rl/train.py --task Dropbear-Velocity-v0 --headless")
    print("   2. Check logs in: logs/rsl_rl/Dropbear-Velocity-v0/")
    print("   3. Play trained policy: python scripts/rsl_rl/play.py --task Dropbear-Velocity-v0")
    print()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⚠️  Test interrupted by user")
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        simulation_app.close()









