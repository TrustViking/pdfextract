from __future__ import annotations


class Console:
    @staticmethod
    def info(message: str) -> None:
        print(f"[INFO] {message}")

    @staticmethod
    def warn(message: str) -> None:
        print(f"[WARN] {message}")

    @staticmethod
    def error(message: str) -> None:
        print(f"[ERROR] {message}")
