from pxr import Usd
USD = r"H:\dropbear\hyperspawn_isaacstack\isaac_assets\dropbear.usd"
NEEDED = set([  # paste ACTIVE_22 + neck
])
stage = Usd.Stage.Open(USD)
found = set(p.GetName() for p in stage.TraverseAll())
print("Missing:", sorted(NEEDED - found))
