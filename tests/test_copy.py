"""Clipboard copy + paste command lines (offscreen; external tools faked)."""

from PySide6.QtCore import Qt
from PySide6.QtTest import QTest

from glyphpop.paste import copy_text, paste_into_focus
from glyphpop.window import PASTE_DELAY_MS, PopupWindow


def test_copy_text_sets_qt_clipboard_offscreen(app, commands):
    assert copy_text("🦦") == "qt"
    assert app.clipboard().text() == "🦦"
    assert commands == []  # offscreen: never shells out


def test_copy_uses_wl_copy_on_wayland(app, live_wayland):
    assert copy_text("¯\\_(ツ)_/¯") == "wl-copy"
    assert live_wayland == [["/bin/wl-copy", "--", "¯\\_(ツ)_/¯"]]


def test_paste_types_by_default(app, live_wayland):
    assert paste_into_focus("-_-") == "pasted"
    assert live_wayland[-1] == ["/bin/wtype", "--", "-_-"]


def test_paste_ctrl_v_mode(app, live_wayland, monkeypatch):
    monkeypatch.setenv("GLYPHPOP_PASTE_MODE", "ctrl-v")
    paste_into_focus("x")
    assert live_wayland[-1] == ["/bin/wtype", "-M", "ctrl", "v", "-m", "ctrl"]


def test_paste_ctrl_shift_v_mode(app, live_wayland, monkeypatch):
    monkeypatch.setenv("GLYPHPOP_PASTE_MODE", "ctrl-shift-v")
    paste_into_focus("x")
    assert live_wayland[-1][-4:] == ["-m", "shift", "-m", "ctrl"]


def test_shift_enter_copies_only(app, live_wayland):
    win = PopupWindow()
    win.show()
    win.search.setText("otter")
    QTest.keyClick(win.search, Qt.Key.Key_Return, Qt.KeyboardModifier.ShiftModifier)
    assert app.clipboard().text() == "🦦"
    assert win.last_status == "wl-copy"
    assert not any("wtype" in c[0] for c in live_wayland)
    assert not win.isVisible()


def test_enter_pastes_once(app, live_wayland):
    win = PopupWindow()
    win.show()
    win.search.setText("otter")
    QTest.keyClick(win.search, Qt.Key.Key_Return)
    QTest.keyClick(win.search, Qt.Key.Key_Return)  # second press ignored
    assert not win.isVisible()  # hidden before typing
    QTest.qWait(PASTE_DELAY_MS + 200)
    wtype_calls = [c for c in live_wayland if c[0].endswith("wtype")]
    assert wtype_calls == [["/bin/wtype", "--", "🦦"]]
    assert win.last_status == "pasted"
