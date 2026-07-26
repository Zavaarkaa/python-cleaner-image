from pathlib import Path
import shutil
import time

downloads_folder = Path.home() / "Downloads"
images_folder = downloads_folder / "Изображения"


image_extensions = [".jpg", ".jpeg", ".png", ".gif", ".webp"]
images_folder.mkdir(exist_ok=True)
for file in downloads_folder.iterdir():
    if file.is_file() and file.suffix.lower() in image_extensions:



        destination = images_folder / file.name

        shutil.move(file, destination)

        print(f"{file.name} перемещен в {images_folder}")