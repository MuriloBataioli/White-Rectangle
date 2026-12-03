import flet as ft
from Interpreter.Layout import resolve_target, attach_widget


class _Text():

    def __init__(self, name: str, content: str, size: int = 16, locate: str | None = None, **Kwargs):
        self.name = name
        self.locate = locate
        Kwargs.pop("locate", None)
        self.widget = ft.Text(value=content, size=size, **Kwargs)

        target = resolve_target(locate)
        attach_widget(target, self.name, self.widget)