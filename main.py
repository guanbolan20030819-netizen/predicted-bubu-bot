"""Standalone entry point to copy PREDICTED.json to /output/PREDICTED.json."""

from __future__ import annotations

from pathlib import Path
import shutil

OUTPUT_PREDICTED_PATH = Path("/output/PREDICTED.json")


def copy_predicted_json(
    source_path: Path | None = None,
    dest_path: Path = OUTPUT_PREDICTED_PATH,
) -> bool:
    src = source_path if source_path is not None else Path(__file__).resolve().parent / "PREDICTED.json"
    if not src.is_file():
        return False
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest_path)
    return True


def main() -> None:
    copy_predicted_json()


if __name__ == "__main__":
    main()
