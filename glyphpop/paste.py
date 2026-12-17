"""Clipboard + Wayland paste helpers.

Copy: Qt clipboard always (works offscreen), plus ``wl-copy`` on a live
Wayland session. ``wl-copy`` forks and keeps serving the selection after
Glyphpop exits; the Qt clipboard alone dies with the process on Wayland.

Paste: after the popup hides and focus returns to the previous client,
``wtype`` either types the text directly (default, works in terminals too)
or sends Ctrl+V / Ctrl+Shift+V. Choose with ``GLYPHPOP_PASTE_MODE``.
"""

from __future__ import annotations

import os
import shutil
import subprocess

from PySide6.QtGui import QGuiApplication

PASTE_MODES = ("type", "ctrl-v", "ctrl-shift-v")
DEFAULT_PASTE_MODE = "type"


def run(cmd: list[str]) -> bool:
    """Run *cmd* detached from our stdio. True on exit code 0.

    Module-level so tests can monkeypatch it.
    """
    try:
        proc = subprocess.run(
            cmd,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
            timeout=3,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    return proc.returncode == 0


def live_wayland() -> bool:
    """True when external Wayland tools make sense (not offscreen tests)."""
    if not os.environ.get("WAYLAND_DISPLAY"):
        return False
    return QGuiApplication.platformName() not in ("offscreen", "minimal")


def paste_mode() -> str:
    mode = os.environ.get("GLYPHPOP_PASTE_MODE", DEFAULT_PASTE_MODE).strip().lower()
    return mode if mode in PASTE_MODES else DEFAULT_PASTE_MODE


def wtype_command(wtype: str, text: str, mode: str) -> list[str]:
    if mode == "ctrl-v":
        return [wtype, "-M", "ctrl", "v", "-m", "ctrl"]
    if mode == "ctrl-shift-v":
        return [wtype, "-M", "ctrl", "-M", "shift", "v", "-m", "shift", "-m", "ctrl"]
    return [wtype, "--", text]


def copy_text(text: str) -> str:
    """Put *text* on the clipboard.

    Returns ``wl-copy`` when the selection will outlive the process,
    else ``qt`` (lost on exit under Wayland).
    """
    QGuiApplication.clipboard().setText(text)
    if live_wayland():
        wl_copy = shutil.which("wl-copy")
        if wl_copy and run([wl_copy, "--", text]):
            return "wl-copy"
    return "qt"


def paste_into_focus(text: str) -> str:
    """Copy *text*, then try to paste into the focused client.

    Returns ``pasted`` or, if paste could not run, ``copied`` / ``qt``.
    """
    copied = copy_text(text)
    if not live_wayland():
        return copied
    wtype = shutil.which("wtype")
    if wtype and run(wtype_command(wtype, text, paste_mode())):
        return "pasted"
    return copied
