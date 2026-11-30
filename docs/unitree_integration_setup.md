# Dropbear Unitree-Style Isaac Lab Integration

This document describes how to set up and run the enhanced Dropbear Isaac Lab environment following the Unitree RL Lab structure and patterns.

## Overview

We have integrated the best practices from the [Unitree RL Lab](https://github.com/unitreerobotics/unitree_rl_lab) repository into our Dropbear humanoid robot setup. This provides:

- **Enhanced Robot Configuration**: More sophisticated robot definitions with proper actuator configurations
- **Advanced Task Environments**: Velocity tracking, locomotion tasks, and terrain adaptation
- **Better Training Scripts**: RSL-RL integration following Unitree patterns
- **Deployment Ready**: Structured approach for sim2real transfer

## Repository Structure

```
hyperspawn_isaacstack/
├── src/hyperspawn_dropbear/
│   ├── assets/
│   │   ├── dropbear_cfg.py           # Legacy configuration (kept for compatibility)
│   │   └── robots/
│   │       └── dropbear.py           # Enhanced robot configuration following Unitree pattern
│   ├── tasks/
│   │   ├── dropbear_stand_env.py     # Standing/balancing task
│   │   └── locomotion/
│   │       ├── dropbear_velocity_env.py    # Velocity tracking locomotion
│   │       └── config/
│   │           └── dropbear_velocity_config.py  # RL training configuration
│   └── registry.py                   # Environment registration
├── scripts/
│   ├── rsl_rl/
│   │   ├── train.py                  # Training script
│   │   └── play.py                   # Inference/play script
│   └── list_envs.py                  # List available environments
└── docs/
    └── unitree_integration_setup.md  # This file
```

## Available Environments

After the integration, you have access to these environments:

1. **Dropbear-Stand-v0**: Basic standing/balancing task (existing)
2. **Dropbear-Velocity-v0**: Advanced locomotion with velocity tracking (new)

## Installation and Setup

### Prerequisites

1. **Isaac Lab Installation**: Follow the [Isaac Lab installation guide](https://isaac-sim.github.io/IsaacLab/)
2. **Isaac Sim**: Version 4.0+ with PhysX enabled
3. **Python Environment**: Python 3.10+ with Isaac Lab dependencies

### Setup Steps

1. **Install the Enhanced Package**:
   ```bash
   cd hyperspawn_isaacstack
   pip install -e .
   ```

2. **Verify Installation**:
   ```bash
   python scripts/list_envs.py
   ```
   
   You should see:
   ```
   Available Dropbear Environments:
   ==================================================
     Dropbear-Stand-v0
       Config: hyperspawn_dropbear.tasks:DropbearStandCfg
     Dropbear-Velocity-v0
       Config: hyperspawn_dropbear.tasks.locomotion:DropbearVelocityCfg
   ```

3. **Test Basic Environment**:
   ```bash
   python scripts/rsl_rl/train.py --task Dropbear-Stand-v0 --headless --num_envs 64
   ```

## Usage Examples

### Training

**Basic Standing Task**:
```bash
python scripts/rsl_rl/train.py --task Dropbear-Stand-v0 --num_envs 256
```

**Advanced Velocity Tracking**:
```bash
python scripts/rsl_rl/train.py --task Dropbear-Velocity-v0 --num_envs 1024 --max_iterations 3000
```

**With Video Recording**:
```bash
python scripts/rsl_rl/train.py --task Dropbear-Velocity-v0 --video --video_interval 1000
```

### Inference/Play

**Play Trained Policy**:
```bash
python scripts/rsl_rl/play.py --task Dropbear-Velocity-v0 --use_last_checkpoint
```

**Specific Checkpoint**:
```bash
python scripts/rsl_rl/play.py --task Dropbear-Velocity-v0 --checkpoint_path logs/rsl_rl/Dropbear-Velocity-v0/2024-01-15_10-30-45/model_2000.pth
```

## Key Improvements

### 1. Enhanced Robot Configuration

The new robot configuration (`src/hyperspawn_dropbear/assets/robots/dropbear.py`) provides:

- **Proper Joint Definitions**: Clear separation of body joints vs neck joints
- **Realistic Actuator Parameters**: Effort limits, velocity limits, stiffness, damping
- **Multiple Configurations**: Free-floating for locomotion, fixed-base for standing
- **Better Initial States**: Realistic starting poses

### 2. Advanced Locomotion Environment

The velocity tracking environment includes:

- **Command Following**: Track linear and angular velocity commands
- **Terrain Adaptation**: Support for rough terrain training
- **Comprehensive Rewards**: Balance between tracking, efficiency, and stability
- **Safety Terminations**: Prevent unsafe states during training

### 3. Professional Training Pipeline

Following Unitree patterns:

- **RSL-RL Integration**: Industry-standard RL training framework
- **Proper Logging**: Structured experiment logging and checkpointing
- **Configuration Management**: Clean separation of environment and training configs
- **Video Recording**: Built-in support for training visualization

## Configuration Details

### Robot Joints (22 DOF)

```python
DROPBEAR_JOINTS = [
    # Left Arm (5 DOF)
    "LH_yaw", "LH_pitch", "LH_roll", "LH_elbow_joint", "LH_wrist_roll",
    # Right Arm (5 DOF)  
    "RH_yaw", "RH_pitch", "RH_roll", "RH_elbow_joint", "RH_wrist_roll",
    # Pelvic Girdle (4 DOF)
    "PG_left_leg_pitch", "PG_left_leg_roll", "PG_right_leg_pitch", "PG_right_leg_roll",
    # Left Leg (4 DOF)
    "LL_hip_joint", "LL_knee_actuator_joint", "LL_Revolute87", "LL_Revolute88",
    # Right Leg (4 DOF)
    "RL_hip_joint", "RL_knee_actuator_joint", "RL_Revolute87", "RL_Revolute88",
]
```

### Training Hyperparameters

The velocity task uses optimized hyperparameters:

- **Learning Rate**: 3e-4 with adaptive scheduling
- **Batch Size**: 32768 samples
- **Horizon Length**: 32 steps
- **Training Epochs**: 5000 (adjustable)
- **Environment Count**: 1024-4096 parallel environments

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure Isaac Lab is properly installed and activated
2. **USD Path Issues**: Check that `isaac_assets/dropbear.usd` exists and is accessible
3. **CUDA Memory**: Reduce `num_envs` if running out of GPU memory
4. **Training Instability**: Try reducing learning rate or action scale

### Performance Tips

1. **GPU Utilization**: Use 1024+ environments for maximum GPU efficiency
2. **Training Speed**: Use `--headless` flag for faster training
3. **Memory Usage**: Monitor GPU memory usage and adjust batch size accordingly

## Next Steps

1. **Sim2Real Deployment**: Implement deployment scripts similar to Unitree's approach
2. **Additional Tasks**: Add manipulation tasks, climbing, or navigation
3. **Custom Terrains**: Create specialized terrain configurations
4. **Policy Analysis**: Implement policy visualization and analysis tools

## References

- [Unitree RL Lab Repository](https://github.com/unitreerobotics/unitree_rl_lab)
- [Isaac Lab Documentation](https://isaac-sim.github.io/IsaacLab/)
- [RSL-RL Framework](https://github.com/leggedrobotics/rsl_rl)









