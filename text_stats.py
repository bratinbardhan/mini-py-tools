import sys


def stats(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    words = text.split()
    print(f"Lines: {len(lines)}")
    print(f"Words: {len(words)}")
    print(f"Chars: {len(text)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python text_stats.py <file>")
    else:
        stats(sys.argv[1])
