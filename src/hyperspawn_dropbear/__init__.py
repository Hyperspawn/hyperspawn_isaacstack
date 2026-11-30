# Do NOT import assets/tasks here (they pull omni.* too early)
# Only run Gym registration (pure strings) so nothing heavy imports yet.
from . import registry  # noqa: F401
__all__ = []
