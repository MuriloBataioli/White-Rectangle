import flet as ft
from Interpreter.Layout import resolve_target, attach_widget
from White_Rectangle.Context import state


class _Frame:
    def __init__(self, name: str, locate: str | None = None, **kwargs):
        self.name = name
        self.locate = locate
        self.controles = []
        self.elements = {}
        self.containers = {}

        self._column = ft.Column(controls=self.controles)
        self.widget = ft.Container(content=self._column, **kwargs)

        dad = resolve_target(locate)
        attach_widget(dad, name, self.widget, frame_obj=self)

    def __enter__(self):
        state.pilha.append(self)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        state.pilha.pop()