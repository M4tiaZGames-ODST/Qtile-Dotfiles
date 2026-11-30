import os
import shlex

from libqtile import qtile, widget
from libqtile.notify import notifier

from .notification_history import add_notification, unread_count


def open_notification_center():
    script = os.path.expanduser("~/.config/qtile/scripts/notification-center.py")
    qtile.spawn(f"python3 {shlex.quote(script)}")


class NotificationCenter(widget.GenPollText):
    def __init__(self, **config):
        super().__init__(func=self._label, **config)

    def _label(self):
        count = unread_count()
        return f"󰂚 {count}" if count else "󰂚"

    async def _config_async(self):
        if notifier is not None:
            await notifier.register(self._on_notification)

    def _on_notification(self, notification):
        self.qtile.call_soon_threadsafe(self._save_notification, notification)

    def _save_notification(self, notification):
        add_notification(notification)
        self.force_update()

    def finalize(self):
        if notifier is not None:
            notifier.unregister(self._on_notification)
        super().finalize()
