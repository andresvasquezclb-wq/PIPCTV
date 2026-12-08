#!/bin/bash
# TV-CAL Noticias - lanzador macOS
set -e
cd "$(dirname "$0")"
echo "Iniciando TV-CAL Noticias..."
if ! command -v python3 >/dev/null 2>&1; then
  echo "No se encontró Python 3. Instala Python 3.11 o 3.12 desde python.org."
  read -r -p "Presiona Enter para cerrar..."
  exit 1
fi
if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
