# Qtile Dotfiles

Configuración personal para Qtile en Wayland o X11, teclado latam y atajos estilo Hyprland. GNOME e Hyprland no se modifican.

Archivo principal: `config.py`. Recarga en caliente con `Mod+Ctrl+r` (Mod = Super/Windows). Terminal: Ghostty.

## Requisitos
- Qtile + sesión Wayland (`qtile-wayland` en Fedora)
- Para la sesión X11 de Qtile: servidor Xorg (`xorg-x11-server-Xorg`) y backend X11 (`python3-xcffib`). Selecciona la sesión **Qtile** en Xorg desde el gestor de inicio de sesión.
- Funciones adicionales X11: `xinput`, `xset`, `xss-lock`, `i3lock-color` y `playerctl` para el touchpad, suspensión de pantalla y bloqueo.
- Fuente: JetBrainsMono Nerd Font
- Apps: Ghostty, firefox, google-chrome-stable, nautilus, Discord, Steam, nvim, code, Codium, gnome-calculator, gnome-control-center, gnome-system-monitor y pavucontrol

## Escritorio visual
- Dock fijo y compacto a la izquierda, configurado en `modules/dock.py`, con lanzadores Nerd Font, separadores, indicadores compactos y la ventana enfocada resaltada.
- Rofi está personalizado en `rofi/config.rasi` con la paleta morada, iconos, búsqueda difusa y resaltado de selección. `Mod+D` abre aplicaciones y `Mod+R` ejecuta comandos.
- El botón de energía de la barra abre `scripts/powermenu.sh` con opciones de bloquear, suspender, cerrar Qtile, apagar, reiniciar o cancelar.
- El bloqueo X11 usa `xss-lock` e `i3lock-color` con autenticación PAM, reloj y wallpaper. Si hay música reproduciéndose al bloquear, muestra controles y la pista actual; las teclas multimedia controlan la reproducción mientras está bloqueado. La pantalla se apaga tras 3 minutos. `Super+Shift+L` bloquea manualmente.
- En X11, el touchpad usa desplazamiento natural y toque para hacer clic. `Super+arrastrar` con botón izquierdo mueve ventanas; botón derecho o `Super+Shift+arrastrar` con izquierdo las redimensiona.
- La barra superior mide 36 px. La batería cambia de rojo (hasta 20%) a amarillo (hasta 50%) y verde; el volumen usa el orden inverso: verde (hasta 30%), amarillo (hasta 70%) y rojo.
- El botón «Menú» abre el lanzador de aplicaciones. La campana abre un centro de notificaciones con mensajes leídos y no leídos, contador, detalle, opción para marcar todo como leído y borrar el historial.
- Las teclas XF86 de brillo ajustan la pantalla en pasos del 5%. El indicador `󰃠` en la barra muestra el nivel, permite cambiarlo con la rueda y abre opciones al hacer clic. Para habilitar la escritura al dispositivo, instala la regla udev, agrega tu usuario al grupo `video`, recarga las reglas y cierra sesión para volver a entrar:
  `sudo install -Dm644 ~/.config/qtile/udev/90-qtile-backlight.rules /etc/udev/rules.d/90-qtile-backlight.rules`
  `sudo usermod -aG video "$USER"`
  `sudo udevadm control --reload-rules && sudo udevadm trigger --action=add --subsystem-match=backlight`
- La barra y el dock usan fondo opaco sin contorno; sus divisores decorativos se sustituyeron por espacio plano.
- Al pasar el cursor sobre un icono del dock aparece una etiqueta emergente con el nombre de la aplicación.
- Barra superior en `modules/screens.py`: layout y workspaces a la izquierda, lista de ventanas con iconos y foco al centro, y volumen PipeWire (`wpctl`), batería, bandeja StatusNotifier, reloj y salida a la derecha. Los indicadores usan píldoras de alto contraste adaptadas a la paleta morada y azul.
- `modules/animations.py` aplica un fade-in de unos 400 ms y un crossfade de unos 300 ms al cambiar foco o grupo mediante la opacidad de Qtile. En X11, Picom 13 usa `picom.conf` para redondear ventanas y barras, aplicar sombras, animar la apertura/cierre y deslizar ventanas al ocultarlas/restaurarlas. Los cambios de tamaño/posición usan el preset `geometry-change` experimental de Picom. `modules/session.py` solo inicia Picom dentro de Qtile X11; no cambia GNOME ni Hyprland.
- Para activar esquinas y efectos en X11, instala Picom con `sudo dnf install picom` y vuelve a iniciar la sesión Qtile. Sin Picom, Qtile seguirá funcionando, pero no habrá esquinas redondeadas ni fades del compositor.
- Qtile no ofrece transiciones nativas de deslizamiento entre workspaces, cierre de ventanas ni entrada/salida animada para barras. El cambio de grupo usa el crossfade de opacidad como alternativa.
- Qtile permite transparencia y márgenes en las barras, pero no ofrece esquinas redondeadas nativas para la ventana de una barra; el diseño usa separación y resaltados redondeados donde el widget sí lo admite.
- El wallpaper se carga desde `assets/wallpapers/hello-world-pixel-3840x2160-15168.png`. Los fondos quedan locales y se excluyen del repositorio; conserva tu archivo en esa ruta.

## Atajos
- `Mod+Return` / `Mod+T` — terminal (Ghostty)
- `Mod+F` — Firefox
- `Mod+E` — archivos (nautilus)
- `Mod+D` — lanzador de aplicaciones Rofi
- `Mod+R` — ejecutar comando con Rofi
- `Mod+W` — cambiar entre ventanas con Rofi
- `Mod+Q` — cerrar ventana
- `Mod+Alt+F` — fullscreen
- `Mod+Shift+F` — flotante
- `Mod+Tab` — siguiente layout
- `Mod+H/J/K/L` o flechas — mover foco
- `Mod+Shift+H/J/K/L` o flechas — mover ventana
- `Mod+Ctrl+H/J/K/L` o flechas — redimensionar
- `Mod+N` — normalizar tamaños
- `Mod+Shift+arrastrar` con botón izquierdo — redimensionar ventana
- `Mod+1..9` — ir a workspace
- `Mod+Shift+1..9` — mover ventana a workspace
- Media keys — volumen / play-pause / siguiente / anterior
- `Mod+Shift+L` — bloquear sesión
- `Mod+Shift+Q` — menú de energía
- `Mod+Ctrl+R` — recargar config
- `Mod+Ctrl+Q` — salir de Qtile

## Teclado
Layout `latam` configurado mediante `wl_input_rules` en Wayland y `setxkbmap` al iniciar Qtile en X11.

## Personalizar
- Layouts: lista `layouts`.
- Barra y dock: `modules/screens.py` y `modules/dock.py`.
- Efectos Wayland: `modules/animations.py`.
- Inicio específico de sesión X11: `modules/session.py`.
- Tema: colores hex en widgets/layouts.
- Teclas: lista `keys`.

Tras editar, valida con `qtile check -c ~/.config/qtile/config.py` y recarga con `Mod+Ctrl+r`.
