# ezconv

A simple desktop app to convert video, audio, image, and office files locally.

## Supported Formats

- **Video:** `mp4`, `mov` (also extract audio to `mp3`, `ogg`, `wav`)
- **Audio:** `mp3`, `ogg`, `wav`
- **Images:** `png`, `jpg`, `jpeg`, `webp`
- **Office:** `docx`, `doc`, `odt`, `rtf`, `txt`, `xlsx`, `xls`, `ods`, `csv`, `pptx`, `ppt`, `odp`
- **To PDF:** Any Office document, `odg`, or image

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/NikolenkoRostislav/ezconv.git
cd ezconv
```

### 2. Build ezconv

On Windows (PowerShell):
```
.\install.ps1
```

On Linux:
```
chmod +x install.sh
./install.sh
```

(Alternatively, if you have make installed, you can just run make on either OS.)

### 3. Find your executable

Once the build finishes, you'll find the compiled executable in the `dist/` directory.

```text
ezconv/
└── dist/
    └── ...
```