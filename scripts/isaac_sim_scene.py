from omni.isaac.kit import SimulationApp
app = SimulationApp({"headless": False})

from omni.isaac.core import World
from omni.isaac.core.articulations import Articulation

world = World(physics_dt=1/240)
world.scene.add_default_ground_plane()
robot = world.scene.add(Articulation(prim_path="/World/Dropbear",
                                     usd_path=r"H:\dropbear\hyperspawn_isaacstack\isaac_assets\dropbear.usd"))
world.reset()
while world.is_playing():
    world.step(render=True)
