# Glyphpop

Small Wayland popup to search **emoji**, **Nerd Font** glyphs, and **kaomoji**. Pick one to copy, then paste into the focused box.

## Requirements

- **Nix** with `nix-shell` (`shell.nix` in this folder).
- Wayland compositor (Sway, Niri, …). Qt follows the **system theme**.
- Bind a key in the compositor to run the popup (the app itself is the popup).

## Run

```bash
nix-shell --run "python -m glyphpop"
```

Enter copies and tries to paste (`wl-copy` + `wtype` Ctrl+V). Shift+Enter copies only. Escape closes.

## Test

```bash
nix-shell --run "QT_QPA_PLATFORM=offscreen pytest -q"
```

## Layout

```
shell.nix
README.md
CLAUDE.md          # points at Kappa's Garden CLAUDE.md
glyphpop/
  __init__.py
  __main__.py
  app.py
  window.py
  catalog.py
  paste.py
tests/
  test_smoke.py
  test_catalog.py
```

## Notes

- Workshop-app standard (Python + PySide6 + system theme).
- v1: in-process catalog, filter-as-you-type, clipboard + optional paste.
- Git/push goes through Eta unless Rebb says otherwise.
