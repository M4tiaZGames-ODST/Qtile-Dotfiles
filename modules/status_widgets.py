from libqtile import widget
from libqtile.widget.battery import BatteryState, BatteryStatus

from .settings import colors


def _battery_color(percent: float) -> str:
    if percent <= 0.20:
        return colors["red"]
    if percent <= 0.50:
        return colors["yellow"]
    return colors["green"]


def _battery_icon(percent: float) -> str:
    if percent <= 0.20:
        return ""
    if percent <= 0.40:
        return ""
    if percent <= 0.60:
        return ""
    if percent <= 0.80:
        return ""
    return ""


def _volume_color(volume: int) -> str:
    if volume < 0:
        return colors["foreground_alt"]
    if volume <= 30:
        return colors["green"]
    if volume <= 70:
        return colors["yellow"]
    return colors["red"]


class ColorBattery(widget.Battery):
    def build_string(self, status: BatteryStatus) -> str:
        text = super().build_string(status)
        if status.state == BatteryState.DISCHARGING:
            text = text.replace(self.discharge_char, _battery_icon(status.percent), 1)
        return f"<span foreground='{_battery_color(status.percent)}'>{text}</span>"


class ColorVolume(widget.Volume):
    def _update_drawer(self) -> None:
        if self.volume is not None:
            color = _volume_color(self.volume)
            self.unmute_foreground = color
            self.mute_foreground = color
        super()._update_drawer()
