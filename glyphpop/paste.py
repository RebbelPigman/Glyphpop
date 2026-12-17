"""Clipboard + Wayland paste helpers.

Copy always uses Qt's clipboard so the popup works offscreen in tests.
Live paste uses wl-copy then wtype Ctrl+V after the popup hides.
"""

from __future__ import annotations

import shutil
import subprocess

from PySide6.QtWidgets import QApplication


def copy_text(text: str) -> None:
    """Put *text* on the Qt clipboard (and selection where the platform allows)."""
    clip = QApplication.clipboard()
    clip.setText(text)


def paste_into_focus(text: str) -> str:
    """Copy *text*, then try to paste into the previously focused client.

    Returns a short status: ``clipboard``, ``pasted``, or ``clipboard-only``.
    """
    copy_text(text)

    wl_copy = shutil.which("wl-copy")
    wtype = shutil.which("wtype")
    if wl_copy:
        try:
            subprocess.run(
                [wl_copy, "--", text],
                check=False,
                timeout=2,
            )
        except (OSError, subprocess.TimeoutExpired):
            return "clipboard"

    if not wtype:
        return "clipboard-only"

    try:
        subprocess.run(
            [wtype, "-M", "ctrl", "v", "-m", "ctrl"],
            check=False,
            timeout=2,
        )
        return "pasted"
    except (OSError, subprocess.TimeoutExpired):
        return "clipboard-only"
