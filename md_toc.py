import re
import sys


def make_slug(text):
    slug = re.sub(r"[^a-z0-9\s-]", "", text.lower()).strip()
    return re.sub(r"\s+", "-", slug)


def build_toc(md_path):
    with open(md_path, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^(#{1,4})\s+(.*)", line.strip())
            if m:
                level = len(m.group(1))
                title = m.group(2).strip()
                indent = "  " * (level - 1)
                print(f"{indent}- [{title}](#{make_slug(title)})")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python md_toc.py README.md")
    else:
        build_toc(sys.argv[1])
