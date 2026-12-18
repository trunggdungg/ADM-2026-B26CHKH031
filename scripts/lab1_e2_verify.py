import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
total = defaultdict(int)
count = defaultdict(int)
with open(ROOT / "data/raw/hour.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["workingday"] == "1":
            h = int(row["hr"])
            total[h] += int(row["cnt"])
            count[h] += 1

for h in (3, 8, 17):
    print(f"hr={h}: avg_cnt={round(total[h] / count[h], 2)}, n_rows={count[h]}")
