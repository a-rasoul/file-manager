import shutil
from pathlib import Path

def organize_files(source: str):
    source_path = Path(source)

    if not source_path.exists():
        raise FileNotFoundError("Source directory does not exist.")

    files = [f for f in source_path.iterdir() if f.is_file()]

    for file in files:
        ext = file.suffix.lower()
        folder_name = ext[1:] if ext else "unknown"

        dest_folder = source_path / folder_name
        dest_folder.mkdir(exist_ok=True)

        target = dest_folder / file.name

        # overwrite
        if target.exists():
            target = dest_folder / f"{file.stem}_copy{file.suffix}"

        shutil.move(file, target)

    print("Files organized successfully.")

if __name__ == "__main__":
    folder = input("Enter directory path: ").strip()
    organize_files(folder)

