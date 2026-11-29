#!/usr/bin/env bash

choice=$(
    printf '%s\n' \
        '  Bloquear sesión' \
        '  Suspender' \
        '󰍃  Cerrar sesión de Qtile' \
        '  Apagar' \
        '  Reiniciar' \
        '󰜺  Cancelar' \
        | rofi \
            -config "$HOME/.config/qtile/rofi/config.rasi" \
            -dmenu \
            -i \
            -no-custom \
            -p 'Energía' \
            -mesg 'Selecciona una acción'
)

case "$choice" in
    '  Bloquear sesión')
        loginctl lock-session
        ;;
    '  Suspender')
        systemctl suspend
        ;;
    '󰍃  Cerrar sesión de Qtile')
        qtile cmd-obj -o cmd -f shutdown
        ;;
    '  Apagar')
        systemctl poweroff
        ;;
    '  Reiniciar')
        systemctl reboot
        ;;
esac
