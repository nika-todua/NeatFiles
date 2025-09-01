#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import shutil
from pathlib import Path

# ჩამოთვლილი ფოტო ფორმატები
PHOTO_EXTENSIONS = {"jpg", "jpeg", "png", "gif", "bmp", "tiff", "webp"}

# ვიდეოების ფორმატები
VIDEO_EXTENSIONS = {"mp4", "mov", "avi", "mkv", "flv", "wmv", "m4v"}


def ensure_dir(path: Path) -> None:
    """Create a directory if it does not exist."""
    path.mkdir(parents=True, exist_ok=True)


def next_available_name(target: Path) -> Path:
    """Return a free file path. If the file exists, append (1), (2), etc. until available."""
    if not target.exists():
        return target

    stem, suffix = target.stem, target.suffix
    parent = target.parent

    for i in range(1, 10_000):  # reasonable upper limit
        candidate = parent / f"{stem} ({i}){suffix}"
        if not candidate.exists():
            return candidate

    raise RuntimeError(f"Could not find available name for {target}")


def organize_folder(folder_path: Path) -> None:
    """
    Organize files inside the given folder:
    - Move photos into 'Photos' folder.
    - Move videos into 'Videos' folder.
    - Other files are moved based on their extension.
    - Folders are ignored.
    - If no extension, move into "_no_ext".
    """
    if not folder_path.exists() or not folder_path.is_dir():
        print("❌ The provided path is not a valid directory")
        sys.exit(1)

    moved = 0

    def _classify(entry: Path) -> str:
        ext = entry.suffix.lower().lstrip(".")
        if ext in PHOTO_EXTENSIONS:
            return "Photos"
        if ext in VIDEO_EXTENSIONS:
            return "Videos"
        return ext.upper() if ext else "_no_ext"

    for entry in folder_path.iterdir():
        # only process regular files
        if not entry.is_file():
            continue

        # skip hidden files
        if entry.name.startswith("."):
            continue

        folder_name = _classify(entry)
        target_dir = folder_path / folder_name
        ensure_dir(target_dir)

        try:
            target_path = next_available_name(target_dir / entry.name)
            shutil.move(str(entry), str(target_path))
            moved += 1
        except Exception as exc:
            print(f"⚠️ Could not move {entry.name}: {exc}")

    print(f"✅ Organized {moved} files in: {folder_path}")


if __name__ == "__main__":
    path_str = input("Enter the full path of the directory: ").strip()
    folder = Path(path_str).expanduser().resolve()
    organize_folder(folder)
