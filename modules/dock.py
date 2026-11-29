
from libqtile import bar, widget
from libqtile.lazy import lazy
from libqtile.popup import Popup

from .settings import browser, colors, file_manager, font, font_size, terminal


# ==========================================
# Dock vertical - Aplicaciones favoritas
# ==========================================


class Launcher(widget.TextBox):
    def __init__(self, icon, app_name, command, foreground):
        self.app_name = app_name
        self._tooltip = None
        super().__init__(
            text=icon,
            font=font,
            fontsize=20,
            foreground=foreground,
            align="center",
            padding=6,
            margin=1,
            rotate=False,
            mouse_callbacks={"Button1": lazy.spawn(command)},
        )

    def mouse_enter(self, x, y):
        width = min(max(len(self.app_name) * 8 + 24, 100), 220)
        height = 34

        if self._tooltip is None:
            self._tooltip = Popup(
                self.qtile,
                width=width,
                height=height,
                background=colors["surface"],
                foreground=colors["foreground"],
                border=colors["accent_alt"],
                border_width=1,
                font=font,
                fontsize=11,
                horizontal_padding=10,
                vertical_padding=7,
                wrap=False,
            )

        self._tooltip.x = self.bar.x + self.bar.width + 8
        self._tooltip.y = (
            self.bar.y + self.offsety + max((self.height - height) // 2, 0)
        )
        self._tooltip.width = width
        self._tooltip.layout.text = self.app_name
        self._tooltip.place()
        self._tooltip.clear()
        self._tooltip.draw_text()
        self._tooltip.draw()
        self._tooltip.unhide()

    def mouse_leave(self, x, y):
        if self._tooltip is not None:
            self._tooltip.hide()

    def finalize(self):
        if self._tooltip is not None:
            self._tooltip.kill()
            self._tooltip = None
        super().finalize()


def _launcher(icon, app_name, command, foreground):
    return Launcher(icon, app_name, command, foreground)


def _task_marker(_title):
    return "•"


dock_widgets = [
    widget.Spacer(),
    _launcher("", "Ghostty", terminal, colors["accent"]),
    _launcher("", "Firefox", browser, colors["red"]),
    _launcher("", "Google Chrome", "google-chrome-stable", colors["yellow"]),
    _launcher("", "Archivos", file_manager, colors["foreground"]),
    _launcher("󰅴", "Discord", "discord", colors["accent_alt"]),
    _launcher("", "Steam", "steam", colors["foreground_alt"]),
    widget.Sep(
        linewidth=1,
        size_percent=35,
        padding=6,
        foreground=colors["border"],
    ),
    _launcher("", "Neovim", f"{terminal} -- nvim", colors["accent_alt"]),
    _launcher("󰨞", "Visual Studio Code", "code", colors["accent"]),
    _launcher("", "VSCodium", "codium", colors["green"]),
    widget.Sep(
        linewidth=1,
        size_percent=35,
        padding=6,
        foreground=colors["border"],
    ),
    _launcher("󰃬", "Calculadora", "gnome-calculator", colors["yellow"]),
    _launcher("", "Configuración", "gnome-control-center", colors["foreground"]),
    _launcher("󰍛", "Monitor del sistema", "gnome-system-monitor", colors["green"]),
    _launcher("", "Control de sonido", "pavucontrol", colors["accent"]),
    widget.Sep(
        linewidth=1,
        size_percent=35,
        padding=6,
        foreground=colors["border"],
    ),
    widget.TaskList(
        parse_text=_task_marker,
        font=font,
        fontsize=font_size,
        foreground=colors["foreground_alt"],
        border=colors["accent_alt"],
        borderwidth=2,
        highlight_method="block",
        markup_normal=(
            f"<span foreground='{colors['foreground_alt']}'>{{}}</span>"
        ),
        markup_focused=(
            f"<span foreground='{colors['background']}' "
            "weight='bold'>{}</span>"
        ),
        icon_size=0,
        padding=3,
        margin=2,
        spacing=5,
        max_title_width=20,
        stretch=False,
        txt_minimized="",
        txt_maximized="",
        txt_floating="",
    ),
    widget.Spacer(),
]


dock = bar.Bar(
    dock_widgets,
    52,
    background=colors["background_alt"],
    opacity=0.98,
    border_color=colors["surface"],
    border_width=[1, 1, 1, 1],
    margin=[12, 0, 12, 10],
)
