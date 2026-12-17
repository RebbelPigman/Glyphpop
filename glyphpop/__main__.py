"""Entry point: python -m glyphpop"""

import sys

from .app import create_app
from .window import PopupWindow


def main() -> int:
    app = create_app()
    win = PopupWindow()
    win.show()
    win.raise_()
    win.activateWindow()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
