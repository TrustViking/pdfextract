from __future__ import annotations

from pathlib import Path


class DirectoryManager:
    def prepare_dir(self, target_dir: Path, overwrite: bool) -> None:
        if target_dir.exists() and overwrite:
            for item in sorted(target_dir.rglob("*"), reverse=True):
                if item.is_file():
                    item.unlink()
                elif item.is_dir():
                    try:
                        item.rmdir()
                    except OSError:
                        pass

        target_dir.mkdir(parents=True, exist_ok=True)
