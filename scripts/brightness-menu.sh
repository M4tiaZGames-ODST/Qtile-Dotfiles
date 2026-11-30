#!/usr/bin/env bash

set -euo pipefail

device="/sys/class/backlight/intel_backlight"
brightness_file="$device/brightness"
max_brightness_file="$device/max_brightness"
rofi_config="$HOME/.config/qtile/rofi/config.rasi"

if [[ ! -r "$brightness_file" || ! -r "$max_brightness_file" ]]; then
    rofi -config "$rofi_config" -e "No se pudo leer el brillo de la pantalla."
    exit 1
fi

current=$(<"$brightness_file")
maximum=$(<"$max_brightness_file")
percent=$((current * 100 / maximum))

if [[ ! -w "$brightness_file" ]]; then
    rofi -config "$rofi_config" \
        -e "Sin permiso para cambiar el brillo. Instala la regla udev de Qtile descrita en el README."
    exit 1
fi

choice=$(
    printf '%s\n' \
        '󰃠  Subir 5%' \
        '󰃠  Bajar 5%' \
        'Brillo 25%' \
        'Brillo 50%' \
        'Brillo 75%' \
        'Brillo 100%' \
        | rofi \
            -config "$rofi_config" \
            -dmenu \
            -i \
            -no-custom \
            -p "Brillo (${percent}%)" \
            -mesg "Usa la rueda sobre el indicador para ajustes rápidos."
)

case "$choice" in
    '󰃠  Subir 5%')
        percent=$((percent + 5))
        ;;
    '󰃠  Bajar 5%')
        percent=$((percent - 5))
        ;;
    'Brillo 25%')
        percent=25
        ;;
    'Brillo 50%')
        percent=50
        ;;
    'Brillo 75%')
        percent=75
        ;;
    'Brillo 100%')
        percent=100
        ;;
    *)
        exit 0
        ;;
esac

if ((percent < 1)); then
    percent=1
elif ((percent > 100)); then
    percent=100
fi

value=$((maximum * percent / 100))
printf '%s\n' "$value" > "$brightness_file"
