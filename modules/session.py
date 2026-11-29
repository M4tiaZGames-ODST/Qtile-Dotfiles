import os
import shlex
import shutil
import subprocess

from libqtile import hook, qtile
from libqtile.log_utils import logger


@hook.subscribe.startup
def set_x11_keyboard_layout():
    if qtile.core.name == "x11":
        qtile.spawn("setxkbmap -layout latam")


@hook.subscribe.startup
def configure_x11_touchpad():
    if qtile.core.name != "x11":
        return

    xinput = shutil.which("xinput")
    if xinput is None:
        logger.warning(
            "Touchpad settings were not applied: xinput is missing. "
            "Install it with: sudo dnf install xinput"
        )
        return

    device = "SynPS/2 Synaptics TouchPad"
    for property_name in (
        "libinput Natural Scrolling Enabled",
        "libinput Tapping Enabled",
    ):
        try:
            subprocess.run(
                [xinput, "set-prop", device, property_name, "1"],
                check=True,
                capture_output=True,
                text=True,
            )
        except subprocess.CalledProcessError as error:
            logger.warning(
                "Could not enable %s for %s: %s",
                property_name,
                device,
                error.stderr.strip(),
            )


@hook.subscribe.startup
def set_x11_screen_timeout():
    if qtile.core.name != "x11":
        return

    xset = shutil.which("xset")
    if xset is None:
        logger.warning(
            "The 3-minute display timeout is not enabled: xset is missing. "
            "Install it with: sudo dnf install xset"
        )
        return

    for args in (["s", "180", "180"], ["+dpms"], ["dpms", "0", "0", "180"]):
        try:
            subprocess.run(
                [xset, *args],
                check=True,
                capture_output=True,
                text=True,
            )
        except subprocess.CalledProcessError as error:
            logger.warning(
                "Could not set the Qtile X11 display timeout: %s",
                error.stderr.strip(),
            )
            return


@hook.subscribe.startup_once
def start_x11_locker():
    if qtile.core.name != "x11":
        return

    xss_lock = shutil.which("xss-lock")
    i3lock = shutil.which("i3lock-color") or shutil.which("i3lock")
    if xss_lock is None or i3lock is None:
        logger.warning(
            "Qtile screen locking is unavailable. Install it with: "
            "sudo dnf install xss-lock i3lock"
        )
        return

    lock_script = os.path.expanduser(
        "~/.config/qtile/scripts/lock-screen.sh"
    )
    command = [
        xss_lock,
        "--transfer-sleep-lock",
        "--",
        "bash",
        lock_script,
    ]
    qtile.spawn(" ".join(shlex.quote(part) for part in command))


@hook.subscribe.startup_once
def start_x11_compositor():
    if qtile.core.name != "x11":
        return

    picom = shutil.which("picom")
    if picom is None:
        logger.warning(
            "Picom is not installed; Qtile X11 rounded corners and compositor fades "
            "are unavailable. Install it with: sudo dnf install picom"
        )
        return

    config = os.path.expanduser("~/.config/qtile/picom.conf")
    qtile.spawn(f"{shlex.quote(picom)} --config {shlex.quote(config)}")
