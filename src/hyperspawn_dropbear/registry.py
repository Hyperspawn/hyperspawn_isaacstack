import gymnasium as gym

# Register the original working task
gym.register(
    id="dropbear_stand",
    entry_point="isaaclab.envs:ManagerBasedRLEnv",  # placeholder
    kwargs={
        "env_cfg_entry_point": "hyperspawn_dropbear.tasks:DropbearStandCfg",
        "env_entry_point":     "hyperspawn_dropbear.tasks:DropbearStandEnv",
        "rl_games_cfg_entry_point": "hyperspawn_dropbear.tasks.cfg.dropbear_stand:dropbear_stand_rl_games_cfg",
    },
)

# Register Dropbear Stand task (Unitree style)
gym.register(
    id="Dropbear-Stand",
    entry_point="isaaclab.envs:ManagerBasedRLEnv",
    kwargs={
        "env_cfg_entry_point": "hyperspawn_dropbear.tasks:DropbearStandCfg",
        "rl_games_cfg_entry_point": "hyperspawn_dropbear.tasks.cfg.dropbear_stand:dropbear_stand_rl_games_cfg",
    },
)
