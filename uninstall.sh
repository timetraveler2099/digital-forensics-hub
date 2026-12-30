#!/usr/bin/env bash
set -euo pipefail

APP_DIR="$HOME/.local/share/adli-bilisim"
MENU_ENTRY="$HOME/.local/share/applications/adli-bilisim.desktop"

echo "==> Adli Bilişim Merkezi kaldırılıyor..."

rm -rf "$APP_DIR"
rm -f "$MENU_ENTRY"

for d in "$HOME/Desktop" "$HOME/Masaüstü"; do
  if [[ -f "$d/adli-bilisim.desktop" ]]; then
    rm -f "$d/adli-bilisim.desktop"
  fi
done

if command -v xdg-user-dir >/dev/null 2>&1; then
  XDG_DESKTOP="$(xdg-user-dir DESKTOP 2>/dev/null || true)"
  if [[ -n "$XDG_DESKTOP" && -f "$XDG_DESKTOP/adli-bilisim.desktop" ]]; then
    rm -f "$XDG_DESKTOP/adli-bilisim.desktop"
  fi
fi

echo "Kaldırma tamamlandı. (Kurulu adli bilişim paketlerine dokunulmadı.)"
