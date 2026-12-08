import os
import sys


def rename_prefix(folder, prefix, apply_changes=False):
    files = sorted(f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f)))
    for idx, name in enumerate(files, start=1):
        ext = os.path.splitext(name)[1]
        new_name = f"{prefix}_{idx:02d}{ext}"
        print(f"{name} -> {new_name}")
        if apply_changes:
            os.rename(os.path.join(folder, name), os.path.join(folder, new_name))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python batch_rename.py <folder> <prefix> [--apply]")
    else:
        rename_prefix(sys.argv[1], sys.argv[2], "--apply" in sys.argv)
