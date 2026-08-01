import csv
import sys
from collections import defaultdict


def summarize(csv_path):
    totals = defaultdict(float)
    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            totals[row["category"]] += float(row["amount"])
    grand = 0.0
    for cat, amt in sorted(totals.items()):
        print(f"{cat:15s} {amt:8.2f}")
        grand += amt
    print("-" * 24)
    print(f"{'Total':15s} {grand:8.2f}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python expense_sum.py expenses.csv")
    else:
        summarize(sys.argv[1])
