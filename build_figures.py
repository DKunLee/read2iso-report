"""Redraw the report's six summary figures from the saved confirmation tables."""
import csv
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import PercentFormatter

HERE = Path(__file__).resolve().parent
REPORTS = HERE.parent / "reports"
INK = "#262b29"
RUST = "#934124"
TEAL = "#245e64"
MUTED = "#505d5b"
GRID = "#dfe3de"
PRIMARY = "SeqCoordODE_tier0b_lean"

mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 12, "text.color": INK,
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.bottom": False, "axes.spines.left": False,
    "xtick.major.size": 0, "ytick.major.size": 0, "axes.axisbelow": True,
    "svg.fonttype": "none", "svg.hashsalt": "read2iso-report",
})


def rows(name, **filters):
    with (REPORTS / f"{name}.tsv").open() as f:
        return [row for row in csv.DictReader(f, delimiter="\t")
                if all(row[key] == value for key, value in filters.items())]


def panel(title, subtitle, *, height=4.6, left=.13, right=.95, bottom=.16):
    fig, ax = plt.subplots(figsize=(8.4, height))
    fig.subplots_adjust(left=left, right=right, bottom=bottom, top=1 - 1.30 / height)
    fig.text(.035, 1 - .24 / height, title, fontsize=18, weight="semibold", va="top")
    fig.text(.035, 1 - .67 / height, subtitle, fontsize=12, color=MUTED, va="top")
    return fig, ax


def export(fig, stem):
    path = HERE / "figures" / stem
    fig.savefig(path.with_suffix(".svg"), metadata={"Date": None})
    fig.savefig(path.with_suffix(".png"), dpi=300)
    plt.close(fig)


def simulation():
    records = rows("m10-part1-m5-cell-summary")
    lookup = {(r["cell"], r["method"]): float(r["mean_gene_ae"]) for r in records}
    methods = ["em", "replicate_sharing", "two_stage_replicate_sharing", "spline", "gp"]
    settings = ["base", "low_depth", "high_ambiguity", "h1_corner", "high_noise"]
    values = [[lookup[cell, method] for method in methods] for cell in settings]
    fig, ax = panel("Estimation error across five simulated settings",
                    "Mean absolute error in isoform proportion. Smaller values are better.",
                    left=.27, right=.97, height=4.8, bottom=.07)
    palette = LinearSegmentedColormap.from_list("error", ["#f5f6f2", "#afcdcb", "#245e64"])
    im = ax.imshow(values, cmap=palette, vmin=0, aspect="auto")
    ax.xaxis.tick_top()
    ax.set_xticks(range(5), ["EM", "Replicate\nsharing", "Two-stage", "Spline", "Gaussian\nprocess"])
    ax.set_yticks(range(5), ["Baseline", "Low depth", "High ambiguity", "Low depth +\nhigh ambiguity", "High noise"])
    ax.tick_params(labelsize=11, pad=6)
    for y, row in enumerate(values):
        for x, value in enumerate(row):
            ax.text(x, y, f"{value:.3f}", ha="center", va="center",
                    color="white" if im.norm(value) > .76 else INK)
    for i in range(4):
        ax.axhline(i + .5, color="white", lw=2)
        ax.axvline(i + .5, color="white", lw=2)
    export(fig, "fig01_part1_m5_test_verdicts")


def forecasts():
    models = ["B0", "B1", "A1_no_features", "A2_shuffled_lean", PRIMARY, "B2"]
    labels = ["Day 0 unchanged", "Day 0 denoised", "No sequence features",
              "Shuffled sequences", "Neural ODE", "Direct regression"]
    dev = rows("m9-tier0b-lean-cv", horizon="combined")
    held = rows("m10-part2-layer-a-confirmation", horizon="combined", scope="all_confirmation")
    fig, ax = panel("Forecasting isoform proportions on unseen genes",
                    "Gap closed relative to keeping day 0 unchanged. Higher is better.",
                    height=5.1, left=.28, right=.94, bottom=.09)
    for records, offset, color, label in [
        (dev, -.17, "#9cadac", "Development (3,227 genes)"),
        (held, .17, RUST, "Held out (325 genes)"),
    ]:
        gap = {r["model"]: float(r["gap_closed"])*100 for r in records}
        for i, model in enumerate(models):
            val = gap[model]
            ax.barh(i + offset, val, height=.26, color=color, label=label if i == 0 else None)
            ax.text(val + .55, i + offset, f"{val:.1f}%", va="center", fontsize=10)
    ax.set_yticks(range(len(labels)), labels)
    ax.set_ylim(len(labels)-.5, -.6)
    ax.set_xlim(0, 38)
    ax.set_xticks([0, 10, 20, 30])
    ax.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.grid(axis="x", color=GRID)
    ax.legend(loc="lower right", bbox_to_anchor=(1.03, 1.005), ncol=2, frameon=False,
              fontsize=10, handlelength=1.3, columnspacing=1.1)
    export(fig, "fig02_part2_layera_dev_vs_conf")


