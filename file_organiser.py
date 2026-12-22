import shutil
from pathlib import Path

# 1. Set the folder you want to organize (e.g., Downloads)
TARGET_FOLDER = Path.home() / "Downloads"

# 2. Define folder names and their matching file extensions
CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi"},
    "Audio": {".mp3", ".wav", ".aac", ".flac"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Installers": {".exe", ".msi", ".dmg", ".deb", ".apk"},
}

def organize_files(folder_path: Path):
    if not folder_path.exists():
        print(f"Folder not found: {folder_path}")
        return

    moved_count = 0

    for item in folder_path.iterdir():
        # Skip folders and hidden files
        if item.is_dir() or item.name.startswith("."):
            continue

        ext = item.suffix.lower()
        # Default to "Others" if the extension isn't listed above
        destination_name = next(
            (cat for cat, exts in CATEGORIES.items() if ext in exts),
            "Others"
        )

        destination_folder = folder_path / destination_name
        destination_folder.mkdir(exist_ok=True)

        destination_file = destination_folder / item.name

        # Rename file if one with the same name already exists in the destination
        counter = 1
        while destination_file.exists():
            destination_file = destination_folder / f"{item.stem}_{counter}{item.suffix}"
            counter += 1

        shutil.move(str(item), str(destination_file))
        print(f"Moved: {item.name} -> {destination_name}/")
        moved_count += 1

    print(f"\nDone! Organized {moved_count} files.")

if __name__ == "__main__":
    organize_files(TARGET_FOLDER)
