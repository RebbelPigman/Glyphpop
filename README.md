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

Type to filter (every word must match; emoji also match their Unicode names).

| Key | Action |
| --- | --- |
| Enter / double-click | copy (`wl-copy`), hide, then paste into the previously focused window (`wtype`) |
| Shift+Enter | copy only |
| Up / Down / PgUp / PgDn | move selection (focus stays in the search box) |
| Tab / Shift+Tab | cycle kind: all → emoji → nerd → kaomoji |
| Escape, or click elsewhere | close |

Paste mode (`GLYPHPOP_PASTE_MODE`):

- `type` (default): `wtype -- <text>` types the glyph directly. Works in terminals too.
- `ctrl-v`: `wtype` sends Ctrl+V.
- `ctrl-shift-v`: `wtype` sends Ctrl+Shift+V (terminals).

The window's Wayland `app_id` is `glyphpop`. Float it in your compositor:

```
# sway
for_window [app_id="glyphpop"] floating enable, move position center
bindsym $mod+period exec cd ~/Dropbox/Projects/Glyphpop && nix-shell --run "python -m glyphpop"

# niri
window-rule { match app-id="glyphpop"; open-floating true; }
```

Nerd Font glyphs need a Nerd Font installed (Qt falls back to it through fontconfig).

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
  conftest.py      # app fixture; fakes wl-copy/wtype so tests never touch the real clipboard
  test_smoke.py
  test_catalog.py
  test_copy.py
```

## Notes

- Workshop-app standard (Python + PySide6 + system theme).
- v1: in-process catalog, filter-as-you-type, clipboard + optional paste.
- Git/push goes through Eta unless Rebb says otherwise.
