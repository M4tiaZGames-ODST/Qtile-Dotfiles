#!/usr/bin/env bash

battery=$(upower -e | grep -m1 '/battery_')
if [[ -z "$battery" ]]; then
    rofi -config "$HOME/.config/qtile/rofi/config.rasi" \
        -theme-str 'window { width: 340px; } error-message textbox { horizontal-align: 0.5; }' \
        -e 'No se detecto una bateria.'
    exit 0
fi

battery_info=$(
    upower -i "$battery" | awk -F ': *' '
        /^[[:space:]]*state:/ { state = $2 }
        /^[[:space:]]*percentage:/ { percentage = $2 }
        /^[[:space:]]*time to empty:/ { remaining = $2 }
        /^[[:space:]]*time to full:/ { remaining = $2 }
        /^[[:space:]]*capacity:/ { health = $2 }
        END {
            printf "Bateria\nEstado: %s\nCarga: %s\n", state, percentage
            if (remaining != "") printf "Tiempo restante: %s\n", remaining
            if (health != "") printf "Salud estimada: %s\n", health
        }
    '
)

rofi \
    -config "$HOME/.config/qtile/rofi/config.rasi" \
    -theme-str 'window { width: 340px; } error-message textbox { horizontal-align: 0.5; }' \
    -e "$battery_info"
