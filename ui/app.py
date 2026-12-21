import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from tkinter import filedialog, messagebox

import customtkinter as ctk

from core.dispatcher import convert_file, get_valid_targets

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

TAB_CONFIGS = {
    "Video": {
        "input_exts": ("*.mp4", "*.mov"),
        "target_formats": ["mp4", "mov", "mp3", "ogg", "wav"],
        "default_target": "mov",
        "file_label": "Video Files",
    },
    "Audio": {
        "input_exts": ("*.mp3", "*.ogg", "*.wav"),
        "target_formats": ["mp3", "ogg", "wav"],
        "default_target": "mp3",
        "file_label": "Audio Files",
    },
    "Image": {
        "input_exts": ("*.png", "*.jpg", "*.jpeg", "*.webp"),
        "target_formats": ["png", "jpg", "jpeg", "webp"],
        "default_target": "png",
        "file_label": "Image Files",
    },
    "Office": {
        "input_exts": (
            "*.docx", "*.doc", "*.odt", "*.rtf", "*.txt",
            "*.xlsx", "*.xls", "*.ods", "*.csv",
            "*.pptx", "*.ppt", "*.odp",
        ),
        "target_formats": [
            "pdf",
            "docx", "doc", "odt", "rtf", "txt",
            "xlsx", "xls", "ods", "csv",
            "pptx", "ppt", "odp",
        ],
        "default_target": "pdf",
        "file_label": "Office Files",
    },
    "To PDF": {
        "input_exts": (
            "*.docx", "*.doc", "*.odt", "*.rtf", "*.txt",
            "*.xlsx", "*.xls", "*.ods", "*.csv",
            "*.pptx", "*.ppt", "*.odp",
            "*.odg",
            "*.png", "*.jpg", "*.jpeg", "*.webp",
        ),
        "target_formats": ["pdf"],
        "default_target": "pdf",
        "file_label": "PDF-Convertible Files",
    },
}


class ConverterTab(ctk.CTkFrame):
    def __init__(self, master, name: str, config: dict):
        super().__init__(master, fg_color="transparent")
        self.name = name
        self.input_exts = config["input_exts"]
        self.file_label = config["file_label"]
        self.files: list[Path] = []
        self.file_rows: dict[Path, ctk.CTkFrame] = {}
        self.output_dir: Path | None = None

        self._build_ui(config["target_formats"], config["default_target"])

    def _build_ui(self, target_formats: list[str], default_target: str):
        top_frame = ctk.CTkFrame(self)
        top_frame.pack(fill="x", padx=8, pady=(8, 4))

        ctk.CTkButton(top_frame, text="Add Files", command=self.add_files).pack(side="left", padx=8, pady=8)
        ctk.CTkButton(top_frame, text="Clear List", fg_color="gray", command=self.clear_files).pack(side="left", padx=4, pady=8)
        ctk.CTkButton(top_frame, text="Output Folder (Optional)", command=self.pick_output_dir).pack(side="right", padx=8, pady=8)

        self.file_list_frame = ctk.CTkScrollableFrame(self, label_text=f"Queued {self.file_label}")
        self.file_list_frame.pack(fill="both", expand=True, padx=8, pady=8)

        bottom_frame = ctk.CTkFrame(self)
        bottom_frame.pack(fill="x", padx=8, pady=(4, 8))

        ctk.CTkLabel(bottom_frame, text="Convert to:").pack(side="left", padx=(12, 6), pady=12)
        self.format_var = ctk.StringVar(value=default_target)
        self.format_menu = ctk.CTkOptionMenu(
            bottom_frame,
            variable=self.format_var,
            values=target_formats,
        )
        self.format_menu.pack(side="left", padx=6, pady=12)

        self.convert_btn = ctk.CTkButton(bottom_frame, text="Convert All", command=self.start_conversion)
        self.convert_btn.pack(side="right", padx=12, pady=12)

        self.status_label = ctk.CTkLabel(self, text="Ready", anchor="w")
        self.status_label.pack(fill="x", padx=12, pady=(0, 6))

    def _add_file_row(self, path_obj: Path):
        row = ctk.CTkFrame(self.file_list_frame)
        row.pack(fill="x", padx=4, pady=3)

        label = ctk.CTkLabel(row, text=str(path_obj), anchor="w")
        label.pack(side="left", fill="x", expand=True, padx=(10, 6), pady=4)

        remove_btn = ctk.CTkButton(
            row,
            text="X",
            width=28,
            height=24,
            fg_color="#a83232",
            hover_color="#802222",
            command=lambda p=path_obj: self.remove_file(p),
        )
        remove_btn.pack(side="right", padx=6, pady=4)

        self.file_rows[path_obj] = row

    def _update_status_count(self):
        if not self.files:
            self.status_label.configure(text="Ready")
        else:
            self.status_label.configure(text=f"{len(self.files)} file(s) queued.")

    def add_files(self):
        paths = filedialog.askopenfilenames(
            filetypes=[(self.file_label, " ".join(self.input_exts)), ("All Files", "*.*")]
        )
        for p in paths:
            path_obj = Path(p)
            if path_obj not in self.files:
                self.files.append(path_obj)
                self._add_file_row(path_obj)
        self._update_status_count()

    def remove_file(self, path_obj: Path):
        if path_obj in self.files:
            self.files.remove(path_obj)
        row = self.file_rows.pop(path_obj, None)
        if row is not None:
            row.destroy()
        self._update_status_count()

    def clear_files(self):
        self.files.clear()
        for row in self.file_rows.values():
            row.destroy()
        self.file_rows.clear()
        self._update_status_count()

    def pick_output_dir(self):
        folder = filedialog.askdirectory()
        if folder:
            self.output_dir = Path(folder)
            self.status_label.configure(text=f"Output folder: {self.output_dir}")

    def start_conversion(self):
        if not self.files:
            messagebox.showinfo("No Files", "Add at least one file first.")
            return

        target = self.format_var.get()
        self.convert_btn.configure(state="disabled")
        self.status_label.configure(text="Converting...")

        threading.Thread(target=self._run_batch, args=(list(self.files), target), daemon=True).start()

    def _run_batch(self, files: list[Path], target: str):
        succeeded, failed = 0, []
        with ThreadPoolExecutor(max_workers=4) as executor:
            futures = {
                executor.submit(convert_file, f, target, self.output_dir): f
                for f in files
                if target in get_valid_targets(f.suffix)
            }
            skipped = len(files) - len(futures)
            for future in as_completed(futures):
                src = futures[future]
                try:
                    future.result()
                    succeeded += 1
                except Exception as exc:
                    failed.append(f"{src.name}: {exc}")

        def _finish():
            self.convert_btn.configure(state="normal")
            msg = f"Done: {succeeded} converted, {skipped} skipped (incompatible), {len(failed)} failed."
            self.status_label.configure(text=msg)
            if failed:
                messagebox.showerror("Some Conversions Failed", "\n\n".join(failed[:5]))

        self.after(0, _finish)


class ConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Universal File Converter")
        self.geometry("720x520")

        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True, padx=16, pady=12)

        for tab_name, config in TAB_CONFIGS.items():
            tab_frame = self.tabview.add(tab_name)
            converter_tab = ConverterTab(tab_frame, tab_name, config)
            converter_tab.pack(fill="both", expand=True)