# Copyright (c) 2024, Dropbear Robotics. All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""RL Games configuration for Dropbear Stand task."""

dropbear_stand_rl_games_cfg = {
    "params": {
        "seed": 42,
        "algo": {
            "name": "a2c_continuous"
        },
        "model": {
            "name": "continuous_a2c_logstd"
        },
        "env": {
            "name": "dropbear_stand",
            "clip_observations": 5.0,
            "clip_actions": 1.0
        },
        "network": {
            "name": "actor_critic",
            "separate": False,
            "space": {
                "continuous": {
                    "mu_activation": "None",
                    "sigma_activation": "None",
                    "mu_init": {
                        "name": "default"
                    },
                    "sigma_init": {
                        "name": "const_initializer",
                        "val": 0.0
                    },
                    "fixed_sigma": True
                }
            },
            "mlp": {
                "units": [512, 256, 128],
                "activation": "elu",
                "d2rl": False,
                "initializer": {
                    "name": "default"
                },
                "regularizer": {
                    "name": "None"
                }
            }
        },
        "config": {
            "name": "dropbear_stand",
            "env_name": "rlgpu",
            "multi_gpu": False,
            "ppo": True,
            "mixed_precision": True,
            "normalize_input": True,
            "normalize_value": True,
            "value_bootstrap": True,
            "num_actors": 16,
            "reward_shaper": {
                "scale_value": 0.01
            },
            "normalize_advantage": True,
            "gamma": 0.99,
            "tau": 0.95,
            "learning_rate": 3e-4,
            "lr_schedule": "adaptive",
            "kl_threshold": 0.008,
            "score_to_win": 20000,
            "max_epochs": 2000,
            "save_best_after": 50,
            "save_frequency": 100,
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
            "device": "cuda:0"
        }
    }
}
