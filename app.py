import sys
import shutil
from pathlib import Path

def ensure_dir(d: Path) -> None:
    d.mkdir(parents=True, exist_ok=True)

def next_available_name(target: Path) -> Path:
    if not target.exists():
        return target
    stem, suffix = target.stem, target.suffix
    parent = target.parent
    i = 1
    while True:
        candidate = parent / f"{stem} ({i}){suffix}"
        if not candidate.exists():
            return candidate
        i += 1

def organize_folder(folder_path: Path):
    if not folder_path.exists() or not folder_path.is_dir():
        print("❌ მითითებული ბილიკი არ არის სწორი საქაღალდე")
        sys.exit(1)

    moved = 0
    for entry in folder_path.iterdir():
        # საქაღალდეებს არ ვეხებით
        if entry.is_dir():
            continue

        # ყველა დანარჩენს (ფაილი, ლინკი, სხვა ტიპიც) მივიჩნევ ფაილად
        ext = entry.suffix.lower().lstrip('.')
        folder_name = ext.upper() if ext else "_no_ext"
        target_dir = folder_path / folder_name
        ensure_dir(target_dir)

        target_path = target_dir / entry.name
        target_path = next_available_name(target_path)
        shutil.move(str(entry), str(target_path))
        moved += 1

    print(f"✅ დალაგდა {moved} ფაილი დირექტორიაში: {folder_path}")

if __name__ == "__main__":
    path_str = input("შეიყვანე დირექტორიის სრული ბილიკი: ").strip()
    folder = Path(path_str).expanduser().resolve()
    organize_folder(folder)
