# * Этот проект создан для распределения файлов в папке Downloads на категории: изображения, видео, документы, музыка и архивы.
# * Автор: IdemPotato

from pathlib import Path
import shutil

# ! Здесь присваивается путь к папке Downloads пользователя, а также создаются словари для хранения путей к категориям файлов и типов файлов.
downloads_folder = Path.home() / "Downloads"
folder_path = {
    "images": downloads_folder / "Images",
    "videos": downloads_folder / "Videos",
    "documents": downloads_folder / "Documents",
    "music": downloads_folder / "Music",
    "archives": downloads_folder / "Archives",
    "chess_games": downloads_folder / "Chess Games",
    "programs": downloads_folder / "Programs",
    "torrents": downloads_folder / "Torrents"
}
# ! Здесь задаются расширения файлов для каждой категории, чтобы программа могла правильно распределять файлы по папкам.
file_types = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"},
    "videos": {".mp4", ".avi", ".mkv", ".mov", ".wmv"},
    "documents": {".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"},
    "music": {".mp3", ".wav", ".flac", ".aac", ".m4a"},
    "archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "chess_games": {".pgn"},
    "programs": {".exe", ".msi", ".msix"},
    "torrents": {".torrent"}
}

# ! Здесь создаются папки для каждой категории файлов, если они еще не существуют.
for folder in folder_path.values():
    folder.mkdir(exist_ok=True)

# ! Здесь мы получаем список всех файлов в папке Downloads и проверяем их расширения, чтобы определить, в какую категорию они принадлежат. Затем файлы перемещаются в соответствующие папки.
for file in downloads_folder.iterdir():
    if not file.is_file():
        continue

    # ! Здесь мы получаем расширение файла и ищем соответствующую категорию в словаре file_types
    suffix = file.suffix.lower()
    category = None

    for folder_name, extensions in file_types.items():
        if suffix in extensions:
            category = folder_name
            break

    # ! Если категория найдена, файл перемещается в соответствующую папку, и выводится сообщение о перемещении файла.
    if category:
        destination = folder_path[category] / file.name
        shutil.move(str(file), str(destination))
        print(f"Файл {file.name} перемещен в папку {category}.")



