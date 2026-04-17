import os
import shutil
folder_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_folder")
folder_path = "test_folder"

file_types = {
    "Images": [".jpg", ".png", ".jpeg", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".flac"],
}

def get_category(filename: str) -> str:
    ext = os.path.splitext(filename)[1].lower()  # handles case-insensitivity
    for category, extensions in file_types.items():
        if ext in extensions:
            return category
    return "Others"

def organize_files(folder: str) -> None:
    if not os.path.exists(folder):
        print(f"Folder '{folder}' does not exist.")
        return

    category_folders = set(file_types.keys()) | {"Others"}
    moved, skipped = 0, 0

    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)

        # Skip subdirectories (including the ones we create)
        if not os.path.isfile(file_path):
            continue

        category = get_category(filename)
        dest_folder = os.path.join(folder, category)
        os.makedirs(dest_folder, exist_ok=True)

        dest_path = os.path.join(dest_folder, filename)

        # Avoid overwriting existing files
        if os.path.exists(dest_path):
            print(f"Skipped (already exists): {filename}")
            skipped += 1
            continue

        try:
            shutil.move(file_path, dest_path)
            print(f"Moved '{filename}' → {category}/")
            moved += 1
        except (PermissionError, OSError) as e:
            print(f"Error moving '{filename}': {e}")
            skipped += 1

    print(f"\nDone! {moved} file(s) moved, {skipped} skipped.")

organize_files(folder_path)