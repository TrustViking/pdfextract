from __future__ import annotations

from typing import Any, Dict, List

from pathlib import Path

import fitz  # PyMuPDF

try:
    from tqdm import tqdm  # type: ignore
except Exception:  # pragma: no cover
    tqdm = None  # type: ignore


class EmbeddedImageExtractor:
    def __init__(self, min_image_bytes: int = 1024) -> None:
        self._min_image_bytes: int = min_image_bytes

    def extract_all(self, doc: fitz.Document, out_dir: Path) -> int:
        total: int = 0

        iterator = range(doc.page_count)
        if tqdm is not None:
            iterator = tqdm(iterator, desc="Extract embedded images", unit="page")  # type: ignore[assignment]

        for page_index in iterator:
            page: fitz.Page = doc.load_page(page_index)
            images: List[Any] = page.get_images(full=True)

            saved: int = 0
            for img in images:
                xref: int = int(img[0])
                base: Dict[str, Any] = doc.extract_image(xref)

                data: bytes = base.get("image", b"")
                ext: str = str(base.get("ext", "bin")).lower()
                if ext == "jpeg":
                    ext = "jpg"

                if len(data) < self._min_image_bytes:
                    continue

                saved += 1
                out_path: Path = (
                    out_dir / f"page_{page_index + 1:04d}_img_{saved:04d}.{ext}"
                )
                out_path.write_bytes(data)

            total += saved

        return total
