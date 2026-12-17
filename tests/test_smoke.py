"""Offscreen smoke tests — popup must construct and navigate without a display server.

  QT_QPA_PLATFORM=offscreen pytest -q
"""

from PySide6.QtCore import Qt
from PySide6.QtTest import QTest

from glyphpop.catalog import ENTRIES
from glyphpop.window import PopupWindow


def test_window_constructs(app):
    win = PopupWindow()
    assert win.windowTitle() == "Glyphpop"
    assert win.list.count() == len(ENTRIES)  # empty query shows everything
    assert app.desktopFileName() == "glyphpop"
    win.close()


def test_arrow_keys_keep_focus_in_search(app):
    win = PopupWindow()
    win.show()
    win.activateWindow()
    win.search.setFocus()
    assert win.list.currentRow() == 0
    QTest.keyClick(win.search, Qt.Key.Key_Down)
    QTest.keyClick(win.search, Qt.Key.Key_Down)
    assert win.list.currentRow() == 2
    QTest.keyClick(win.search, Qt.Key.Key_Up)
    assert win.list.currentRow() == 1
    QTest.keyClicks(win.search, "fox")
    assert win.search.text() == "fox"
    assert win.current_entry().glyph == "🦊"
    win.close()


def test_tab_cycles_kind(app):
    win = PopupWindow()
    win.show()
    QTest.keyClick(win.search, Qt.Key.Key_Tab)
    assert win.kind.currentData() == "emoji"
    assert all(win.list.item(i).data(Qt.ItemDataRole.UserRole).kind == "emoji"
               for i in range(win.list.count()))
    QTest.keyClick(win.search, Qt.Key.Key_Backtab)
    QTest.keyClick(win.search, Qt.Key.Key_Backtab)
    assert win.kind.currentData() == "kaomoji"
    win.close()


def test_escape_closes(app):
    win = PopupWindow()
    win.show()
    QTest.keyClick(win.search, Qt.Key.Key_Escape)
    assert not win.isVisible()
