from libqtile import layout

# ==========================================
# Layouts
# ==========================================

layouts = [
    # Columnas dinámicas
    layout.Columns(
        border_focus="#89b4fa",
        border_normal="#313244",
        border_width=2,
        margin=6
    ),

    # Una ventana ocupa toda la pantalla
    layout.Max(margin=10),

    # Distribución principal y secundaria
    layout.MonadTall(
        border_focus="#89b4fa",
        border_normal="#313244",
        border_width=2,
        margin=6,
    ),
]
