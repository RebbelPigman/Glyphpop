"""Popup window — search field + results list. Layouts only."""

from __future__ import annotations

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QVBoxLayout,
    QWidget,
)

from .catalog import ENTRIES, KINDS, Entry, search
from .paste import copy_text, paste_into_focus


class PopupWindow(QWidget):
    """Frameless always-on-top picker. Escape closes."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Glyphpop")
        self.setWindowFlags(
            Qt.WindowType.Tool
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
        )
        self.setMinimumWidth(420)
        self._last_status = ""
        self._build()
        self._refill("")

    def _build(self) -> None:
        layout = QVBoxLayout(self)

        row = QHBoxLayout()
        self.kind = QComboBox()
        self.kind.addItem("all", None)
        for k in KINDS:
            self.kind.addItem(k, k)
        self.kind.currentIndexChanged.connect(self._on_filter)
        row.addWidget(self.kind)

        self.search = QLineEdit()
        self.search.setPlaceholderText("search emoji, nerd, kaomoji…")
        self.search.textChanged.connect(self._on_filter)
        row.addWidget(self.search, 1)
        layout.addLayout(row)

        self.list = QListWidget()
        self.list.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.list.itemActivated.connect(self._on_activate)
        layout.addWidget(self.list, 1)

        self.hint = QLabel("Enter paste · Shift+Enter copy · Esc close")
        self.hint.setWordWrap(True)
        layout.addWidget(self.hint)

        self.search.setFocus()

    def _kind_value(self) -> str | None:
        return self.kind.currentData()

    def _on_filter(self) -> None:
        self._refill(self.search.text())

    def _refill(self, query: str) -> None:
        self.list.clear()
        for entry in search(query, self._kind_value()):
            item = QListWidgetItem(f"{entry.glyph}   {entry.name}  · {entry.kind}")
            item.setData(Qt.ItemDataRole.UserRole, entry)
            self.list.addItem(item)
        if self.list.count():
            self.list.setCurrentRow(0)

    def _current_entry(self) -> Entry | None:
        item = self.list.currentItem()
        if item is None:
            return None
        data = item.data(Qt.ItemDataRole.UserRole)
        return data if isinstance(data, Entry) else None

    def _on_activate(self, _item: QListWidgetItem) -> None:
        self._pick(paste=True)

    def _pick(self, paste: bool) -> None:
        entry = self._current_entry()
        if entry is None:
            return
        if paste:
            # Hide first so the previous client is focused for wtype.
            self.hide()
            QTimer.singleShot(80, lambda e=entry: self._paste_and_quit(e))
        else:
            copy_text(entry.glyph)
            self._last_status = "clipboard"
            self.close()

    def _paste_and_quit(self, entry: Entry) -> None:
        self._last_status = paste_into_focus(entry.glyph)
        self.close()

    def keyPressEvent(self, event) -> None:  # noqa: N802
        key = event.key()
        mods = event.modifiers()
        if key == Qt.Key.Key_Escape:
            self.close()
            return
        if key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            paste = not (mods & Qt.KeyboardModifier.ShiftModifier)
            self._pick(paste=paste)
            return
        if key in (Qt.Key.Key_Down, Qt.Key.Key_Up) and not self.list.hasFocus():
            self.list.setFocus()
            self.list.keyPressEvent(event)
            return
        super().keyPressEvent(event)


# Catalog size is part of the public surface for tests.
CATALOG_SIZE = len(ENTRIES)
