#!/usr/bin/env bash
set -euo pipefail

APP_DIR="$HOME/.local/share/adli-bilisim"
APPS_MENU_DIR="$HOME/.local/share/applications"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [[ "${EUID:-$(id -u)}" -eq 0 ]]; then
  echo "Hata: Bu kurulum betiğini root (sudo) ile değil, normal kullanıcınızla çalıştırın." >&2
  exit 1
fi

echo "==> Adli Bilişim Merkezi kuruluyor..."

if ! command -v python3 >/dev/null 2>&1; then
  echo "Hata: python3 bulunamadı. Önce Python 3 kurun." >&2
  exit 1
fi

if ! python3 -c "import PyQt6" >/dev/null 2>&1; then
  echo "Uyarı: PyQt6 kurulu değil."
  echo "Debian / Kali / Ubuntu için şu komutla kurabilirsiniz:"
  echo "  sudo apt-get update && sudo apt-get install -y python3-pyqt6"
  echo "Veya pip ile:"
  echo "  pip install -r requirements.txt"
  exit 1
fi

mkdir -p "$APP_DIR" "$APPS_MENU_DIR"
install -m 755 "$SCRIPT_DIR/app.py" "$APP_DIR/app.py"

DESKTOP_CONTENT="$(sed "s|__INSTALL_DIR__|$APP_DIR|g" "$SCRIPT_DIR/adli-bilisim.desktop.in")"

MENU_ENTRY="$APPS_MENU_DIR/adli-bilisim.desktop"
printf '%s\n' "$DESKTOP_CONTENT" > "$MENU_ENTRY"
chmod 755 "$MENU_ENTRY"
echo "  [+] Uygulama menüsü kısayolu oluşturuldu: $MENU_ENTRY"

DESKTOP_DIR=""
if command -v xdg-user-dir >/dev/null 2>&1; then
  DESKTOP_DIR="$(xdg-user-dir DESKTOP 2>/dev/null || true)"
fi
if [[ -z "$DESKTOP_DIR" || ! -d "$DESKTOP_DIR" ]]; then
  if [[ -d "$HOME/Desktop" ]]; then
    DESKTOP_DIR="$HOME/Desktop"
  elif [[ -d "$HOME/Masaüstü" ]]; then
    DESKTOP_DIR="$HOME/Masaüstü"
  fi
fi

if [[ -n "$DESKTOP_DIR" && -d "$DESKTOP_DIR" ]]; then
  DESKTOP_ENTRY="$DESKTOP_DIR/adli-bilisim.desktop"
  printf '%s\n' "$DESKTOP_CONTENT" > "$DESKTOP_ENTRY"
  chmod 700 "$DESKTOP_ENTRY"
  if command -v gio >/dev/null 2>&1; then
    gio set "$DESKTOP_ENTRY" metadata::trusted true 2>/dev/null || true
  fi
  echo "  [+] Masaüstü kısayolu oluşturuldu: $DESKTOP_ENTRY"
fi

echo ""
echo "Kurulum tamamlandı!"
echo "Başlatmak için masaüstü kısayoluna çift tıklayın veya terminalde çalıştırın:"
echo "  python3 \"$APP_DIR/app.py\""
