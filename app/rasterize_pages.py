from __future__ import annotations

from pathlib import Path

try:
    from pdf2image import convert_from_path  # type: ignore
except Exception:  # pragma: no cover
    convert_from_path = None  # type: ignore

try:
    from tqdm import tqdm  # type: ignore
except Exception:  # pragma: no cover
    tqdm = None  # type: ignore

from .poppler import PopplerResolver


class PageRasterizer:
    """
    PDF page -> PNG (scan->foto).
    Enabled ONLY with --pages_scan2foto
    """

    def rasterize(
        self, entry_script_path: Path, pdf_path: Path, out_dir: Path, dpi: int
    ) -> int:
        if convert_from_path is None:
            raise RuntimeError(
                "pdf2image is not installed. Install: pip install pdf2image"
            )

        poppler_bin: Path = PopplerResolver.resolve_or_fail(
            entry_script_path=entry_script_path
        )

        images = convert_from_path(
            pdf_path=str(pdf_path),
            dpi=dpi,
            poppler_path=str(poppler_bin),
        )

        iterator = images
        if tqdm is not None:
            iterator = tqdm(images, desc="Render pages (scan->foto)", unit="page")  # type: ignore[assignment]

        for i, img in enumerate(iterator):
            out_path: Path = out_dir / f"page_{i + 1:04d}.png"
            img.save(out_path, "PNG")

        return len(images)
