# Glyphpop — Wayland glyph / emoji / kaomoji popup.
#   nix-shell --run "python -m glyphpop"

{ pkgs ? import <nixpkgs> { } }:

let
  pythonEnv = pkgs.python3.withPackages (ps: with ps; [
    pyside6
    pytest
    pytest-qt
  ]);
in
pkgs.mkShell {
  name = "glyphpop";

  packages = [
    pythonEnv
    pkgs.qt6.qtbase
    pkgs.qt6.qtwayland
    pkgs.libGL
    pkgs.wl-clipboard
    pkgs.wtype
  ];

  shellHook = ''
    export QT_PLUGIN_PATH="${pkgs.qt6.qtbase}/${pkgs.qt6.qtbase.qtPluginPrefix}:${pkgs.qt6.qtwayland}/${pkgs.qt6.qtbase.qtPluginPrefix}''${QT_PLUGIN_PATH:+:$QT_PLUGIN_PATH}"
    export PYTHONPATH="$PWD''${PYTHONPATH:+:$PYTHONPATH}"

    if [ -z "''${QT_QPA_PLATFORMTHEME-}" ]; then
      export QT_QPA_PLATFORMTHEME=kde
    fi

    echo "glyphpop nix-shell ready"
    echo "  python : $(python3 --version)"
    echo "  theme  : ''${QT_QPA_PLATFORMTHEME}"
    echo "  run    : python -m glyphpop"
    echo "  test   : QT_QPA_PLATFORM=offscreen pytest -q"
  '';
}
