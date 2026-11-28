# Qtile config

Archivo principal: `config.py`. Recarga en caliente con `Mod+Ctrl+r` (Mod = Super/Windows).

## Atajos básicos
- `Mod+Return` terminal (ghostty)
- `Mod+b` firefox
- `Mod+r` lanzar comando
- `Mod+w` cerrar ventana
- `Mod+f` fullscreen, `Mod+t` flotante
- `Mod+Tab` cambiar layout
- `Mod+1..9` ir a workspace, `Mod+Shift+1..9` mover ventana
- `Mod+h/j/k/l` mover foco, `Mod+Shift+...` mover ventana, `Mod+Ctrl+...` redimensionar
- `Mod+Ctrl+q` salir de Qtile

## Personalizar
- Layouts: lista `layouts`.
- Barra/widgets: lista dentro de `Screen(top=bar.Bar([...]))`.
- Tema: colores hex en widgets/layouts.
- Teclas: lista `keys`.

Tras editar, recarga con `Mod+Ctrl+r`.
