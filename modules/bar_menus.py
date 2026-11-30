import os
import shlex

from libqtile import qtile


def _run_menu(script):
    path = os.path.expanduser(f"~/.config/qtile/scripts/{script}")
    qtile.spawn(f"bash {shlex.quote(path)}")


def open_volume_menu():
    _run_menu("volume-menu.sh")


def open_calendar_menu():
    _run_menu("calendar-menu.sh")


def open_battery_menu():
    _run_menu("battery-menu.sh")


def open_cpu_menu():
    _run_menu("cpu-menu.sh")


def open_brightness_menu():
    _run_menu("brightness-menu.sh")
