from White_Rectangle.Context import state


def resolve_target(locate: str | None = None):
    if locate:
        parts = [p for p in locate.split("/") if p]
        window_name = parts[0]
        subpaths = parts[1:]

        window = next((w for w in state.windows if getattr(w, "name", None) == window_name), None)
        if not window:
            raise KeyError(f"Target '{locate}': window '{window_name}' not found.")

        current = window
        for container_name in subpaths:
            containers = getattr(current, "containers", {})
            current = containers.get(container_name)
            if not current:
                raise KeyError(f"Target '{locate}': container '{container_name}' not found.")

        return current

    if state.pilha:
        return state.pilha[-1]

    return next((w for w in state.windows if getattr(w, "_page", None) is not None), None)


def attach_widget(target, name: str | None, widget, frame_obj=None):
    if target is None:
        return

    if name:
        target.elements[name] = widget
        if frame_obj is not None and hasattr(target, "containers"):
            target.containers[name] = frame_obj

    if widget not in target.controles:
        target.controles.append(widget)

    if getattr(target, "_root_column", None) is not None:
        if widget not in target._root_column.controls:
            target._root_column.controls.append(widget)
        try:
            target._root_column.update()
        except RuntimeError:
            pass
        if getattr(target, "_page", None) is not None:
            target._page.update()
    elif getattr(target, "_column", None) is not None:
        if widget not in target._column.controls:
            target._column.controls.append(widget)

        active_window = next((w for w in state.windows if getattr(w, "_page", None) is not None), None)
        if active_window and active_window._page:
            try:
                target._column.update()
            except RuntimeError:
                pass
            active_window._page.update()