# ==========================================
# Qtile - Main Configuration
# ==========================================

from libqtile import qtile

import modules.animations
import modules.session
from modules.keys import keys
from modules.groups import groups, group_keys
from modules.layouts import layouts
from modules.screens import screens
from modules.mouse import mouse
from modules.rules import (
    floating_layout,
    dgroups_key_binder,
    dgroups_app_rules,
    follow_mouse_focus,
    bring_front_click,
    floats_kept_above,
    cursor_warp,
    auto_fullscreen,
    focus_on_window_activation,
    focus_previous_on_window_remove,
    reconfigure_screens,
    auto_minimize,
    wmname,
)


# ==========================================
# Keyboard layout - Wayland
# ==========================================
from typing import Any

try:
    from libqtile.backend.wayland import InputConfig

    wl_input_rules: dict[str, Any] | None = {
        "type:keyboard": InputConfig(
            kb_layout="latam",
            kb_repeat_rate=35,
            kb_repeat_delay=300,
        ),
    }

except ImportError:
    wl_input_rules = None


# ==========================================
# Keybindings
# ==========================================

keys.extend(group_keys)


# ==========================================
# Configuration
# ==========================================

__all__ = [
    "keys",
    "groups",
    "layouts",
    "screens",
    "mouse",
    "floating_layout",
    "dgroups_key_binder",
    "dgroups_app_rules",
    "follow_mouse_focus",
    "bring_front_click",
    "floats_kept_above",
    "cursor_warp",
    "auto_fullscreen",
    "focus_on_window_activation",
    "focus_previous_on_window_remove",
    "reconfigure_screens",
    "auto_minimize",
    "wmname",
    "wl_input_rules",
]

