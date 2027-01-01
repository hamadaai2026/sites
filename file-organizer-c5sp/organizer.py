import os
import shutil
import sys

def organize_folder(folder_path):
    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a valid directory.")
        return
    # Dictionary to hold counts per extension
    report = {}
    # Walk through items in the folder (non-recursive)
    for item in os.listdir(folder_path):
        item_path = os.path.join(folder_path, item)
        if os.path.isfile(item_path):
            _, ext = os.path.splitext(item)
            ext = ext.lower() if ext else "no_extension"
            target_dir = os.path.join(folder_path, ext.lstrip('.'))
            os.makedirs(target_dir, exist_ok=True)
            shutil.move(item_path, os.path.join(target_dir, item))
            report[ext] = report.get(ext, 0) + 1
    # Print report
    print("--- Organization Report ---")
    total = sum(report.values())
    print(f"Total files processed: {total}")
    for ext, count in sorted(report.items()):
        ext_display = ext if ext != "no_extension" else "[no extension]"
        print(f"{ext_display}: {count} file(s)")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python organizer.py <folder_path>")
    else:
        organize_folder(sys.argv[1])
