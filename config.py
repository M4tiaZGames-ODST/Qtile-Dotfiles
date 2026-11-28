"""Qtile config — Wayland session, Hyprland-like keybindings, latam keyboard."""

from libqtile import bar, layout, qtile, widget
from libqtile.config import Click, Drag, Group, Key, Match, Screen
from libqtile.lazy import lazy

try:
    from libqtile.backend.wayland import InputConfig
except Exception:  # pragma: no cover
    InputConfig = None

mod = "mod4"
terminal = "ghostty"

# ---------- Keyboard (Wayland) ----------
wl_input_rules = None
if InputConfig is not None:
    wl_input_rules = {
        "type:keyboard": InputConfig(kb_layout="latam", kb_repeat_rate=35, kb_repeat_delay=300),
    }

# ---------- Keybindings ----------
keys = [
    # Terminal
    Key([mod], "Return", lazy.spawn(terminal), desc="Terminal"),
    Key([mod], "t", lazy.spawn(terminal), desc="Terminal"),
    # Apps
    Key([mod], "f", lazy.spawn("firefox"), desc="Firefox"),
    Key([mod], "e", lazy.spawn("nautilus"), desc="Files"),
    Key([mod], "d", lazy.spawncmd(), desc="Launcher"),
    Key([mod], "r", lazy.spawncmd(), desc="Run command"),
    # Window management
    Key([mod], "q", lazy.window.kill(), desc="Close window"),
    Key([mod, "mod1"], "f", lazy.window.toggle_fullscreen(), desc="Fullscreen"),
    Key([mod, "shift"], "f", lazy.window.toggle_floating(), desc="Floating"),
    Key([mod], "Tab", lazy.next_layout(), desc="Next layout"),
    # Focus (vim + arrows)
    Key([mod], "h", lazy.layout.left(), desc="Focus left"),
    Key([mod], "l", lazy.layout.right(), desc="Focus right"),
    Key([mod], "j", lazy.layout.down(), desc="Focus down"),
    Key([mod], "k", lazy.layout.up(), desc="Focus up"),
    Key([mod], "Left", lazy.layout.left(), desc="Focus left"),
    Key([mod], "Right", lazy.layout.right(), desc="Focus right"),
    Key([mod], "Down", lazy.layout.down(), desc="Focus down"),
    Key([mod], "Up", lazy.layout.up(), desc="Focus up"),
    # Move windows
    Key([mod, "shift"], "h", lazy.layout.shuffle_left(), desc="Move left"),
    Key([mod, "shift"], "l", lazy.layout.shuffle_right(), desc="Move right"),
    Key([mod, "shift"], "j", lazy.layout.shuffle_down(), desc="Move down"),
    Key([mod, "shift"], "k", lazy.layout.shuffle_up(), desc="Move up"),
    Key([mod, "shift"], "Left", lazy.layout.shuffle_left(), desc="Move left"),
    Key([mod, "shift"], "Right", lazy.layout.shuffle_right(), desc="Move right"),
    Key([mod, "shift"], "Down", lazy.layout.shuffle_down(), desc="Move down"),
    Key([mod, "shift"], "Up", lazy.layout.shuffle_up(), desc="Move up"),
    # Resize
    Key([mod, "control"], "h", lazy.layout.grow_left(), desc="Grow left"),
    Key([mod, "control"], "l", lazy.layout.grow_right(), desc="Grow right"),
    Key([mod, "control"], "j", lazy.layout.grow_down(), desc="Grow down"),
    Key([mod, "control"], "k", lazy.layout.grow_up(), desc="Grow up"),
    Key([mod, "control"], "Left", lazy.layout.grow_left(), desc="Grow left"),
    Key([mod, "control"], "Right", lazy.layout.grow_right(), desc="Grow right"),
    Key([mod, "control"], "Down", lazy.layout.grow_down(), desc="Grow down"),
    Key([mod, "control"], "Up", lazy.layout.grow_up(), desc="Grow up"),
    Key([mod], "n", lazy.layout.normalize(), desc="Normalize"),
    # Media keys
    Key([], "XF86AudioRaiseVolume", lazy.spawn("wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%+"), desc="Vol up"),
    Key([], "XF86AudioLowerVolume", lazy.spawn("wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-"), desc="Vol down"),
    Key([], "XF86AudioMute", lazy.spawn("wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle"), desc="Mute"),
    Key([], "XF86AudioPlay", lazy.spawn("playerctl play-pause"), desc="Play/pause"),
    Key([], "XF86AudioNext", lazy.spawn("playerctl next"), desc="Next"),
    Key([], "XF86AudioPrev", lazy.spawn("playerctl previous"), desc="Prev"),
    # Lock
    Key([mod], "l", lazy.spawn("loginctl lock-session"), desc="Lock"),
    # Qtile
    Key([mod, "control"], "r", lazy.reload_config(), desc="Reload config"),
    Key([mod, "control"], "q", lazy.shutdown(), desc="Quit Qtile"),
]

