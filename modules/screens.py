from libqtile import bar, widget
from libqtile.config import Screen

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
                # Layout actual
                widget.CurrentLayout(
                    icon_size=16,
                    padding=6,
                    foreground=colors["accent"],
                ),

                # Workspaces
                widget.GroupBox(
                    font=font,
                    fontsize=font_size,
                    padding=5,
                    borderwidth=2,
                    active=colors["accent"],
                    inactive="#6c7086",
                    rounded=True,
                    highlight_method="block",
                    this_current_screen_border=colors["accent"],
                    this_screen_border="#585b70",
                    other_current_screen_border="#585b70",
                    other_screen_border=colors["border"],
                    urgent_border=colors["red"],
                ),

                # Lanzador de comandos
                widget.Prompt(
                    foreground=colors["yellow"],
                ),

                # Nombre de ventana
                widget.WindowName(
                    max_chars=50,
                    foreground=colors["foreground"],
                    empty_group_string="Desktop",
                ),

                # Volumen
                widget.Volume(
                    foreground=colors["green"],
                    padding=6,
                ),

                # Batería
                widget.Battery(
                    format=" {char} {percent:2.0%}",
                    foreground=colors["green"],
                    low_foreground=colors["red"],
                    padding=6,
                ),

                # Indicadores de aplicaciones
                widget.StatusNotifier(
                    padding=6,
                ),

                # Reloj
                widget.Clock(
                    format="%H:%M  %a %d %b",
                    foreground=colors["foreground"],
                ),

                # Salida de Qtile
                widget.QuickExit(
                    default_text="⏻",
                    countdown_start=3,
                    foreground=colors["red"],
                ),
            ],
            30,
            background=colors["background"],
            opacity=0.96,
            margin=[6, 6, 0, 6],
        ),
        background=colors["background"],
    ),
]

