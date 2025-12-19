from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Optional

from .models import AppPaths


class PathsBuilder:
    def build(self, pdf_path: Path, out_root: Optional[Path]) -> AppPaths:

        timestamp: str = dt.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        base_dir: Path = out_root if out_root else pdf_path.parent
        output_dir: Path = base_dir / f"{timestamp}_{pdf_path.stem}"

        return AppPaths(
            pdf_path=pdf_path,
            output_dir=output_dir,
            images_pages_dir=output_dir / "images_pages",
            images_embedded_dir=output_dir / "images_embedded",
            text_dir=output_dir / "text",
            manifest_path=output_dir / "manifest.json",
        )
