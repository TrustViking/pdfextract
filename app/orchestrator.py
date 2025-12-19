from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

import fitz  # PyMuPDF

from .console import Console
from .dirs import DirectoryManager
from .extract_images import EmbeddedImageExtractor
from .extract_text import TextMdExtractor
from .models import AppPaths, CliArgs, RunResult
from .rasterize_pages import PageRasterizer


try:
    from tqdm import tqdm  # type: ignore
except Exception:  # pragma: no cover
    tqdm = None  # type: ignore


class PdfExtractor:
    def __init__(self) -> None:
        self._dirs = DirectoryManager()
        self._text = TextMdExtractor()
        self._images = EmbeddedImageExtractor()
        self._raster = PageRasterizer()

    def run(self, entry_script_path: Path, paths: AppPaths, args: CliArgs) -> RunResult:
        self._prepare_dirs(paths, args)

        with fitz.open(paths.pdf_path) as doc:
            pages_total: int = doc.page_count
            Console.info(f"PDF pages: {pages_total}")

            # text
            text_pages: List[str] = []
            text_chars: int = 0
            text_files: int = 0

            if args.save_text_md:
                iterator = range(pages_total)
                if tqdm is not None:
                    iterator = tqdm(iterator, desc="Extract text", unit="page")  # type: ignore[assignment]

                for i in iterator:
                    page = doc.load_page(i)
                    text = self._text.extract(page)
                    text_pages.append(text)
                    text_chars += len(text)

                    if args.text_mode == "page":
                        self._text.write_page(paths.text_dir, i, text)
                        text_files += 1

                if args.text_mode == "single":
                    self._text.write_single(paths.text_dir, text_pages)
                    text_files = 1

            # embedded images
            embedded_images: int = 0
            if args.save_embedded_images:
                embedded_images = self._images.extract_all(
                    doc, paths.images_embedded_dir
                )

        # pages scan->foto
        pages_rendered: int = 0
        if args.pages_scan2foto:
            pages_rendered = self._raster.rasterize(
                entry_script_path=entry_script_path,
                pdf_path=paths.pdf_path,
                out_dir=paths.images_pages_dir,
                dpi=args.dpi,
            )

        manifest: Dict[str, Any] = {
            "input_pdf": str(paths.pdf_path),
            "output_dir": str(paths.output_dir),
            "options": {
                "pages_scan2foto": args.pages_scan2foto,
                "dpi": args.dpi if args.pages_scan2foto else None,
                "save_embedded_images": args.save_embedded_images,
                "save_text_md": args.save_text_md,
                "text_mode": args.text_mode,
                "overwrite": args.overwrite,
            },
            "stats": {
                "pages_total": pages_total,
                "pages_rendered": pages_rendered,
                "embedded_images_total": embedded_images,
                "text_files_saved": text_files,
                "text_total_chars": text_chars,
            },
        }

        paths.manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        return RunResult(
            pages_total=pages_total,
            pages_rendered=pages_rendered,
            embedded_images_total=embedded_images,
            text_files_saved=text_files,
            text_total_chars=text_chars,
            output_dir=paths.output_dir,
            manifest_path=paths.manifest_path,
        )

    def _prepare_dirs(self, paths: AppPaths, args: CliArgs) -> None:
        self._dirs.prepare_dir(paths.output_dir, args.overwrite)

        if args.save_text_md:
            self._dirs.prepare_dir(paths.text_dir, args.overwrite)
        if args.save_embedded_images:
            self._dirs.prepare_dir(paths.images_embedded_dir, args.overwrite)
        if args.pages_scan2foto:
            self._dirs.prepare_dir(paths.images_pages_dir, args.overwrite)
