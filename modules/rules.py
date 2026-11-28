from libqtile import layout
from libqtile.config import Match

# ==========================================
# Floating window rules
# ==========================================

floating_layout = layout.Floating(
    float_rules=[
        *layout.Floating.default_float_rules,

        # Aplicaciones y diálogos especiales
        Match(wm_class="confirmreset"),
        Match(wm_class="makebranch"),
        Match(wm_class="maketag"),
        Match(wm_class="ssh-askpass"),

        Match(title="branchdialog"),
        Match(title="pinentry"),

        Match(wm_class="gnome-calculator"),
        Match(wm_class="pavucontrol"),
    ],
    border_focus="#89b4fa",
    border_normal="#313244",
    border_width=2,
)

# ==========================================
# General behavior
# ==========================================

dgroups_key_binder = None
dgroups_app_rules: list = []

follow_mouse_focus = True
bring_front_click = False
floats_kept_above = True
cursor_warp = False

auto_fullscreen = True
focus_on_window_activation = "smart"
focus_previous_on_window_remove = False

reconfigure_screens = True
auto_minimize = True

wmname = "LG3D"
