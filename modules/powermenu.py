import os
import shlex

from libqtile import qtile


def open_power_menu():
    script = os.path.expanduser("~/.config/qtile/scripts/powermenu.sh")
    qtile.spawn(f"bash {shlex.quote(script)}")
