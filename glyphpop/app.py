"""QApplication bootstrap.

Honour the desktop Qt theme. Do not force a style.
"""

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication

APP_NAME = "Glyphpop"


def create_app(argv=None) -> QApplication:
    """Build the process-wide QApplication once."""
    if argv is None:
        argv = sys.argv

    QApplication.setDesktopSettingsAware(True)
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(argv)
    app.setApplicationName(APP_NAME)
    app.setOrganizationName("AgentGarden")
    # Wayland app_id, so compositor rules can float/centre the popup:
    #   sway: for_window [app_id="glyphpop"] floating enable
    #   niri: window-rule { match app-id="glyphpop"; open-floating true; }
    app.setDesktopFileName("glyphpop")
    app.setQuitOnLastWindowClosed(True)
    return app
