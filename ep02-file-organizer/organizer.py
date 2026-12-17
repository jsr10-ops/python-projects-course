from pathlib import Path
import shutil

# 1. Define file categories and their extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".c", ".html", ".css", ".js", ".json"],
}


def organize_folder(folder_path: str) -> None:
    target_dir = Path(folder_path)

    # Check if the folder exists
    if not target_dir.exists() or not target_dir.is_dir():
        print("Error: Please enter a valid folder path.")
        return

    moved_count = 0

    # 2. Loop through every item in the folder
    for item in target_dir.iterdir():
        # Skip folders, only process files
        if not item.is_file():
            continue

        file_ext = item.suffix.lower()
        destination_folder_name = "Others"

        # 3. Match extension to a category
        for category, extensions in FILE_CATEGORIES.items():
            if file_ext in extensions:
                destination_folder_name = category
                break

        # 4. Create category folder if needed and move the file
        destination_dir = target_dir / destination_folder_name
        destination_dir.mkdir(exist_ok=True)

        destination_path = destination_dir / item.name
        shutil.move(str(item), str(destination_path))
        moved_count += 1
        print(f"Moved: {item.name} -> {destination_folder_name}/")

    print(f"\nDone! Organized {moved_count} files.")


if __name__ == "__main__":
    user_path = input("Enter the full path of the folder to organize: ").strip()
    organize_folder(user_path)
