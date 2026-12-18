import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parents[1]
hours, avg = [], []
with open(ROOT / "reports/lab1/e2_workingday_avg_cnt_by_hour.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        hours.append(int(r["hr"]))
        avg.append(float(r["avg_cnt"]))

PEAKS = {7, 8, 17, 18}
BLUE, ORANGE = "#257de0", "#f47230"
INK, INK2, GRID, BASE = "#191919", "#666666", "#e7e7e7", "#c2c2c2"

fig, ax = plt.subplots(figsize=(9, 4.8), facecolor="white")
ax.set_facecolor("white")
colors = [ORANGE if h in PEAKS else BLUE for h in hours]
ax.bar(hours, avg, width=0.72, color=colors, edgecolor="white", linewidth=1)
for h, v in zip(hours, avg):
    if h in PEAKS:
        ax.text(h, v + 4, f"{v:.0f}", ha="center", va="bottom", fontsize=9, color=INK)
ax.set_xticks(range(24))
ax.set_xlabel("Hour of day (hr)", color=INK2)
ax.set_ylabel("Average cnt (rentals per hour)", color=INK2)
ax.set_title("Average rentals by hour, working days (synthetic data)",
             loc="left", fontsize=11, color=INK)
ax.set_ylim(0, 340)
ax.yaxis.grid(True, color=GRID, linewidth=1)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(BASE)
ax.tick_params(colors=INK2, length=0)
ax.legend(handles=[Patch(color=ORANGE, label="Commute peaks (hr 7-8, 17-18)"),
                   Patch(color=BLUE, label="Other hours")],
          frameon=False, labelcolor=INK2, loc="upper center", ncol=2)
fig.tight_layout()
out = ROOT / "reports/lab1/e2_avg_cnt_by_hour.png"
fig.savefig(out, dpi=150)
print("Saved:", out)
