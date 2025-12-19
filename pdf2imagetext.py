from __future__ import annotations

from pathlib import Path

from app import ArgParser, PdfExtractor, PathsBuilder
from app.console import Console


def main() -> None:
    args = ArgParser().parse()
    paths = PathsBuilder().build(args.pdf_path, args.out_root)

    Console.info(f"Output: {paths.output_dir}")

    extractor = PdfExtractor()
    result = extractor.run(entry_script_path=Path(__file__), paths=paths, args=args)

    Console.info("Done.")
    Console.info(f"Pages total: {result.pages_total}")
    Console.info(f"Embedded images: {result.embedded_images_total}")
    Console.info(f"Text saved: {result.text_files_saved} file(s)")
    Console.info(f"Pages rendered (scan->foto): {result.pages_rendered}")
    Console.info(f"Manifest: {result.manifest_path}")


if __name__ == "__main__":
    main()
