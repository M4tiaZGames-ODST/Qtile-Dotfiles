import fcntl
import json
import os
import uuid
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path


HISTORY_PATH = Path.home() / ".cache/qtile/notifications.json"


@contextmanager
def _locked_history():
    HISTORY_PATH.parent.mkdir(parents=True, exist_ok=True)
    lock_path = HISTORY_PATH.with_suffix(".lock")
    lock_fd = os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o600)
    with os.fdopen(lock_fd, "r+") as lock_file:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        try:
            yield HISTORY_PATH
        finally:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)


def _read(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    if not isinstance(data, list) or not all(isinstance(item, dict) for item in data):
        raise ValueError(f"Invalid notification history in {path}")
    return data


def _write(path, items):
    temp_path = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    fd = os.open(temp_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as temp_file:
            json.dump(items, temp_file, ensure_ascii=False)
            temp_file.flush()
            os.fsync(temp_file.fileno())
        os.replace(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)


def get_history():
    with _locked_history() as path:
        return _read(path)


def unread_count():
    return sum(not item.get("read", False) for item in get_history())


def add_notification(notification):
    with _locked_history() as path:
        items = _read(path)
        replacement_id = getattr(notification, "replaces_id", 0)
        replaced = next(
            (
                item
                for item in reversed(items)
                if replacement_id and item.get("notification_id") == replacement_id
            ),
            None,
        )
        item = {
            "key": uuid.uuid4().hex,
            "notification_id": getattr(notification, "id", 0),
            "app": getattr(notification, "app_name", "") or "Aplicación",
            "summary": getattr(notification, "summary", "") or "Sin título",
            "body": getattr(notification, "body", "") or "",
            "urgency": getattr(
                getattr(notification, "hints", {}).get("urgency"), "value", 1
            ),
            "received": datetime.now().astimezone().isoformat(),
            "read": False,
        }
        if replaced:
            item["key"] = replaced["key"]
            items[items.index(replaced)] = item
        else:
            items.append(item)
        _write(path, items)


def mark_read(key):
    with _locked_history() as path:
        items = _read(path)
        for item in items:
            if item.get("key") == key:
                item["read"] = True
                _write(path, items)
                return


def mark_all_read():
    with _locked_history() as path:
        items = _read(path)
        for item in items:
            item["read"] = True
        _write(path, items)


def clear_history():
    with _locked_history() as path:
        _write(path, [])
