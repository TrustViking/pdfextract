from __future__ import annotations

import argparse
from pathlib import Path
from typing import Optional

from .models import CliArgs
from .console import Console


class ArgParser:
    def parse(self) -> CliArgs:
        parser = argparse.ArgumentParser(
            prog="pdfextract",
            description=(
                "BASE (default): extract text (.md) + embedded images\n"
                "OPTIONAL: render pages to PNG with --pages_scan2foto"
            ),
            formatter_class=argparse.RawTextHelpFormatter,
        )

        parser.add_argument("pdf", type=str, help="Path to PDF file")
        parser.add_argument("--out-root", type=str, default=None)

        parser.add_argument(
            "--pages_scan2foto",
            action="store_true",
            help="Render each PDF page to PNG (scan -> foto)",
        )
        parser.add_argument("--dpi", type=int, default=300)

        parser.add_argument("--no-embedded", action="store_true")
        parser.add_argument("--no-text", action="store_true")

        parser.add_argument("--text-mode", choices=["page", "single"], default="page")
        parser.add_argument("--overwrite", action="store_true")

        ns = parser.parse_args()

        pdf_path: Path = Path(ns.pdf).expanduser().resolve()
        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")

        out_root: Optional[Path] = Path(ns.out_root).resolve() if ns.out_root else None

        dpi: int = int(ns.dpi)
        if dpi < 72 or dpi > 1200:
            Console.warn("DPI should be in [72..1200]. Using 300.")
            dpi = 300

        return CliArgs(
            pdf_path=pdf_path,
            out_root=out_root,
            pages_scan2foto=bool(ns.pages_scan2foto),
            dpi=dpi,
            save_embedded_images=(not ns.no_embedded),
            save_text_md=(not ns.no_text),
            text_mode=str(ns.text_mode),
            overwrite=bool(ns.overwrite),
        )