def unknown_reads():
    data = {r["horizon"]: r for r in rows("m10-part2-unk-decomposition")}
    fig, ax = panel("What makes up the unknown read share?",
                    "Mean share of all reads, split by the source assigned to unknown reads.",
                    height=3.9, left=.14, right=.96, bottom=.14)
    left = [0., 0., 0.]
    for key, label, color in [("artifact", "Artifact", TEAL), ("isoform", "Isoform", RUST)]:
        values = [100 * float(data[day][f"observed_unk_{key}_mean_share"])
                  for day in ["day0", "day3", "day5"]]
        ax.barh(range(3), values, left=left, height=.56, color=color, label=label)
        for i, val in enumerate(values):
            ax.text(left[i]+val/2, i, f"{val:.1f}%", ha="center", va="center",
                    color="white", fontsize=10)
            left[i] += val
    ax.set_yticks(range(3), ["Day 0", "Day 3", "Day 5"])
    ax.invert_yaxis()
    ax.set_xlim(0, 20)
    ax.set_xticks([0, 5, 10, 15, 20])
    ax.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.grid(axis="x", color=GRID)
    ax.legend(loc="lower right", bbox_to_anchor=(1, 1), ncol=2, frameon=False, fontsize=11)
    export(fig, "fig03_unk_decomposition_and_s3")


def five_day():
    fig, ax = panel("Direct regression leads on each forecast day",
                    "Five-day dataset (GSE245323), 273 held-out genes.",
                    right=.77, height=4.3)
    records = rows("m10-part2-fiveday-confirmation", test="fourday_full")
    for model, label, color, marker in [
        ("B2_4day_tier0b_lean", "Direct regression", TEAL, "s"),
        (PRIMARY, "Neural ODE", RUST, "o"),
    ]:
        points = sorted((float(r["eval_time"]), 100*float(r["gap_closed"])) for r in records
                        if r["model"] == model and r["horizon"] != "combined")
        x, y = zip(*points)
        ax.plot(x, y, marker=marker, color=color, linewidth=2)
        ax.annotate(label, points[-1], xytext=(9, 3 if model != PRIMARY else -4),
                    textcoords="offset points", va="center", color=color, fontsize=11)
    ax.set_xlim(.85, 5.1)
    ax.set_ylim(0, 23)
    ax.set_xticks([1, 2, 3, 5], ["Day 1", "Day 2", "Day 3", "Day 5"])
    ax.set_yticks([0, 5, 10, 15, 20])
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.set_ylabel("Gap closed")
    ax.grid(axis="y", color=GRID)
    export(fig, "fig04_fiveday_gse245323_dynamics")


def long_reads():
    data = {r["stage"]: r for r in rows("m10-part2-layer-b-confirmation", record_type="stage_vs_oarfish")}
    fig, ax = panel("Accounting for partial reads improves agreement",
                    "Absolute difference from truncation-aware Oarfish, in percentage points.",
                    height=4.1, left=.22, right=.95)
    for offset, stage, label, color in [(-.18, "stage2_p1", "Before correction", "#9cadac"),
                                        (.18, "step3a_p1", "With partial-read correction", RUST)]:
        row = data[f"{stage}_vs_oarfish_trunc"]
        values = [100*float(row[k]) for k in ["median_abs_diff", "p95_abs_diff"]]
        bars = ax.barh([offset, 1+offset], values, height=.29, color=color, label=label)
        ax.bar_label(bars, fmt="%.2f", padding=5, fontsize=11)
    ax.set_yticks([0, 1], ["Median", "95th percentile"])
    ax.set_ylim(1.5, -.5)
    ax.set_xlim(0, 32)
    ax.set_xticks([0, 10, 20, 30])
    ax.grid(axis="x", color=GRID)
    ax.legend(loc="lower right", bbox_to_anchor=(1, 1), ncol=2, frameon=False, fontsize=10)
    export(fig, "fig05_layerb_coordination_truncation")


def switches():
    fig, ax = panel("How reliably are isoform switches detected?",
                    "Five switch thresholds, pooled across simulated test settings.",
                    height=4.7, left=.14, right=.90, bottom=.19)
    for method, label, color, marker in [("replicate_sharing", "Replicate sharing", RUST, "o"),
                                         ("em", "EM", TEAL, "s")]:
        records = rows("m10-part1-m5-diagnostics", section="pr_curve", cell="pooled", method=method)
        points = sorted((float(r["delta"]), 100*float(r["recall"]), 100*float(r["precision"]))
                        for r in records)
        _, x, y = zip(*points)
        ax.plot(x, y, color=color, marker=marker, linewidth=2, label=label)
    ax.set_xlim(60, 86)
    ax.set_ylim(36, 60)
    ax.set_xticks([60, 65, 70, 75, 80, 85])
    ax.set_yticks([40, 45, 50, 55, 60])
    ax.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.set_xlabel("Recall (true switches detected)", labelpad=7)
    ax.set_ylabel("Precision (detections that are true)", fontsize=11)
    ax.legend(frameon=False, loc="upper right", fontsize=11)
    ax.grid(color=GRID)
    export(fig, "fig06_part1_pr_and_diagnostics")


if __name__ == "__main__":
    simulation()
    forecasts()
    unknown_reads()
    five_day()
    long_reads()
    switches()
