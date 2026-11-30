from libqtile import bar, widget
from libqtile.config import Screen
from libqtile.lazy import lazy
from .bar_menus import (
    open_battery_menu,
    open_brightness_menu,
    open_calendar_menu,
    open_cpu_menu,
    open_volume_menu,
)
from .dock import dock
from .notification_center import NotificationCenter, open_notification_center
from .powermenu import open_power_menu
from .status_widgets import ColorBattery, ColorVolume

from .settings import colors, font, font_size


# ==========================================
# Configuración general de widgets
# ==========================================

widget_defaults = {
    "font": font,
    "fontsize": font_size,
    "padding": 4,
    "foreground": colors["foreground"],
}

extension_defaults = widget_defaults.copy()


# ==========================================
# Pantalla principal
# ==========================================

screens = [
    Screen(
        top=bar.Bar(
            [
                widget.Spacer(length=6),

                widget.TextBox(
                    text="󰀻  Menú",
                    font=font,
                    fontsize=14,
                    foreground=colors["accent"],
                    background=colors["background_alt"],
                    padding=8,
                    mouse_callbacks={
                        "Button1": lazy.spawn(
                            "rofi -config ~/.config/qtile/rofi/config.rasi -show drun"
                        ),
                        "Button3": lazy.spawn(
                            "rofi -config ~/.config/qtile/rofi/config.rasi -show window"
                        ),
                    },
                ),

                NotificationCenter(
                    name="notifications",
                    width=bar.CALCULATED,
                    foreground=colors["accent_alt"],
                    background=colors["background_alt"],
                    padding=4,
                    update_interval=2,
                    mouse_callbacks={"Button1": open_notification_center},
                ),

                widget.Spacer(length=8),

                widget.CurrentLayout(
                    mode="text",
                    foreground=colors["accent"],
                    background=colors["background_alt"],
                    padding=6,
                ),

                widget.Spacer(length=6),

                widget.GroupBox(
                    font=font,
                    fontsize=font_size,
                    padding=4,
                    borderwidth=0,
                    active=colors["foreground"],
                    inactive=colors["foreground_alt"],
                    rounded=True,
                    highlight_method="block",
                    block_highlight_text_color=colors["background"],
                    this_current_screen_border=colors["accent"],
                    this_current_screen_background=colors["accent"],
                    this_screen_border=colors["accent_alt"],
                    this_screen_background=colors["surface"],
                    other_current_screen_border=colors["accent_alt"],
                    other_current_screen_background=colors["surface"],
                    other_screen_border=colors["surface"],
                    urgent_border=colors["red"],
                    urgent_text=colors["red"],
                    hide_unused=True,
                ),

                widget.Spacer(length=4),

                widget.Prompt(
                    foreground=colors["yellow"],
                    padding=4,
                ),

                widget.Spacer(),

                widget.WindowName(
                    font=font,
                    fontsize=font_size,
                    foreground=colors["foreground"],
                    background=colors["background_alt"],
                    empty_group_string=" Escritorio",
                    max_chars=56,
                    padding=6,
                ),

                widget.Spacer(),

                widget.Memory(
                    format="󰍛  {MemUsed:.1f}{mm}",
                    measure_mem="G",
                    foreground=colors["accent_alt"],
                    background=colors["background_alt"],
                    padding=6,
                    update_interval=5,
                ),

                widget.Spacer(length=8),

                widget.CPU(
                    format="  {load_percent}%",
                    update_interval=2,
                    foreground=colors["accent"],
                    background=colors["background_alt"],
                    padding=6,
                    mouse_callbacks={
                        "Button1": open_cpu_menu,
                    },
                ),

                widget.Spacer(length=8),

                ColorVolume(
                    foreground=colors["green"],
                    unmute_format="󰕾  {volume}%",
                    mute_format="󰝟  MUTE",
                    get_volume_command=(
                        "wpctl get-volume @DEFAULT_AUDIO_SINK@ "
                        "| awk '{printf \"%d%%\", $2 * 100}'"
                    ),
                    check_mute_command="wpctl get-volume @DEFAULT_AUDIO_SINK@",
                    check_mute_string="[MUTED]",
                    mute_command="wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle",
                    volume_up_command="wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%+",
                    volume_down_command="wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-",
                    update_interval=2,
                    padding=5,
                    background=colors["background_alt"],
                    mouse_callbacks={
                        "Button1": open_volume_menu,
                    },
                ),

                widget.Spacer(length=3),

                widget.Backlight(
                    name="backlight",
                    backlight_name="intel_backlight",
                    change_command=None,
                    format="󰃠  {percent:2.0%}",
                    step=5,
                    min_brightness=1,
                    update_interval=1,
                    foreground=colors["yellow"],
                    background=colors["background_alt"],
                    padding=5,
                    mouse_callbacks={"Button1": open_brightness_menu},
                ),

                widget.Spacer(length=3),

                ColorBattery(
                    format="{char}  {percent:2.0%}",
                    charge_char="󰂄",
                    discharge_char="",
                    full_char="",
                    empty_char="",
                    foreground=colors["green"],
                    low_foreground=colors["red"],
                    low_percentage=0.20,
                    show_short_text=False,
                    update_interval=30,
                    padding=5,
                    background=colors["background_alt"],
                    mouse_callbacks={
                        "Button1": open_battery_menu,
                    },
                ),

                widget.Spacer(length=8),

                widget.StatusNotifier(
                    padding=6,
                    background=colors["background_alt"],
                ),

                widget.Spacer(length=8),

                widget.Clock(
                    format="   %d %b        %H:%M:%S",
                    foreground=colors["accent_alt"],
                    padding=6,
                    background=colors["background_alt"],
                    mouse_callbacks={
                        "Button1": open_calendar_menu,
                    },
                ),

                widget.Spacer(length=4),

                widget.TextBox(
                    text="",
                    font=font,
                    fontsize=font_size + 1,
                    foreground=colors["red"],
                    padding=9,
                    background=colors["background_alt"],
                    mouse_callbacks={"Button1": open_power_menu},
                ),

                widget.Spacer(length=14),
            ],
            36,
            background=colors["background_alt"],
            opacity=1,
            margin=[6, 8, 0, 64],
            border_width=0,
        ),
        left=dock,
        background=colors["background"],
        wallpaper="~/.config/qtile/assets/wallpapers/hello-world-pixel-3840x2160-15168.png",
        wallpaper_mode="fill",
    ),
]

