import flet as ft
from Interpreter.Layout import resolve_target, attach_widget


class _Button():

    def __init__(self, name: str, content: str, on_click=None, locate: str | None = None, **Kwargs):
        self.name = name
        self.locate = locate
        Kwargs.pop("locate", None)
        self.widget = ft.Button(content=content, on_click=on_click, **Kwargs)

        target = resolve_target(locate)
        attach_widget(target, self.name, self.widget)