"""Clipboard copy from the popup (offscreen)."""

from PySide6.QtWidgets import QApplication

from glyphpop.app import create_app
from glyphpop.paste import copy_text
from glyphpop.window import PopupWindow


def test_copy_text_sets_clipboard():
    app = QApplication.instance() or create_app([])
    copy_text("🦦")
    assert app.clipboard().text() == "🦦"


def test_shift_enter_copy_path():
    app = QApplication.instance() or create_app([])
    win = PopupWindow()
    win.search.setText("otter")
    win._pick(paste=False)
    assert app.clipboard().text() == "🦦"
    assert win._last_status == "clipboard"
