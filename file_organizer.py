import os
import shutil
import sys

GROUPS = {
    "images": {".png", ".jpg", ".jpeg", ".webp", ".gif"},
    "docs": {".pdf", ".docx", ".txt", ".md", ".pptx"},
    "archives": {".zip", ".tar", ".gz", ".rar"},
    "code": {".py", ".c", ".cpp", ".js", ".html", ".css"},
}


def organize(target_dir):
    self_path = os.path.abspath(__file__)
    for name in os.listdir(target_dir):
        path = os.path.abspath(os.path.join(target_dir, name))
        if not os.path.isfile(path) or path == self_path:
            continue
        ext = os.path.splitext(name)[1].lower()
        dest_folder = "others"
        for folder, exts in GROUPS.items():
            if ext in exts:
                dest_folder = folder
                break
        out_dir = os.path.join(target_dir, dest_folder)
        os.makedirs(out_dir, exist_ok=True)
        shutil.move(path, os.path.join(out_dir, name))


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    organize(folder)
