#!/usr/bin/env bash

set -euo pipefail

wallpaper="$HOME/.config/qtile/assets/wallpapers/hello-world-pixel-3840x2160-15168.png"
xlock=$(command -v xlock || true)
locker=$(command -v i3lock-color || command -v i3lock || true)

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

if [[ -z "$locker" ]]; then
    printf 'No compatible screen locker is installed.\n' >&2
    exit 1
fi

locker_package=$(rpm -qf --qf '%{NAME}' "$locker" 2>/dev/null || true)
if [[ "$locker_package" != "i3lock-color" ]]; then
    exec "$locker" -n -i "$wallpaper"
fi

exec "$locker" \
    --nofork \
    --image "$wallpaper" \
    --scale \
    --clock \
    --indicator \
    --radius 112 \
    --ring-width 8 \
    --inside-color=1e1e2eaa \
    --ring-color=b4befeaa \
    --keyhl-color=89b4faff \
    --bshl-color=f38ba8ff \
    --line-color=00000000 \
    --separator-color=00000000 \
    --verif-color=a6e3a1ff \
    --wrong-color=f38ba8ff \
    --time-color=cdd6f4ff \
    --date-color=b4befeff \
    --greeter-color=cdd6f4ff \
    --time-str=%H:%M:%S \
    --date-str="%A, %d %B" \
    --greeter-text="Desbloquea para continuar" \
    --time-font="JetBrainsMono Nerd Font" \
    --date-font="JetBrainsMono Nerd Font" \
    --greeter-font="JetBrainsMono Nerd Font" \
    --time-size=48 \
    --date-size=18 \
    --greeter-size=16
