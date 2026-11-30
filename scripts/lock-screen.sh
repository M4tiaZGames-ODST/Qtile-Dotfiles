#!/usr/bin/env bash

set -euo pipefail

wallpaper="$HOME/.config/qtile/assets/wallpapers/hello-world-pixel-3840x2160-15168.png"
i3lock=$(command -v i3lock-color || command -v i3lock || true)
xlock=$(command -v xlock || true)

if [[ -n "$i3lock" ]]; then
    locker_package=$(rpm -qf --qf '%{NAME}' "$i3lock" 2>/dev/null || true)

    if [[ "$locker_package" == "i3lock-color" ]]; then
        greeter_text="FEDORA LINUX 45  ·  QTILE"
        media_args=()

        if command -v playerctl >/dev/null 2>&1 \
            && [[ "$(playerctl status 2>/dev/null || true)" == "Playing" ]]; then
            track=$(playerctl metadata --format '{{ artist }} — {{ title }}' 2>/dev/null || true)
            track=${track//$'\n'/ }
            track=${track//$'\r'/ }
            track=${track:0:72}
            [[ -n "$track" ]] || track="Reproduciendo audio"

            greeter_text=$'       /       \n'"$track"$'\nUsa las teclas multimedia para controlar'
            media_args=(
                --custom-key-commands
                "--cmd-media-play=playerctl play-pause"
                "--cmd-media-pause=playerctl pause"
                "--cmd-media-stop=playerctl stop"
                "--cmd-media-next=playerctl next"
                "--cmd-media-prev=playerctl previous"
            )
        fi

        exec "$i3lock" \
            --nofork \
            --image "$wallpaper" \
            --scale \
            --clock \
            --indicator \
            --radius 104 \
            --ring-width 7 \
            --inside-color=181825dd \
            --ring-color=b4befed9 \
            --keyhl-color=89b4faff \
            --bshl-color=f38ba8ff \
            --line-color=00000000 \
            --separator-color=00000000 \
            --verif-color=a6e3a1ff \
            --wrong-color=f38ba8ff \
            --time-color=cdd6f4ff \
            --date-color=b4befeff \
            --greeter-color=cdd6f4ff \
            --time-str=%H:%M \
            --date-str="%A, %d %B" \
            --time-pos="x:h*0.22" \
            --date-pos="x:h*0.29" \
            --ind-pos="x:h*0.53" \
            --greeter-pos="x:h*0.80" \
            --greeter-text="$greeter_text" \
            --time-font="JetBrainsMono Nerd Font" \
            --date-font="JetBrainsMono Nerd Font" \
            --greeter-font="JetBrainsMono Nerd Font" \
            --time-size=54 \
            --date-size=18 \
            --greeter-size=16 \
            "${media_args[@]}"
    fi

    exec "$i3lock" -n -i "$wallpaper"
fi

if [[ -n "$xlock" ]]; then
    exec "$xlock" \
        -mode galaxy \
        -count 4 \
        -delay 35000 \
        -ncolors 48 \
        -saturation 0.55 \
        -background "#111827" \
        -foreground "#51a2da" \
        -font "-misc-liberation mono-bold-r-normal--32-231-100-100-m-0-iso10646-1" \
        -planfont "-misc-liberation mono-medium-r-normal--18-130-100-100-m-0-iso10646-1" \
        -icongeometry 224x224 \
        -erasemode spiral \
        -erasedelay 12000 \
        -erasetime 1 \
        -username "FEDORA 45  |  QTILE" \
        -password "CLAVE DE ACCESO" \
        -info "FEDORA LINUX 45  |  QTILE  |  ESCRIBE TU CLAVE PARA CONTINUAR" \
        -validate "VERIFICANDO..." \
        -invalid "CLAVE INCORRECTA  |  INTENTA DE NUEVO" \
        -timeelapsed \
        -showdate
fi

printf 'No compatible screen locker is installed.\n' >&2
exit 1
