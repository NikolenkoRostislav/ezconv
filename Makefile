APP_NAME := UniversalConverter
ENTRY := main.py
VENV := .venv

.PHONY: help linux windows clean

help:
	@echo "Usage:"
	@echo "  make linux    - Check/install deps (apt + pip) and build Linux binary"
	@echo "  make windows  - Check/install deps (winget + pip) and build Windows .exe"
	@echo "  make clean    - Remove build artifacts and virtual environment"


linux:
	@echo "=== [Linux] Checking system dependencies ==="
	@command -v python3 >/dev/null 2>&1 || (echo "Installing python3..." && sudo apt update && sudo apt install -y python3 python3-venv python3-pip)
	@python3 -c "import tkinter" >/dev/null 2>&1 || (echo "Installing python3-tk..." && sudo apt update && sudo apt install -y python3-tk)
	@command -v ffmpeg >/dev/null 2>&1 || (echo "Installing ffmpeg..." && sudo apt update && sudo apt install -y ffmpeg)
	@echo "=== [Linux] Setting up virtual environment & Python dependencies ==="
	@test -d $(VENV) || python3 -m venv $(VENV)
	@$(VENV)/bin/pip install --upgrade pip
	@$(VENV)/bin/pip install -r requirements.txt pyinstaller
	@echo "=== [Linux] Building $(APP_NAME) ==="
	@$(VENV)/bin/pyinstaller --noconfirm --onefile --windowed --name "$(APP_NAME)" $(ENTRY)
	@echo "Done! Executable is at: dist/$(APP_NAME)"


windows:
	@echo === [Windows] Checking system dependencies ===
	@where python >nul 2>nul || (echo Installing Python via winget... && winget install --id Python.Python.3.12 -e --source winget)
	@where ffmpeg >nul 2>nul || (echo Installing FFmpeg via winget... && winget install --id Gyan.FFmpeg -e --source winget)
	@echo === [Windows] Setting up virtual environment and Python dependencies ===
	@if not exist "$(VENV)" python -m venv $(VENV)
	@$(VENV)\Scripts\python.exe -m pip install --upgrade pip
	@$(VENV)\Scripts\python.exe -m pip install -r requirements.txt pyinstaller
	@echo === [Windows] Building $(APP_NAME).exe ===
	@$(VENV)\Scripts\pyinstaller.exe --noconfirm --onefile --windowed --name "$(APP_NAME)" $(ENTRY)
	@echo Done! Executable is at: dist\$(APP_NAME).exe


clean:
	@rm -rf build dist $(APP_NAME).spec $(VENV) 2>/dev/null || (rmdir /s /q build dist $(VENV) 2>nul & del /q $(APP_NAME).spec 2>nul)