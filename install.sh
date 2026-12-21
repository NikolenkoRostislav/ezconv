#!/usr/bin/env bash
set -e

APP_NAME="ezconv"
ENTRY="main.py"
VENV=".venv"

if [ "${1:-}" = "clean" ]; then
    echo "=== Cleaning build artifacts and virtual environment ==="
    rm -rf build dist "${APP_NAME}.spec" "$VENV"
    echo "Done!"
    exit 0
fi

echo "=== [Linux] Checking system dependencies ==="
if ! command -v python3 >/dev/null 2>&1; then
    echo "Installing python3..."
    sudo apt update && sudo apt install -y python3 python3-venv python3-pip
fi

if ! python3 -c "import tkinter" >/dev/null 2>&1; then
    echo "Installing python3-tk..."
    sudo apt update && sudo apt install -y python3-tk
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
    echo "Installing ffmpeg..."
    sudo apt update && sudo apt install -y ffmpeg
fi

if ! command -v soffice >/dev/null 2>&1 && ! command -v libreoffice >/dev/null 2>&1; then
    echo "Installing LibreOffice..."
    sudo apt update && sudo apt install -y libreoffice
fi

echo "=== [Linux] Setting up virtual environment & Python dependencies ==="
[ -d "$VENV" ] || python3 -m venv "$VENV"
"$VENV/bin/pip" install --upgrade pip
"$VENV/bin/pip" install -r requirements.txt pyinstaller

echo "=== [Linux] Building $APP_NAME ==="
"$VENV/bin/pyinstaller" --noconfirm --onefile --windowed --name "$APP_NAME" "$ENTRY"

echo "Done! Executable is at: dist/$APP_NAME"