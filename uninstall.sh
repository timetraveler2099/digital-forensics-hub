#!/usr/bin/env bash
set -euo pipefail

APP_DIR="$HOME/.local/share/digital-forensics-hub"
MENU_ENTRY="$HOME/.local/share/applications/digital-forensics-hub.desktop"

echo "==> Uninstalling Digital Forensics Hub..."

rm -rf "$APP_DIR"
rm -f "$MENU_ENTRY"

if [[ -f "$HOME/Desktop/digital-forensics-hub.desktop" ]]; then
  rm -f "$HOME/Desktop/digital-forensics-hub.desktop"
fi

if command -v xdg-user-dir >/dev/null 2>&1; then
  XDG_DESKTOP="$(xdg-user-dir DESKTOP 2>/dev/null || true)"
  if [[ -n "$XDG_DESKTOP" && -f "$XDG_DESKTOP/digital-forensics-hub.desktop" ]]; then
    rm -f "$XDG_DESKTOP/digital-forensics-hub.desktop"
  fi
fi

echo "Uninstall complete. (Installed forensic packages were left untouched.)"
