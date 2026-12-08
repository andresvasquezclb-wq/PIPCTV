#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

if [ "$(uname -s)" != Linux ] || [ "$(uname -m)" != x86_64 ]; then
    echo "Este compilador requiere Linux x86_64." >&2
    exit 1
fi

if ! command -v dpkg-deb >/dev/null 2>&1; then
    echo "Falta dpkg-deb. Instala dpkg-dev o dpkg." >&2
    exit 1
fi

PYTHON="${PYTHON:-python3.12}"
if ! command -v "$PYTHON" >/dev/null 2>&1; then
    PYTHON="python3"
fi
if ! command -v "$PYTHON" >/dev/null 2>&1; then
    echo "No encontré Python 3.12. Instálalo y vuelve a ejecutar este archivo." >&2
    exit 1
fi

if ! "$PYTHON" -c 'import sys; sys.exit(0 if sys.version_info[:2] in {(3, 11), (3, 12)} else 1)'; then
    echo "Usa Python 3.11 o 3.12. Puedes elegirlo con: PYTHON=/ruta/a/python3.12 ./build_linux.sh" >&2
    exit 1
fi

VERSION="${PIPCTV_VERSION:-1.0.0}"
BUILD_VENV=".venv-build-linux"
"$PYTHON" -m venv --clear "$BUILD_VENV"
BUILD_PYTHON="$BUILD_VENV/bin/python"
"$BUILD_PYTHON" -m pip install --upgrade pip
"$BUILD_PYTHON" -m pip install -r requirements.txt

"$BUILD_PYTHON" -m PyInstaller --noconfirm --clean --windowed --onedir \
    --name PIPCTV \
    --add-data "web:web" \
    --add-data "assets:assets" \
    --add-data "config.json:." \
    main.py

STAMP="$(date +%Y%m%d%H%M%S)"
PKG_ROOT="build/linux-package-${VERSION}-${STAMP}"
mkdir -p "$PKG_ROOT/DEBIAN" "$PKG_ROOT/opt/pipctv" \
    "$PKG_ROOT/usr/share/applications" "$PKG_ROOT/usr/share/icons/hicolor/256x256/apps" \
    release
cp -a dist/PIPCTV/. "$PKG_ROOT/opt/pipctv/"
install -m 644 assets/PIPCTV_icon.png "$PKG_ROOT/usr/share/icons/hicolor/256x256/apps/pipctv.png"
install -m 644 packaging/linux/pipctv.desktop "$PKG_ROOT/usr/share/applications/pipctv.desktop"

cat > "$PKG_ROOT/DEBIAN/control" <<EOF
Package: pipctv
Version: ${VERSION}
Section: video
Priority: optional
Architecture: amd64
Maintainer: Comvasquez Ltda.
Depends: libglib2.0-0 | libglib2.0-0t64, libdbus-1-3, libegl1, libgl1, libxkbcommon0, libxkbcommon-x11-0, libxcb-cursor0, libxcb-icccm4, libxcb-image0, libxcb-keysyms1, libxcb-render-util0, libxcb-xkb1, libxcb-xinerama0
Description: Generador de gráficas informativas RSS para canales de televisión
 PIPCTV publica una gráfica transparente de noticias RSS para OBS.
EOF

dpkg-deb --build --root-owner-group "$PKG_ROOT" "release/PIPCTV-${VERSION}-Linux-x86_64.deb"
tar -C dist -czf "release/PIPCTV-${VERSION}-Linux-x86_64.tar.gz" PIPCTV
echo "Paquetes generados:"
echo "  release/PIPCTV-${VERSION}-Linux-x86_64.deb"
echo "  release/PIPCTV-${VERSION}-Linux-x86_64.tar.gz"
