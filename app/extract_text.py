from __future__ import annotations

from pathlib import Path
from typing import List

import fitz  # PyMuPDF


class TextMdExtractor:
    def extract(self, page: fitz.Page) -> str:
        raw: str = page.get_text("text") or ""  # pyright: ignore[reportAssignmentType]
        raw = raw.replace("\r\n", "\n")

        lines: list[str] = []
        buffer: str | None = None

        for line in raw.split("\n"):
            stripped: str = line.strip()

            # убираем номера страниц
            if stripped.isdigit() and len(stripped) <= 3:
                continue

            if not stripped:
                continue

            # если предыдущая строка была с переносом
            if buffer is not None:
                # склеиваем перенос
                stripped = buffer[:-1] + stripped
                buffer = None

            # если строка заканчивается дефисом — это перенос
            if stripped.endswith("-") and len(stripped) > 1:
                buffer = stripped
                continue

            lines.append(stripped)

        # если вдруг остался хвост
        if buffer is not None:
            lines.append(buffer.rstrip("-"))

        return "\n".join(lines).strip()

    def write_page(self, out_dir: Path, page_index: int, text: str) -> None:
        path: Path = out_dir / f"page_{page_index + 1:04d}.md"
        path.write_text(text + "\n", encoding="utf-8")

    def write_single(self, out_dir: Path, pages: List[str]) -> None:
        path: Path = out_dir / "all_text.md"
        # content: str = "\n\n---\n\n".join(pages).strip() + "\n"
        content: str = "\n".join(pages).strip()
        path.write_text(content, encoding="utf-8")
