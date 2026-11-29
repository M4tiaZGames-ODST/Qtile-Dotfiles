from asyncio import TimerHandle

from libqtile import hook, qtile


_ACTIVE_OPACITY = 1.0
_INACTIVE_OPACITY = 0.78
_OPENING_OPACITY = 0.08
_ANIMATION_INTERVAL = 0.025
_animations: dict[int, TimerHandle] = {}


def _animate_opacity(window, target, steps=12):
    window_id = window.wid
    if (
        qtile.core.name not in {"wayland", "x11"}
        or qtile.windows_map.get(window_id) is not window
    ):
        return

    previous_handle = _animations.pop(window_id, None)
    if previous_handle is not None:
        previous_handle.cancel()

    start = window.opacity
    if abs(start - target) < 0.01:
        window.set_opacity(target)
        return

    def animate_step(step):
        if qtile.windows_map.get(window_id) is not window:
            _animations.pop(window_id, None)
            return

        opacity = start + (target - start) * step / steps
        window.set_opacity(opacity)

        if step >= steps:
            _animations.pop(window_id, None)
            return

        _animations[window_id] = qtile.call_later(
            _ANIMATION_INTERVAL,
            animate_step,
            step + 1,
        )

    _animations[window_id] = qtile.call_later(
        _ANIMATION_INTERVAL,
        animate_step,
        1,
    )


@hook.subscribe.client_managed
def fade_in(window):
    if qtile.core.name not in {"wayland", "x11"}:
        return

    window.set_opacity(_OPENING_OPACITY)
    target = (
        _ACTIVE_OPACITY
        if window.group.current_window is window
        else _INACTIVE_OPACITY
    )
    _animate_opacity(window, target, steps=16)


def animate_focus(*args):
    if qtile.core.name not in {"wayland", "x11"}:
        return

    for screen in qtile.screens:
        group = screen.group
        focused_window = group.current_window
        for window in group.windows:
            target = (
                _ACTIVE_OPACITY
                if window is focused_window
                else _INACTIVE_OPACITY
            )
            _animate_opacity(window, target)


hook.subscribe.focus_change(animate_focus)
hook.subscribe.setgroup(animate_focus)


@hook.subscribe.client_killed
def cancel_fade(window):
    handle = _animations.pop(window.wid, None)
    if handle is not None:
        handle.cancel()
