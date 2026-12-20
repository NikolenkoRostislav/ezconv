APP_NAME := ezconv
ENTRY := main.py
VENV := .venv

.PHONY: build clean

build:
ifeq ($(OS),Windows_NT)
	@echo === [Windows] Checking system dependencies ===
	@where python >nul 2>nul || (echo Installing Python via winget... && winget install --id Python.Python.3.12 -e --source winget)
	@where ffmpeg >nul 2>nul || (echo Installing FFmpeg via winget... && winget install --id Gyan.FFmpeg -e --source winget)
	@where soffice >nul 2>nul || if not exist "C:\Program Files\LibreOffice\program\soffice.exe" (echo Installing LibreOffice via winget... && winget install --id TheDocumentFoundation.LibreOffice -e --source winget)
	@echo === [Windows] Setting up virtual environment and Python dependencies ===
	@if not exist "$(VENV)" python -m venv $(VENV)
	@$(VENV)\Scripts\python.exe -m pip install --upgrade pip
	@$(VENV)\Scripts\python.exe -m pip install -r requirements.txt pyinstaller
	@echo === [Windows] Building $(APP_NAME).exe ===
	@$(VENV)\Scripts\pyinstaller.exe --noconfirm --onefile --windowed --name "$(APP_NAME)" $(ENTRY)
	@echo Done! Executable is at: dist\$(APP_NAME).exe
else
	@echo "=== [Linux] Checking system dependencies ==="
	@command -v python3 >/dev/null 2>&1 || (echo "Installing python3..." && sudo apt update && sudo apt install -y python3 python3-venv python3-pip)
	@python3 -c "import tkinter" >/dev/null 2>&1 || (echo "Installing python3-tk..." && sudo apt update && sudo apt install -y python3-tk)
	@command -v ffmpeg >/dev/null 2>&1 || (echo "Installing ffmpeg..." && sudo apt update && sudo apt install -y ffmpeg)
	@command -v soffice >/dev/null 2>&1 || command -v libreoffice >/dev/null 2>&1 || (echo "Installing LibreOffice..." && sudo apt update && sudo apt install -y libreoffice)
	@echo "=== [Linux] Setting up virtual environment & Python dependencies ==="
	@test -d $(VENV) || python3 -m venv $(VENV)
	@$(VENV)/bin/pip install --upgrade pip
	@$(VENV)/bin/pip install -r requirements.txt pyinstaller
	@echo "=== [Linux] Building $(APP_NAME) ==="
	@$(VENV)/bin/pyinstaller --noconfirm --onefile --windowed --name "$(APP_NAME)" $(ENTRY)
	@echo "Done! Executable is at: dist/$(APP_NAME)"
endif

clean:
ifeq ($(OS),Windows_NT)
	@if exist build rmdir /s /q build
	@if exist dist rmdir /s /q dist
	@if exist $(VENV) rmdir /s /q $(VENV)
	@if exist $(APP_NAME).spec del /q $(APP_NAME).spec
else
	@rm -rf build dist $(APP_NAME).spec $(VENV)
endif