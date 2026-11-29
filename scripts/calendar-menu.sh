#!/usr/bin/env bash

exec python3 - <<'PY'
import calendar
import subprocess
from datetime import date
from pathlib import Path

today = date.today()
month_offset = 0
month_names = (
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
)
weekdays = ("LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB", "DOM")
previous_month = "‹  MES ANTERIOR"
next_month = "MES SIGUIENTE  ›"
config = str(Path.home() / ".config/qtile/rofi/config.rasi")
theme = (
    "window { width: 360px; } "
    "mainbox { spacing: 8px; } "
    "inputbar { padding: 8px 10px; } "
    "entry { placeholder: \"Cambiar mes o seleccionar un día\"; } "
    "listview { lines: 9; spacing: 3px; } "
    "element { padding: 6px 8px; } "
    "element-text { horizontal-align: 0.5; }"
)

while True:
    month_index = today.year * 12 + today.month - 1 + month_offset
    year, month_index = divmod(month_index, 12)
    month = month_index + 1
    month_title = f"{month_names[month - 1].capitalize()} {year}"

    month_rows = calendar.Calendar(firstweekday=calendar.MONDAY).monthdayscalendar(
        year, month
    )
    month_rows.extend([[0] * 7 for _ in range(6 - len(month_rows))])
    rows = [previous_month, "  ".join(weekdays)]

    for week in month_rows:
        cells = []
        for column, day in enumerate(week):
            if not day:
                cells.append("    ")
                continue

            label = f"[{day:02d}]" if (
                year == today.year and month == today.month and day == today.day
            ) else f" {day:02d} "
            color = (
                "#b4befe"
                if year == today.year and month == today.month and day == today.day
                else "#a6adc8"
                if column >= 5
                else "#cdd6f4"
            )
            weight = " weight='bold'" if day == today.day and (
                year == today.year and month == today.month
            ) else ""
            cells.append(f"<span foreground='{color}'{weight}>{label}</span>")
        rows.append(" ".join(cells))

    rows.append(next_month)
    result = subprocess.run(
        [
            "rofi",
            "-config", config,
            "-dmenu",
            "-i",
            "-no-custom",
            "-markup-rows",
            "-p", month_title,
            "-theme-str", theme,
        ],
        input="\n".join(rows) + "\n",
        capture_output=True,
        text=True,
        check=False,
    )

    if result.returncode != 0:
        break

    selection = result.stdout.rstrip("\n")
    if selection == previous_month:
        month_offset -= 1
    elif selection == next_month:
        month_offset += 1
    else:
        break
PY
