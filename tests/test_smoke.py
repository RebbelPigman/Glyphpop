"""Offscreen smoke test — popup must construct without a display server.

  QT_QPA_PLATFORM=offscreen pytest -q
"""

from PySide6.QtWidgets import QApplication

from glyphpop.app import create_app
from glyphpop.window import PopupWindow


def test_window_constructs():
    app = QApplication.instance() or create_app([])
    win = PopupWindow()
    assert win.windowTitle() == "Glyphpop"
    assert win.list.count() > 0
    win.close()
    assert app is not None
