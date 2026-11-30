# Dropbear in Isaac Sim (USD Integration)

We are Hyperspawn Robotics. This repo brings the **Dropbear humanoid** into NVIDIA Isaac Sim using USD, with MJCF sources, validation scripts, and reference media.

---

## 📂 Repository Structure

```
hyperspawn_isaacstack/
├── isaac_assets/        # Final USDs, Isaac-ready
│   └── dropbear.usd
├── source_mjcf/         # Original MJCF and meshes
│   ├── dropbear_mjcf.xml
│   └── meshes/
├── scripts/             # Validation and sample scene
│   ├── isaac_sim_scene.py
│   └── validate_usd.py
├── omni_env/            # Optional Isaac Sim environment assets
├── docs/                # Setup guides
│   └── isaac_sim_setup.md
├── wip_gallery/         # Images and videos of progress
│   ├── images/
│   └── videos/
└── README_dropbear_isaac.md
```

---

## 🚀 Quickstart

1) Configure Isaac Sim and Python
- Follow `docs/isaac_sim_setup.md` to set up Isaac Sim and its Python environment.

2) Validate the USD
```bash
python scripts/validate_usd.py isaac_assets/dropbear.usd
```

3) Launch in Isaac Sim
- Option A: Open `isaac_assets/dropbear.usd` directly from the Isaac Sim UI.
- Option B: Run the sample scene loader:
```bash
python scripts/isaac_sim_scene.py
```

Note: The USD originates from `source_mjcf/dropbear_mjcf.xml`. If you need a fresh MJCF→USD import, use Isaac Sim’s MJCF importer. A scripted converter can be added later.

---

## 🧪 Research Applications

- **Reinforcement Learning (Isaac Lab)**: The articulated USD file is suitable for Isaac Lab training pipelines.
- **Control Policy Development**: Prototype torque/velocity/position control of various joints (arms, legs, head) in real-time PhysX.
- **Sim2Real Transfer**: Joint naming and limits are aligned for downstream ROS control stacks.
- **Visualization**: Use Isaac Composer or Isaac Sim for high-quality renderings and debugging.

---

## 🖼 Media

- Browse `wip_gallery/images/` & `wip_gallery/videos/` for work-in-progress screenshots and videos.

---

## ⚙️ Technical Notes

- **Units**: meters, kilograms, seconds
- **Joint Names**: consistent with downstream ROS controllers
- **Collision Meshes**: simplified for performance
- **Textures/Materials**: see `source_mjcf/textures/` (if present in your branch)

---

## 📖 Documentation

- `docs/isaac_sim_setup.md` — Isaac Sim configuration and extensions

---

Built with NVIDIA Isaac Sim + Omniverse by Hyperspawn Robotics R&D.