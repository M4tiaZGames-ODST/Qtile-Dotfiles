# Qtile Dotfiles

Configuración personal para Qtile (backend Wayland), teclado latam, atajos estilo Hyprland.

Archivo principal: `config.py`. Recarga en caliente con `Mod+Ctrl+r` (Mod = Super/Windows).

## Requisitos
- Qtile + sesión Wayland (`qtile-wayland` en Fedora)
- Fuente: JetBrainsMono Nerd Font
- Apps: ghostty, firefox, nautilus

## Atajos
- `Mod+Return` / `Mod+T` — terminal (ghostty)
- `Mod+F` — Firefox
- `Mod+E` — archivos (nautilus)
- `Mod+D` / `Mod+R` — lanzar comando
- `Mod+Q` — cerrar ventana
- `Mod+Alt+F` — fullscreen
- `Mod+Shift+F` — flotante
- `Mod+Tab` — siguiente layout
- `Mod+H/J/K/L` o flechas — mover foco
- `Mod+Shift+H/J/K/L` o flechas — mover ventana
- `Mod+Ctrl+H/J/K/L` o flechas — redimensionar
- `Mod+N` — normalizar tamaños
- `Mod+1..9` — ir a workspace
- `Mod+Shift+1..9` — mover ventana a workspace
- Media keys — volumen / play-pause / siguiente / anterior
- `Mod+L` — bloquear sesión
- `Mod+Ctrl+R` — recargar config
- `Mod+Ctrl+Q` — salir de Qtile

## Teclado
Layout `latam` configurado en `wl_input_rules`.

## Personalizar
- Layouts: lista `layouts`.
- Barra/widgets: lista dentro de `Screen(top=bar.Bar([...]))`.
- Tema: colores hex en widgets/layouts.
- Teclas: lista `keys`.

Tras editar, recarga con `Mod+Ctrl+r`.
