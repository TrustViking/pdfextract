from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass(frozen=True)
class CliArgs:
    pdf_path: Path
    out_root: Optional[Path]

    pages_scan2foto: bool
    dpi: int

    save_embedded_images: bool
    save_text_md: bool

    text_mode: str  # "page" | "single"
    overwrite: bool


@dataclass(frozen=True)
class AppPaths:
    pdf_path: Path
    output_dir: Path
    images_pages_dir: Path
    images_embedded_dir: Path
    text_dir: Path
    manifest_path: Path


@dataclass(frozen=True)
class RunResult:
    pages_total: int
    pages_rendered: int
    embedded_images_total: int
    text_files_saved: int
    text_total_chars: int
    output_dir: Path
    manifest_path: Path
