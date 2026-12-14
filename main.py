from pathlib import Path
import shutil
import sys
from typing import Optional


CATEGORY_FOLDERS = {
    "images": "Images",
    "videos": "Videos",
    "documents": "Documents",
    "music": "Music",
    "archives": "Archives",
    "chess_games": "Chess Games",
    "programs": "Programs",
    "torrents": "Torrents",
}

FILE_TYPES = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"},
    "videos": {".mp4", ".avi", ".mkv", ".mov", ".wmv"},
    "documents": {".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"},
    "music": {".mp3", ".wav", ".flac", ".aac", ".m4a"},
    "archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "chess_games": {".pgn"},
    "programs": {".exe", ".msi", ".msix"},
    "torrents": {".torrent"},
}

EXTENSION_CATEGORIES = {
    extension: category
    for category, extensions in FILE_TYPES.items()
    for extension in extensions
}


def get_category(file: Path) -> Optional[str]:
    return EXTENSION_CATEGORIES.get(file.suffix.lower())


def get_available_destination(destination: Path) -> Path:
    if not destination.exists() and not destination.is_symlink():
        return destination

    counter = 1
    while True:
        candidate = destination.with_name(
            "{} ({}){}".format(destination.stem, counter, destination.suffix)
        )
        if not candidate.exists() and not candidate.is_symlink():
            return candidate
        counter += 1


def organize(downloads_folder: Optional[Path] = None) -> None:
    if downloads_folder is None:
        downloads_folder = Path.home() / "Downloads"

    folder_paths = {
        category: downloads_folder / folder_name
        for category, folder_name in CATEGORY_FOLDERS.items()
    }

    for folder in folder_paths.values():
        folder.mkdir(exist_ok=True)

    for file in downloads_folder.iterdir():
        if not file.is_file():
            continue

        category = get_category(file)
        if category is None:
            continue

        destination = get_available_destination(folder_paths[category] / file.name)
        try:
            shutil.move(str(file), str(destination))
        except OSError as error:
            print("Не удалось переместить {}: {}".format(file.name, error), file=sys.stderr)
            continue

        print(
            "Файл {} перемещен в папку {}.".format(
                file.name, destination.parent.name
            )
        )


if __name__ == "__main__":
    organize()
