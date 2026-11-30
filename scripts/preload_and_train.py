import sys, runpy
import hyperspawn_dropbear.registry  # just ensures gym.register() ran
# forward CLI to Isaac Lab's rl_games trainer
sys.argv = [sys.argv[0]] + sys.argv[1:]
runpy.run_path(r"P:\IsaacLab\IsaacLab\scripts\reinforcement_learning\rl_games\train.py", run_name="__main__")
