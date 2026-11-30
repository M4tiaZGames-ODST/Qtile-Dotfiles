from libqtile.config import Key
from libqtile.lazy import lazy
from libqtile.widget.backlight import ChangeDirection

from .powermenu import open_power_menu
from .settings import mod, terminal, browser, file_manager


keys = [
    # =====================================
    # Aplicaciones
    # =====================================

    Key([mod], "Return", lazy.spawn(terminal), desc="Terminal"),
    Key([mod], "t", lazy.spawn(terminal), desc="Terminal"),

    Key([mod], "f", lazy.spawn(browser), desc="Browser"),
    Key([mod], "e", lazy.spawn(file_manager), desc="File Manager"),

    Key(
        [mod],
        "d",
        lazy.spawn("rofi -config ~/.config/qtile/rofi/config.rasi -show drun"),
        desc="Application launcher",
    ),
    Key(
        [mod],
        "r",
        lazy.spawn("rofi -config ~/.config/qtile/rofi/config.rasi -show run"),
        desc="Run command",
    ),
    Key(
        [mod],
        "w",
        lazy.spawn("rofi -config ~/.config/qtile/rofi/config.rasi -show window"),
        desc="Window switcher",
    ),
    Key(
        [mod, "shift"],
        "q",
        lazy.function(open_power_menu),
        desc="Open power menu",
    ),

    # =====================================
    # Gestión de ventanas
    # =====================================

    Key([mod], "q", lazy.window.kill(), desc="Close window"),

    Key([mod, "mod1"], "f", lazy.window.toggle_fullscreen(), desc="Toogle fullscreen"),
    Key([mod, "shift"], "f", lazy.window.toggle_floating(), desc="Toogle floating"),

    Key([mod], "Tab", lazy.next_layout(), desc="Next layout"),

    # =====================================
    # Navegación - Vim
    # =====================================

    Key([mod], "h", lazy.layout.left(), desc="Focus left"),
    Key([mod], "j", lazy.layout.down(), desc="Focus down"),
    Key([mod], "k", lazy.layout.up(), desc="Focus up"),
    Key([mod], "l", lazy.layout.right(), desc="Focus right"),

    # Navegación - Flechas
    Key([mod], "Left", lazy.layout.left(), desc="Focus left"),
    Key([mod], "Down", lazy.layout.down(), desc="Focus down"),
    Key([mod], "Up", lazy.layout.up(), desc="Focus up"),
    Key([mod], "Right", lazy.layout.right(), desc="Focus right"),

    # =====================================
    # Mover ventanas
    # =====================================

    Key([mod, "shift"], "h", lazy.layout.shuffle_left(), desc="Move left"),
    Key([mod, "shift"], "j", lazy.layout.shuffle_down(), desc="Move down"),
    Key([mod, "shift"], "k", lazy.layout.shuffle_up(), desc="Move up"),
    Key([mod, "shift"], "l", lazy.layout.shuffle_right(), desc="Move right"),

    Key([mod, "shift"], "Left", lazy.layout.shuffle_left(), desc="Move left"),
    Key([mod, "shift"], "Down", lazy.layout.shuffle_down(), desc="Move down"),
    Key([mod, "shift"], "Up", lazy.layout.shuffle_up(), desc="Move up"),
    Key([mod, "shift"], "Right", lazy.layout.shuffle_right(), desc="Move right"),

    # =====================================
    # Redimensionar ventanas
    # =====================================

    Key([mod, "control"], "h", lazy.layout.grow_left(), desc="Grow left"),
    Key([mod, "control"], "j", lazy.layout.grow_down(), desc="Grow down"),
    Key([mod, "control"], "k", lazy.layout.grow_up(), desc="Grow up"),
    Key([mod, "control"], "l", lazy.layout.grow_right(), desc="Grow right"),

    Key([mod, "control"], "Left", lazy.layout.grow_left(), desc="Grow left"),
    Key([mod, "control"], "Down", lazy.layout.grow_down(), desc="Grow down"),
    Key([mod, "control"], "Up", lazy.layout.grow_up(), desc="Grow up"),
    Key([mod, "control"], "Right", lazy.layout.grow_right(), desc="Grow right"),

    Key([mod], "n", lazy.layout.normalize(), desc="Normalize layout"),

    # =====================================
    # Multimedia
    # =====================================

    Key([], "XF86AudioRaiseVolume",
        lazy.spawn("wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%+"),
        desc="Volume up"),

    Key([], "XF86AudioLowerVolume",
        lazy.spawn("wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-"),
        desc="Volume down"),

    Key([], "XF86AudioMute",
        lazy.spawn("wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle"),
        desc="Mute"),

    Key([], "XF86AudioPlay",
        lazy.spawn("playerctl play-pause"),
        desc="Play/Pause"),

    Key([], "XF86AudioNext",
        lazy.spawn("playerctl next"),
        desc="Next track"),

    Key([], "XF86AudioPrev",
        lazy.spawn("playerctl previous"),
        desc="Previous track"),

    Key(
        [],
        "XF86MonBrightnessUp",
        lazy.widget["backlight"].change_backlight(ChangeDirection.UP, step=5),
        desc="Increase screen brightness",
    ),
    Key(
        [],
        "XF86MonBrightnessDown",
        lazy.widget["backlight"].change_backlight(ChangeDirection.DOWN, step=5),
        desc="Decrease screen brightness",
    ),

    # =====================================
    # Sistema
    # =====================================

    Key([mod, "shift"], "l",
        lazy.spawn("loginctl lock-session"),
        desc="Lock session"),

    # =====================================
    # Qtile
    # =====================================

    Key([mod, "control"], "r",
        lazy.reload_config(),
        desc="Reload configuration"),

    Key([mod, "control"], "q",
        lazy.shutdown(),
        desc="Quit Qtile"),
]
