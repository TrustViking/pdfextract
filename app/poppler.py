from __future__ import annotations

from pathlib import Path


class PopplerResolver:
    """
    Resolves poppler relative to entry script directory:
    ./poppler/Library/bin/pdftoppm(.exe)
    """

    @staticmethod
    def resolve_or_fail(entry_script_path: Path) -> Path:
        script_dir: Path = entry_script_path.resolve().parent
        poppler_bin: Path = script_dir / "poppler" / "Library" / "bin"

        if not poppler_bin.exists():
            raise RuntimeError(
                f"Poppler not found: {poppler_bin}\n"
                "Expected рядом с pdf2imagetext.py:\n"
                "  poppler/Library/bin/pdftoppm(.exe)"
            )

        candidates: list[Path] = [
            poppler_bin / "pdftoppm.exe",
            poppler_bin / "pdftoppm",
        ]
        if not any(p.exists() for p in candidates):
            raise RuntimeError(f"pdftoppm binary not found in: {poppler_bin}")

        return poppler_bin
