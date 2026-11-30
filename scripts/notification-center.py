#!/usr/bin/env python3

import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from modules.notification_history import (  # noqa: E402
    clear_history,
    get_history,
    mark_all_read,
    mark_read,
    unread_count,
)


ROFI_CONFIG = Path.home() / ".config/qtile/rofi/config.rasi"
MARK_ALL = "󰄬  Marcar todos como leídos"
CLEAR_HISTORY = "󰆴  Borrar historial"


def _time_label(value):
    try:
        return datetime.fromisoformat(value).astimezone().strftime("%H:%M")
    except (TypeError, ValueError):
        return "--:--"


def _preview(text, limit=88):
    text = " ".join(text.split())
    return text if len(text) <= limit else f"{text[: limit - 1]}…"


def _menu(items):
    rows = [MARK_ALL, CLEAR_HISTORY]
    for item in items:
        marker = "●" if not item.get("read", False) else "○"
        app = item.get("app", "Aplicación")
        summary = _preview(item.get("summary", "Sin título"))
        body = _preview(item.get("body", ""), 54)
        detail = f" — {body}" if body else ""
        rows.append(f"{marker}  {_time_label(item.get('received'))}  [{app}] {summary}{detail}")

    unread = unread_count()
    message = f"{unread} sin leer · {len(items)} mensajes guardados"
    if not items:
        message += " · No hay notificaciones"
    result = subprocess.run(
        [
            "rofi",
            "-config",
            str(ROFI_CONFIG),
            "-dmenu",
            "-i",
            "-no-custom",
            "-format",
            "i",
            "-p",
            f"Avisos ({unread})",
            "-mesg",
            message,
        ],
        input="\n".join(rows) + "\n",
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return None
    try:
        return int(result.stdout.strip())
    except ValueError:
        return None


def _show_detail(item):
    details = [
        f"Aplicación: {item.get('app', 'Aplicación')}",
        f"Recibido: {_time_label(item.get('received'))}",
        "",
        item.get("summary", "Sin título"),
    ]
    if item.get("body"):
        details.extend(["", item["body"]])
    subprocess.run(
        ["rofi", "-config", str(ROFI_CONFIG), "-e", "\n".join(details)],
        check=False,
    )


def _confirm_clear():
    result = subprocess.run(
        [
            "rofi",
            "-config",
            str(ROFI_CONFIG),
            "-dmenu",
            "-i",
            "-no-custom",
            "-p",
            "Borrar historial",
            "-mesg",
            "Esta acción no se puede deshacer.",
        ],
        input="Cancelar\nBorrar historial\n",
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode == 0 and result.stdout.strip() == "Borrar historial"


def main():
    while True:
        items = list(reversed(get_history()))
        selection = _menu(items)
        if selection is None:
            return
        if selection == 0:
            mark_all_read()
            continue
        if selection == 1:
            if _confirm_clear():
                clear_history()
            continue

        message_index = selection - 2
        if 0 <= message_index < len(items):
            item = items[message_index]
            mark_read(item["key"])
            _show_detail(item)


if __name__ == "__main__":
    main()
