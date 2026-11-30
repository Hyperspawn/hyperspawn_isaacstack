# Copyright (c) 2024, Hyperspawn Robotics. All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Configuration for Dropbear velocity tracking task using RL-Games."""

from isaaclab.utils import configclass

##
# RL-Games configuration
##

@configclass
class DropbearVelocityRLGamesCfg:
    """Configuration for RL-Games training of Dropbear velocity task."""

    class Config:
        """RL-Games algorithm configuration."""
        
        seed = 42
        algo = {
            "name": "a2c_continuous"
        }
        
        model = {
            "name": "continuous_a2c_logstd"
        }
        
        network = {
            "name": "actor_critic",
            "separate": False,
            "space": {
                "continuous": {
                    "mu_activation": "None",
                    "sigma_activation": "None",
                    "mu_init": {"name": "default"},
                    "sigma_init": {"name": "const_initializer", "val": 0.0},
                    "fixed_sigma": True,
                }
            },
            "mlp": {
                "units": [512, 256, 128],
                "activation": "elu",
                "d2rl": False,
                "initializer": {"name": "default"},
                "regularizer": {"name": "None"},
            },
        }
        
        load_checkpoint = False
        load_path = ""
        
        env = {
            "name": "dropbear_velocity",
            "clip_observations": 5.0,
            "clip_actions": 1.0,
            "normalize_advantage": True,
            "gamma": 0.99,
            "tau": 0.95,
            "learning_rate": 3e-4,
            "score_to_win": 20000,
            "max_epochs": 5000,
            "save_best_after": 100,
            "save_frequency": 200,
            "print_stats": True,
        }
        
        train = {
            "ppo": True,
            "mixed_precision": True,
            "normalize_input": True,
            "normalize_value": True,
            "value_bootstrap": True,
            "reward_shaper": {"scale_value": 0.01},
            "normalize_advantage": True,
            "lr_schedule": "adaptive",
            "kl_threshold": 0.008,
            "grad_norm": 1.0,
            "entropy_coef": 0.0,
            "truncate_grads": True,
            "e_clip": 0.2,
            "horizon_length": 32,
            "minibatch_size": 32768,
            "mini_epochs": 8,
            "critic_coef": 4.0,
            "clip_value": True,
            "seq_len": 4,
            "bounds_loss_coef": 0.0001,
        }

# Export the configuration as a dictionary for compatibility
dropbear_velocity_rl_games_cfg = {
    "params": {
        "seed": 42,
        "algo": {"name": "a2c_continuous"},
        "model": {"name": "continuous_a2c_logstd"},
        "network": {
            "name": "actor_critic",
            "separate": False,
            "space": {
                "continuous": {
                    "mu_activation": "None",
                    "sigma_activation": "None",
                    "mu_init": {"name": "default"},
                    "sigma_init": {"name": "const_initializer", "val": 0.0},
                    "fixed_sigma": True,
                }
            },
            "mlp": {
                "units": [512, 256, 128],
                "activation": "elu",
                "d2rl": False,
                "initializer": {"name": "default"},
                "regularizer": {"name": "None"},
            },
        },
        "config": {
            "name": "dropbear_velocity",
            "env_name": "rlgpu",
            "multi_gpu": False,
            "ppo": True,
            "mixed_precision": True,
            "normalize_input": True,
            "normalize_value": True,
            "value_bootstrap": True,
            "num_actors": 4096,
            "reward_shaper": {"scale_value": 0.01},
            "normalize_advantage": True,
            "gamma": 0.99,
            "tau": 0.95,
            "learning_rate": 3e-4,
            "lr_schedule": "adaptive",
            "kl_threshold": 0.008,
            "score_to_win": 20000,
            "max_epochs": 5000,
            "save_best_after": 100,
            "save_frequency": 200,
            "grad_norm": 1.0,
            "entropy_coef": 0.0,
            "truncate_grads": True,
            "e_clip": 0.2,
            "horizon_length": 32,
            "minibatch_size": 32768,
            "mini_epochs": 8,
            "critic_coef": 4.0,
            "clip_value": True,
            "seq_len": 4,
            "bounds_loss_coef": 0.0001,
            "device": "cuda:0",
        },
    }
}