# Workspaces
groups = [Group(str(i)) for i in range(1, 10)]
for g in groups:
    keys.extend([
        Key([mod], g.name, lazy.group[g.name].toscreen(), desc=f"Go to {g.name}"),
        Key([mod, "shift"], g.name, lazy.window.togroup(g.name, switch_group=True),
            desc=f"Move to {g.name}"),
    ])

# VT switching (Wayland)
for vt in range(1, 8):
    keys.append(Key(
        ["control", "mod1"], f"f{vt}",
        lazy.core.change_vt(vt).when(func=lambda: qtile.core.name == "wayland"),
        desc=f"VT{vt}",
    ))

# ---------- Layouts ----------
layouts = [
    layout.Columns(border_focus="#89b4fa", border_normal="#313244", border_width=2, margin=6),
    layout.Max(),
    layout.MonadTall(border_focus="#89b4fa", border_normal="#313244", border_width=2, margin=6),
]

# ---------- Bar ----------
widget_defaults = dict(font="JetBrainsMono Nerd Font", fontsize=12, padding=4, foreground="#cdd6f4")
extension_defaults = widget_defaults.copy()

screens = [
    Screen(
        top=bar.Bar(
            [
                widget.CurrentLayout(icon_size=16, padding=6, foreground="#89b4fa"),
                widget.GroupBox(
                    font="JetBrainsMono Nerd Font",
                    fontsize=12,
                    padding=5,
                    borderwidth=2,
                    active="#89b4fa",
                    inactive="#6c7086",
                    rounded=True,
                    highlight_method="block",
                    this_current_screen_border="#89b4fa",
                    this_screen_border="#585b70",
                    other_current_screen_border="#585b70",
                    other_screen_border="#313244",
                    urgent_border="#f38ba8",
                ),
                widget.Prompt(foreground="#f9e2af"),
                widget.WindowName(max_chars=50, foreground="#cdd6f4", empty_group_string="Desktop"),
                widget.Volume(foreground="#a6e3a1", padding=6),
                widget.Battery(
                    format=" {char} {percent:2.0%}",
                    foreground="#a6e3a1",
                    low_foreground="#f38ba8",
                    padding=6,
                ),
                widget.StatusNotifier(padding=6),
                widget.Clock(format="%H:%M  %a %d %b", foreground="#cdd6f4"),
                widget.QuickExit(default_text="⏻", countdown_start=3, foreground="#f38ba8"),
            ],
            30,
            background="#1e1e2e",
            opacity=0.96,
            margin=[6, 6, 0, 6],
        ),
        background="#1e1e2e",
    ),
]

# ---------- Mouse ----------
mouse = [
    Drag([mod], "Button1", lazy.window.set_position_floating(), start=lazy.window.get_position()),
    Drag([mod], "Button3", lazy.window.set_size_floating(), start=lazy.window.get_size()),
    Click([mod], "Button2", lazy.window.bring_to_front()),
]

# ---------- Misc ----------
dgroups_key_binder = None
dgroups_app_rules = []
follow_mouse_focus = True
bring_front_click = False
floats_kept_above = True
cursor_warp = False
floating_layout = layout.Floating(
    float_rules=[
        *layout.Floating.default_float_rules,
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
auto_fullscreen = True
focus_on_window_activation = "smart"
focus_previous_on_window_remove = False
reconfigure_screens = True
auto_minimize = True
wmname = "LG3D"
