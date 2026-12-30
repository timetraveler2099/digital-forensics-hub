#!/usr/bin/env bash
set -euo pipefail

APP_DIR="$HOME/.local/share/digital-forensics-hub"
APPS_MENU_DIR="$HOME/.local/share/applications"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [[ "${EUID:-$(id -u)}" -eq 0 ]]; then
  echo "Error: Run this installer as your regular user, not with sudo/root." >&2
  exit 1
fi

echo "==> Installing Digital Forensics Hub..."

if ! command -v python3 >/dev/null 2>&1; then
  echo "Error: python3 was not found. Please install Python 3 first." >&2
  exit 1
fi

if ! python3 -c "import PyQt6" >/dev/null 2>&1; then
  echo "Warning: PyQt6 is not installed."
  echo "On Debian / Kali / Ubuntu, install it with:"
  echo "  sudo apt-get update && sudo apt-get install -y python3-pyqt6"
  echo "Or using pip:"
  echo "  pip install -r requirements.txt"
  exit 1
fi

mkdir -p "$APP_DIR" "$APPS_MENU_DIR"
install -m 755 "$SCRIPT_DIR/app.py" "$APP_DIR/app.py"

DESKTOP_CONTENT="$(sed "s|__INSTALL_DIR__|$APP_DIR|g" "$SCRIPT_DIR/digital-forensics-hub.desktop.in")"

MENU_ENTRY="$APPS_MENU_DIR/digital-forensics-hub.desktop"
printf '%s\n' "$DESKTOP_CONTENT" > "$MENU_ENTRY"
chmod 755 "$MENU_ENTRY"
echo "  [+] Created application menu entry: $MENU_ENTRY"

DESKTOP_DIR=""
if command -v xdg-user-dir >/dev/null 2>&1; then
  DESKTOP_DIR="$(xdg-user-dir DESKTOP 2>/dev/null || true)"
fi
if [[ -z "$DESKTOP_DIR" || ! -d "$DESKTOP_DIR" ]]; then
  if [[ -d "$HOME/Desktop" ]]; then
    DESKTOP_DIR="$HOME/Desktop"
  fi
fi

if [[ -n "$DESKTOP_DIR" && -d "$DESKTOP_DIR" ]]; then
  DESKTOP_ENTRY="$DESKTOP_DIR/digital-forensics-hub.desktop"
  printf '%s\n' "$DESKTOP_CONTENT" > "$DESKTOP_ENTRY"
  chmod 700 "$DESKTOP_ENTRY"
  if command -v gio >/dev/null 2>&1; then
    gio set "$DESKTOP_ENTRY" metadata::trusted true 2>/dev/null || true
  fi
  echo "  [+] Created desktop shortcut: $DESKTOP_ENTRY"
fi

echo ""
echo "Installation complete!"
echo "Double-click the desktop shortcut or launch from a terminal with:"
echo "  python3 \"$APP_DIR/app.py\""
