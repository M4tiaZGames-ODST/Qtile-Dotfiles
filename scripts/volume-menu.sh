#!/usr/bin/env bash

choice=$(
    printf '%s\n' \
        'Subir volumen 5%' \
        'Bajar volumen 5%' \
        'Silenciar / activar sonido' \
        | rofi \
            -config "$HOME/.config/qtile/rofi/config.rasi" \
            -dmenu \
            -i \
            -no-custom \
            -p 'Sonido' \
            -mesg "$(wpctl get-volume @DEFAULT_AUDIO_SINK@)"
)

case "$choice" in
    'Subir volumen 5%')
        wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%+
        ;;
    'Bajar volumen 5%')
        wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-
        ;;
    'Silenciar / activar sonido')
        wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle
        ;;
esac
