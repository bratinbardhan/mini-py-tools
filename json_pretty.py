import json
import sys


def main():
    if len(sys.argv) < 2:
        print("Usage: python json_pretty.py <file.json>")
        return
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
