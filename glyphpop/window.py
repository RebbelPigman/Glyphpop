"""Popup window — kind filter + search field + results list. Layouts only.

Keyboard focus never leaves the search field: Up/Down/PgUp/PgDn move the
selection, Tab / Shift+Tab cycle the kind filter, Enter pastes, Shift+Enter
copies, Escape closes. Double-click pastes. Losing focus closes the popup.
"""

from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, Qt, QTimer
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

from .catalog import KINDS, Entry, search
from .paste import copy_text, paste_into_focus

# Delay between hiding the popup and sending keys, so the compositor has
# returned keyboard focus to the previously focused client.
PASTE_DELAY_MS = 150

_NAV_KEYS = {
    Qt.Key.Key_Up,
    Qt.Key.Key_Down,
    Qt.Key.Key_PageUp,
    Qt.Key.Key_PageDown,
}


class PopupWindow(QWidget):
    """Frameless always-on-top picker."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Glyphpop")
        self.setWindowFlags(
            Qt.WindowType.Tool
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
        )
        self.last_status = ""
        self._busy = False  # a pick is in flight; ignore further input
        self._was_active = False
        self._build()
        self._refill()
        self._size_from_font()

    # --- construction -------------------------------------------------

    def _build(self) -> None:
        layout = QVBoxLayout(self)

        row = QHBoxLayout()
        self.kind = QComboBox()
        self.kind.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.kind.addItem("all", None)
        for k in KINDS:
            self.kind.addItem(k, k)
        self.kind.currentIndexChanged.connect(self._refill)
        row.addWidget(self.kind)

        self.search = QLineEdit()
        self.search.setPlaceholderText("search emoji, nerd, kaomoji…")
        self.search.setClearButtonEnabled(True)
        self.search.textChanged.connect(self._refill)
        self.search.installEventFilter(self)
        row.addWidget(self.search, 1)
        layout.addLayout(row)

        self.list = QListWidget()
        self.list.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.list.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.list.setUniformItemSizes(True)
        font = self.list.font()
        if font.pointSizeF() > 0:
            font.setPointSizeF(font.pointSizeF() * 1.25)
        self.list.setFont(font)
        self.list.itemDoubleClicked.connect(lambda _item: self.pick(paste=True))
        layout.addWidget(self.list, 1)

        self.hint = QLabel()
        self.hint.setWordWrap(True)
        self.hint.setEnabled(False)  # dimmed, follows theme palette
        layout.addWidget(self.hint)

        self.setFocusProxy(self.search)
        self.search.setFocus()

    def _size_from_font(self) -> None:
        """Initial size in text units; layouts still govern everything inside."""
        fm = self.fontMetrics()
        self.resize(fm.horizontalAdvance("M") * 42, fm.height() * 26)

    # --- filtering ----------------------------------------------------

    def _refill(self, *_args) -> None:
        self.list.clear()
        hits = search(self.search.text(), self.kind.currentData())
        for entry in hits:
            item = QListWidgetItem(f"{entry.glyph} {entry.name}")
            item.setToolTip(f"{entry.kind} · {entry.tags}")
            item.setData(Qt.ItemDataRole.UserRole, entry)
            self.list.addItem(item)
        if hits:
            self.list.setCurrentRow(0)
        count = f"{len(hits)} match" + ("" if len(hits) == 1 else "es")
        self.hint.setText(
            f"{count} · Enter paste · Shift+Enter copy · Tab kind · Esc close"
        )

    def current_entry(self) -> Entry | None:
        item = self.list.currentItem()
        if item is None:
            return None
        data = item.data(Qt.ItemDataRole.UserRole)
        return data if isinstance(data, Entry) else None

    def _cycle_kind(self, step: int) -> None:
        n = self.kind.count()
        self.kind.setCurrentIndex((self.kind.currentIndex() + step) % n)

    # --- picking ------------------------------------------------------

    def pick(self, paste: bool) -> None:
        if self._busy:
            return
        entry = self.current_entry()
        if entry is None:
            return
        self._busy = True
        if paste:
            # Hide first so the previous client regains focus for wtype.
            self.hide()
            QTimer.singleShot(PASTE_DELAY_MS, lambda: self._paste_and_close(entry))
        else:
            self.last_status = copy_text(entry.glyph)
            self.close()

    def _paste_and_close(self, entry: Entry) -> None:
        self.last_status = paste_into_focus(entry.glyph)
        self.close()

    # --- events -------------------------------------------------------

    def _handle_key(self, event) -> bool:
        """Shared key handling. True when consumed."""
        key = event.key()
        mods = event.modifiers()
        if key == Qt.Key.Key_Escape:
            self.close()
            return True
        if key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.pick(paste=not (mods & Qt.KeyboardModifier.ShiftModifier))
            return True
        if key == Qt.Key.Key_Tab:
            self._cycle_kind(1)
            return True
        if key == Qt.Key.Key_Backtab:
            self._cycle_kind(-1)
            return True
        if key in _NAV_KEYS:
            # Forward to the list without giving it focus.
            self.list.event(event)
            return True
        return False

    def eventFilter(self, obj: QObject, event: QEvent) -> bool:  # noqa: N802
        if obj is self.search and event.type() == QEvent.Type.KeyPress:
            if self._handle_key(event):
                return True
        return super().eventFilter(obj, event)

    def keyPressEvent(self, event) -> None:  # noqa: N802
        if not self._handle_key(event):
            super().keyPressEvent(event)

    def changeEvent(self, event) -> None:  # noqa: N802
        if event.type() == QEvent.Type.ActivationChange:
            if self.isActiveWindow():
                self._was_active = True
            elif self._was_active and not self._busy and self.isVisible():
                # Clicked elsewhere: behave like a popup and go away.
                self.close()
        super().changeEvent(event)
