#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import shutil
from pathlib import Path


def ensure_dir(path: Path) -> None:
    """Create a directory if it does not exist."""
    path.mkdir(parents=True, exist_ok=True)


def next_available_name(target: Path) -> Path:
    """
    Return a free file path. If the file exists,
    append (1), (2), etc. until available.
    """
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
    - Move files into subfolders named after their extension.
    - Folders are ignored.
    - If no extension, move into "_no_ext".
    """
    if not folder_path.exists() or not folder_path.is_dir():
        print("❌ The provided path is not a valid directory")
        sys.exit(1)

    moved = 0
    for entry in folder_path.iterdir():
        if entry.is_dir():
            continue  # skip directories

        ext = entry.suffix.lower().lstrip(".")
        folder_name = ext.upper() if ext else "_no_ext"
        target_dir = folder_path / folder_name
        ensure_dir(target_dir)

        target_path = next_available_name(target_dir / entry.name)
        shutil.move(str(entry), str(target_path))
        moved += 1

    print(f"✅ Organized {moved} files in: {folder_path}")


if __name__ == "__main__":
    path_str = input("Enter the full path of the directory: ").strip()
    folder = Path(path_str).expanduser().resolve()
    organize_folder(folder)
