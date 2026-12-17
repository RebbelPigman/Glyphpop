"""Shared fixtures. Run offscreen: QT_QPA_PLATFORM=offscreen pytest -q"""

import os

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication  # noqa: E402

from glyphpop import paste  # noqa: E402
from glyphpop.app import create_app  # noqa: E402


@pytest.fixture(scope="session")
def app():
    return QApplication.instance() or create_app([])


@pytest.fixture
def commands(monkeypatch):
    """Record external commands instead of running them (never touch the real clipboard)."""
    calls: list[list[str]] = []

    def fake_run(cmd):
        calls.append(list(cmd))
        return True

    monkeypatch.setattr(paste, "run", fake_run)
    return calls


@pytest.fixture
def live_wayland(monkeypatch, commands):
    """Pretend we are on a live Wayland session with wl-copy + wtype installed."""
    monkeypatch.setattr(paste, "live_wayland", lambda: True)
    monkeypatch.setattr(paste.shutil, "which", lambda name: f"/bin/{name}")
    monkeypatch.delenv("GLYPHPOP_PASTE_MODE", raising=False)
    return commands
