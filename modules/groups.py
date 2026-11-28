from libqtile.config import Group, Key
from libqtile.lazy import lazy

from .settings import mod

# ==========================================
# Workspaces
# ==========================================

groups = [Group(str(i)) for i in range(1, 10)]

# ==========================================
# Workspace keybindings
# ==========================================

group_keys = []

for group in groups:
    group_keys.extend([
        # Cambiar de Workspace
        Key(
            [mod],
            group.name,
            lazy.group[group.name].toscreen(),
            desc=f"Go to workspace {group.name}",
            ),

        # Mover ventana a otro workspace
        Key(
            [mod, "shift"],
            group.name,
            lazy.window.togroup(group.name, switch_group=True),
            desc=f"Move window to workspace {group.name}",
            ),
        ])
