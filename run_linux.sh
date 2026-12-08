#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

PYTHON="${PYTHON:-python3}"
if ! command -v "$PYTHON" >/dev/null 2>&1; then
    echo "No encontré Python 3.11 o 3.12. Instálalo y vuelve a ejecutar este archivo." >&2
    exit 1
fi

if [ ! -d .venv-linux ]; then
    if ! "$PYTHON" -m venv .venv-linux; then
        echo "No se pudo crear el entorno. Instala el paquete python3-venv." >&2
        exit 1
    fi
fi

source .venv-linux/bin/activate
python -m pip install -r requirements.txt
exec python main.py
