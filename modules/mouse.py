from libqtile.config import Click, Drag
from libqtile.lazy import lazy

from .settings import mod


# ==========================================
# Mouse bindings
# ==========================================

mouse = [
    # Mover ventanas flotantes
    Drag(
        [mod],
        "Button1",
        lazy.window.set_position_floating(),
        start=lazy.window.get_position(),
    ),

    # Redimensionar ventanas flotantes
    Drag(
        [mod],
        "Button3",
        lazy.window.set_size_floating(),
        start=lazy.window.get_size(),
    ),

    # Llevar ventana al frente
    Click(
        [mod],
        "Button2",
        lazy.window.bring_to_front(),
    ),
]

