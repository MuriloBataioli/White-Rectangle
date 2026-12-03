from Interpreter.Utility import _Window
from Interpreter.Display import _Text
from Interpreter.Buttons import _Button
from Interpreter.Frame import _Frame


class _Set():

    def window(self, name="White Rectangle", height=600, width=400):
        return _Window(name, height, width)

    def frame(self, name: str, locate: str | None = None, **kwargs):
        return _Frame(name, locate=locate, **kwargs)

    def label(self, name: str, content: str, size: int = 16, locate: str | None = None, **kwargs):
        return _Text(name, content, size=size, locate=locate, **kwargs)

    def button(self, name, content, on_click=None, locate: str | None = None, **kwargs):
        return _Button(name, content, on_click=on_click, locate=locate, **kwargs)



set = _Set()