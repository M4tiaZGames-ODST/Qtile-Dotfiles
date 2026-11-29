#!/usr/bin/env bash

cpu_info=$(
    python3 - <<'PY'
import os
import time


def cpu_times():
    with open("/proc/stat", encoding="ascii") as stats:
        values = list(map(int, stats.readline().split()[1:]))
    idle = values[3] + values[4]
    return sum(values), idle


before_total, before_idle = cpu_times()
time.sleep(0.25)
after_total, after_idle = cpu_times()
total_delta = after_total - before_total
usage = 0 if total_delta == 0 else 100 * (
    1 - (after_idle - before_idle) / total_delta
)

frequency = "No disponible"
frequency_path = "/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq"
try:
    with open(frequency_path, encoding="ascii") as current_frequency:
        frequency = f"{int(current_frequency.read()) / 1000:.0f} MHz"
except (OSError, ValueError):
    pass

load_average = ", ".join(f"{value:.2f}" for value in os.getloadavg())
print(f"Uso actual: {usage:.1f}%")
print(f"Nucleos: {os.cpu_count() or 'No disponible'}")
print(f"Frecuencia actual: {frequency}")
print(f"Carga promedio (1/5/15 min): {load_average}")
PY
)

rofi \
    -config "$HOME/.config/qtile/rofi/config.rasi" \
    -theme-str 'window { width: 380px; } error-message textbox { horizontal-align: 0.5; }' \
    -e "$cpu_info"
