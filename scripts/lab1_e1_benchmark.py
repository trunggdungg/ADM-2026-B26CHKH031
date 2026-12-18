import json
import statistics
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
WORKER = ROOT / "scripts" / "lab1_e1_worker.py"
N = sys.argv[1] if len(sys.argv) > 1 else "40000000"
MASTERS = ["local[1]", "local[2]"]
ROUNDS = 2

acc = {m: {"times": [], "cpu": [], "ram": [], "parts": None} for m in MASTERS}
for rnd in range(ROUNDS):
    order = MASTERS if rnd % 2 == 0 else MASTERS[::-1]
    for m in order:
        print("Round", rnd + 1, "running", m, "...", flush=True)
        p = subprocess.run([sys.executable, str(WORKER), m, N],
                           capture_output=True, text=True,
                           encoding="utf-8", errors="replace", cwd=str(ROOT))
        line = next((l for l in p.stdout.splitlines() if l.startswith("E1_RESULT ")), None)
        if line is None:
            print(p.stdout[-1500:])
            print(p.stderr[-1500:])
            raise SystemExit("worker failed for " + m)
        r = json.loads(line[len("E1_RESULT "):])
        acc[m]["times"] += r["times_s"]
        acc[m]["cpu"] += r["cpu_pct"]
        acc[m]["ram"] += r["ram_gb"]
        acc[m]["parts"] = r["input_partitions"]
        print("   runs (s):", [round(t, 2) for t in r["times_s"]], flush=True)

summary = {"rows": int(N), "shuffle_partitions": 4, "rounds": ROUNDS, "configs": {}}
for m in MASTERS:
    t = acc[m]["times"]
    summary["configs"][m] = {
        "runs_s": [round(x, 3) for x in t],
        "median_s": round(statistics.median(t), 3),
        "min_s": round(min(t), 3),
        "max_s": round(max(t), 3),
        "input_partitions": acc[m]["parts"],
        "mean_system_cpu_pct": round(statistics.mean(acc[m]["cpu"]), 1),
        "mean_ram_used_gb": round(statistics.mean(acc[m]["ram"]), 1),
    }
m1 = summary["configs"]["local[1]"]["median_s"]
m2 = summary["configs"]["local[2]"]["median_s"]
summary["speedup_local2_vs_local1"] = round(m1 / m2, 2)
(ROOT / "reports/lab1/e1_results.json").write_text(
    json.dumps(summary, indent=2), encoding="utf-8")
print(json.dumps(summary, indent=2))

BLUE, INK, INK2, GRID, BASE = "#257de0", "#191919", "#666666", "#e7e7e7", "#c2c2c2"
fig, ax = plt.subplots(figsize=(6.5, 4.8), facecolor="white")
ax.set_facecolor("white")
meds = [summary["configs"][m]["median_s"] for m in MASTERS]
ax.bar(range(2), meds, width=0.5, color=BLUE, edgecolor="white", linewidth=1)
for i, m in enumerate(MASTERS):
    runs = summary["configs"][m]["runs_s"]
    k = len(runs)
    xs = [i + (j - (k - 1) / 2) * 0.03 for j in range(k)]
    ax.scatter(xs, runs, s=18, color=INK2, edgecolor="white", linewidth=0.5, zorder=3)
    ax.text(i, meds[i] * 0.5, "median\n%.2f s" % meds[i],
            ha="center", va="center", color="white", fontsize=11)
ax.set_xticks(range(2))
ax.set_xticklabels(MASTERS)
ax.set_ylabel("Run time (s), lower is better", color=INK2)
ax.set_title("Same workload, %s rows: local[1] vs local[2]\nspeedup = %.2fx (dots = individual runs)"
             % (format(int(N), ","), summary["speedup_local2_vs_local1"]),
             loc="left", fontsize=11, color=INK)
ax.set_ylim(0, max(max(summary["configs"][m]["runs_s"]) for m in MASTERS) * 1.15)
ax.yaxis.grid(True, color=GRID, linewidth=1)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(BASE)
ax.tick_params(colors=INK2, length=0)
fig.tight_layout()
out = ROOT / "reports/lab1/e1_median_time.png"
fig.savefig(out, dpi=150)
print("Saved:", out)
