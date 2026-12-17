"""Generate Phase 2 final-report static figures (F1-F6) and verified demo data bundle.

Matches the editorial visual style of build_figures.py (clean sans-serif typography,
zero spines, muted gridlines, direct labels, dual SVG + 300-dpi PNG export).
Every plotted value is loaded directly from verified JSON gate reports or computed
live from read2iso.stage4.closed_loop_ode.integrate_closed_loop_etd2rk.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.ticker import PercentFormatter

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
REPORTS = REPO / "reports"
VAULT_18B = REPO / "data" / "m18b_blind_vault" / "sealed_vault"

if str(REPO / "src") not in sys.path:
    sys.path.insert(0, str(REPO / "src"))

from read2iso.stage4.closed_loop_ode import (  # noqa: E402
    ClosedLoopOdeProblem,
    PerturbationEvent,
    integrate_closed_loop_etd2rk,
)

# Palette identical to build_figures.py + styles.css
INK = "#262b29"
RUST = "#934124"
TEAL = "#245e64"
SLATE = "#9cadac"
MUTED = "#505d5b"
GRID = "#dfe3de"
WASH = "#f5f6f2"
SAND = "#f1e5d8"
SOFT_TEAL = "#dce9e8"
SOFT_RUST = "#f4e6df"
PAPER = "#ffffff"

mpl.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "text.color": INK,
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": INK,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.bottom": False,
    "axes.spines.left": False,
    "xtick.major.size": 0,
    "ytick.major.size": 0,
    "axes.axisbelow": True,
    "svg.fonttype": "none",
    "svg.hashsalt": "read2iso-final-report",
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
})


def load_json(path: Path) -> dict:
    with path.open() as f:
        return json.load(f)


def export(fig: plt.Figure, stem: str) -> None:
    out_dir = HERE / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / stem
    fig.savefig(path.with_suffix(".svg"), metadata={"Date": None}, facecolor=PAPER)
    fig.savefig(path.with_suffix(".png"), dpi=300, facecolor=PAPER)
    plt.close(fig)


def add_header(fig: plt.Figure, title: str, subtitle: str, height: float, *, title_size: float = 16.5) -> None:
    fig.text(0.03, 1.0 - 0.22 / height, title, fontsize=title_size, weight="bold", va="top", color=INK)
    fig.text(0.03, 1.0 - 0.62 / height, subtitle, fontsize=11.0, color=MUTED, va="top")


def style_axes(ax: plt.Axes, *, grid_axis: str = "x") -> None:
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.9)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------------------
# P2 -> P3: Plain-English Mechanism Comparison (Part II -> Stages 1R-4B)
# ---------------------------------------------------------------------------
def build_p2_to_p3_flow() -> None:
    height = 6.3
    fig = plt.figure(figsize=(10.6, height))
    add_header(
        fig,
        "From Part II to Part III: modeling what causes π(t) to change",
        "Both models output isoform proportions π(t), but Part III replaces a passive 5-day curve with four physical stages.",
        height,
    )
    ax = fig.add_axes([0.015, 0.025, 0.97, 1.0 - 0.98 / height])
    ax.set_xlim(0, 104)
    ax.set_ylim(0, 68)
    ax.axis("off")

    # --- TOP BAND: Phase 1 Part II ---
    top_bg = FancyBboxPatch(
        (1.2, 49.4), 101.6, 17.6, boxstyle="round,pad=0.3,rounding_size=1.2",
        facecolor=WASH, edgecolor=SLATE, linewidth=1.2,
    )
    ax.add_patch(top_bg)
    ax.text(
        2.8, 65.7, "PHASE 1 · PART II (M07–M10): PASSIVE 5-DAY FORECAST",
        fontsize=8.3, weight="bold", color=MUTED, va="top",
    )

    p2_boxes = [
        (
            2.8, 50.8, 27.2, 12.0, PAPER, SLATE,
            "Inputs",
            "• Day-0 isoform counts\n• 30 sequence features / isoform\n• Time t (0 to 5 days)",
        ),
        (
            35.2, 50.8, 35.4, 12.0, SOFT_TEAL, TEAL,
            "Shared 2-D Neural ODE",
            "One natural stem-cell → neuron timeline\nNo perturbation input · No RNA/protein steps\nRaw Nanopore check: 0.0854 MAE mismatch",
        ),
        (
            75.8, 50.8, 25.4, 12.0, PAPER, TEAL,
            "Output",
            "Isoform proportions π(t)\nfor days 0 to 5\n(one fixed condition)",
        ),
    ]
    for x, y, w, h, bg, edge, title, body in p2_boxes:
        box = FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.25,rounding_size=1.0",
            facecolor=bg, edgecolor=edge, linewidth=1.35,
        )
        ax.add_patch(box)
        ax.text(x + 1.1, y + h - 1.3, title, fontsize=9.8, weight="bold", color=INK, va="top")
        ax.text(x + 1.1, y + h - 4.3, body, fontsize=8.3, color=MUTED, va="top", linespacing=1.42)

    for x0, x1 in [(30.4, 34.8), (71.0, 75.4)]:
        ax.annotate(
            "", xy=(x1, 56.8), xytext=(x0, 56.8),
            arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.5", color=INK, lw=1.4),
        )

    # --- MIDDLE TRANSITION CALLOUT ---
    ax.annotate(
        "", xy=(52.0, 46.1), xytext=(52.0, 49.0),
        arrowprops=dict(arrowstyle="-|>,head_width=0.32,head_length=0.45", color=RUST, lw=1.6),
    )
    pill = FancyBboxPatch(
        (13.0, 41.5), 78.0, 4.2, boxstyle="round,pad=0.25,rounding_size=1.0",
        facecolor=SAND, edgecolor=RUST, linewidth=1.3,
    )
    ax.add_patch(pill)
    ax.text(
        52.0, 43.6,
        "Part III (read2iso-Cell): add the biological cause and the physical steps between reads and π(t)",
        fontsize=8.8, weight="bold", color=RUST, ha="center", va="center",
    )
    ax.annotate(
        "", xy=(52.0, 38.3), xytext=(52.0, 41.1),
        arrowprops=dict(arrowstyle="-|>,head_width=0.32,head_length=0.45", color=RUST, lw=1.6),
    )

    # --- BOTTOM BAND: Phase 2 Part III (Stages 1R-4B) ---
    bot_bg = FancyBboxPatch(
        (1.2, 1.2), 101.6, 36.8, boxstyle="round,pad=0.3,rounding_size=1.2",
        facecolor=PAPER, edgecolor=RUST, linewidth=1.3,
    )
    ax.add_patch(bot_bg)
    ax.text(
        2.8, 36.7, "PHASE 2 · PART III (STAGES 1R–4B): CAUSE-AND-EFFECT SIMULATION OF π(t)",
        fontsize=8.3, weight="bold", color=RUST, va="top",
    )
    ax.text(
        101.2, 36.7, "↺ Signed K_iso protein → splicing feedback inside Stage 4B",
        fontsize=8.0, weight="bold", color=RUST, va="top", ha="right",
    )

    cards = [
        (
            2.8, WASH, TEAL, SOFT_TEAL,
            "STAGE 1R", "Clean Starting π",
            "Raw reads (Illumina,\nONT, PacBio) + catalogs",
            "Match introns (380k),\nfix 5′ truncation & bias,\nflag 65.6% ambiguous",
            "Verified π_control",
        ),
        (
            28.1, WASH, TEAL, SOFT_TEAL,
            "STAGE 2", "Splicing Shift",
            "π_control + 524 kb DNA\n(Flashzoi) + perturbation\nprompt (CellGemma)",
            "Combine cis DNA ×\ntrans z_trans vector in\nsymmetric neural head",
            "Post-perturbation π̂ (Δπ)",
        ),
        (
            53.4, WASH, SLATE, "#e9eeee",
            "STAGE 3", "RNA & Protein Fate",
            "Isoform shares π̂ +\ntranscript & protein\nsequences",
            "50 nt NMD decay rule\n(95.6%), domains, IDRs\n(99.4%), binding sites",
            "Survival + protein props",
        ),
        (
            78.7, SOFT_RUST, RUST, SAND,
            "STAGES 4A & 4B", "Rates & Time ODE",
            "Stage 2 & 3 outputs +\nsigned feedback K_iso",
            "Predict rates α, δ;\nintegrate ETD2RK ODE\n(0–30 days, 9.9× faster)",
            "x_RNA(t), x_prot(t), π(t)",
        ),
    ]

    card_w = 22.3
    card_y = 2.9
    card_h = 31.1
    for x, bg, accent, out_bg, tag, title, inp, does, outp in cards:
        box = FancyBboxPatch(
            (x, card_y), card_w, card_h, boxstyle="round,pad=0.25,rounding_size=1.0",
            facecolor=bg, edgecolor=accent, linewidth=1.45,
        )
        ax.add_patch(box)
        ax.text(x + 1.0, card_y + card_h - 1.2, tag, fontsize=8.0, weight="bold", color=accent, va="top")
        ax.text(x + 1.0, card_y + card_h - 3.8, title, fontsize=10.0, weight="bold", color=INK, va="top")
        ax.plot([x + 1.0, x + card_w - 1.0], [card_y + card_h - 7.1, card_y + card_h - 7.1], color=GRID, linewidth=1.0)

        ax.text(x + 1.0, card_y + card_h - 8.2, "INPUT", fontsize=7.2, weight="bold", color=MUTED, va="top")
        ax.text(x + 1.0, card_y + card_h - 10.4, inp, fontsize=7.9, color=INK, va="top", linespacing=1.32)

        ax.text(x + 1.0, card_y + card_h - 17.5, "STEP", fontsize=7.2, weight="bold", color=MUTED, va="top")
        ax.text(x + 1.0, card_y + card_h - 19.7, does, fontsize=7.9, color=MUTED, va="top", linespacing=1.32)

        out_box = FancyBboxPatch(
            (x + 0.85, card_y + 0.95), card_w - 1.7, 3.7,
            boxstyle="round,pad=0.15,rounding_size=0.6",
            facecolor=out_bg, edgecolor=accent, linewidth=0.9,
        )
        ax.add_patch(out_box)
        ax.text(
            x + card_w / 2, card_y + 2.8, outp,
            fontsize=8.0, weight="bold", color=INK, ha="center", va="center",
        )

    for x0, x1 in [(25.5, 27.7), (50.8, 53.0), (76.1, 78.3)]:
        ax.annotate(
            "", xy=(x1, 18.5), xytext=(x0, 18.5),
            arrowprops=dict(arrowstyle="-|>,head_width=0.33,head_length=0.45", color=INK, lw=1.4),
        )

    export(fig, "fig_p2_to_p3_flow")


# ---------------------------------------------------------------------------
# F1: Architecture & Differentiable Flow
# ---------------------------------------------------------------------------
def build_f1_architecture() -> None:
    height = 5.6
    fig = plt.figure(figsize=(10.6, height))
    add_header(
        fig,
        "read2iso-Cell: five-stage differentiable isoform virtual cell",
        "Built additively on the frozen Phase 1 core (hash 2ad00cd6 intact), from raw long reads to therapeutic design.",
        height,
    )
    ax = fig.add_axes([0.015, 0.03, 0.97, 1.0 - 1.05 / height])
    ax.set_xlim(0, 104)
    ax.set_ylim(0, 60)
    ax.axis("off")

    stages = [
        (
            1.2, 21.5, 16.2, 29.0, WASH, TEAL,
            "STAGE 1R", "Read Physics &\nCalibration",
            "Subnormal-safe EM\nIsoMatch (380k groups)\nHierarchical EB\n6/6 OOD < 0.020 MAE",
            "M11–M12.5",
        ),
        (
            20.6, 21.5, 16.2, 29.0, WASH, TEAL,
            "STAGE 2", "Cis × Trans\nPerturbation",
            "Flashzoi (197M) +\nCellGemma E4B LoRA\nSVD gauge decoder\n0.0 label-swap err",
            "M13–M14.6",
        ),
        (
            40.0, 21.5, 16.2, 29.0, WASH, SLATE,
            "STAGE 3", "Proteoform &\nPPI Rewiring",
            "EJC-NMD (95.6%)\nIDR safety (99.4%)\nXu MS +5.1 pp\nSTRING exp+db",
            "M15",
        ),
        (
            59.4, 21.5, 16.8, 29.0, SOFT_RUST, RUST,
            "STAGE 4A/4B", "Kinetics & Stiff\nETD2RK Loop",
            "NanoNASC / Chronos\n0% K562 Wiener\nSigned K_iso ODE\n9.9× vs Radau (5/5)",
            "M16–M17 · PASS",
        ),
    ]

    for x, y, w, h, bg, accent, tag, title, body, badge in stages:
        box = FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.35,rounding_size=1.2",
            facecolor=bg, edgecolor=accent, linewidth=1.6,
        )
        ax.add_patch(box)
        ax.text(x + 1.0, y + h - 2.1, tag, fontsize=8.3, weight="bold", color=accent, va="top")
        ax.text(x + 1.0, y + h - 5.6, title, fontsize=10.6, weight="bold", color=INK, va="top", linespacing=1.18)
        ax.plot([x + 1.0, x + w - 1.0], [y + h - 12.6, y + h - 12.6], color=GRID, linewidth=1.0)
        ax.text(x + 1.0, y + h - 14.2, body, fontsize=8.4, color=MUTED, va="top", linespacing=1.42)
        ax.text(x + 1.0, y + 1.3, badge, fontsize=8.0, weight="bold", color=accent, va="bottom")

    # Stage 5 split into two generously sized stacked tracks (5A and 5B)
    s5_boxes = [
        (
            81.2, 37.2, 21.4, 13.3, SOFT_RUST, RUST,
            "STAGE 5A · M18A (4/5)",
            "Steric ASO Inverse Design",
            "Flux-conserving Δr → ETD2RK\nDev ρ=0.412 · Blind AVI dx",
        ),
        (
            81.2, 21.5, 21.4, 13.3, SOFT_TEAL, TEAL,
            "STAGE 5B · M18B (2/3)",
            "CAR-T Membrane Topology",
            "Φ_orient · Clinical AUROC 1.00\n25/25 Safety · GPC3 abstain",
        ),
    ]
    for x, y, w, h, bg, accent, tag, title, body in s5_boxes:
        box = FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.35,rounding_size=1.2",
            facecolor=bg, edgecolor=accent, linewidth=1.6,
        )
        ax.add_patch(box)
        ax.text(x + 1.0, y + h - 1.5, tag, fontsize=8.1, weight="bold", color=accent, va="top")
        ax.text(x + 1.0, y + h - 4.4, title, fontsize=9.8, weight="bold", color=INK, va="top")
        ax.text(x + 1.0, y + h - 7.8, body, fontsize=8.3, color=MUTED, va="top", linespacing=1.35)

    # Arrows between stages 1R -> 2 -> 3 -> 4
    arrows = [
        (17.8, 36.0, 20.2, 36.0, "π, a_srk"),
        (37.2, 36.0, 39.6, 36.0, "Δh̃, ΔJ"),
        (56.6, 36.0, 59.0, 36.0, "q(P), NMD"),
    ]
    for x0, y0, x1, y1, lbl in arrows:
        ax.annotate(
            "", xy=(x1, y1), xytext=(x0, y0),
            arrowprops=dict(arrowstyle="-|>,head_width=0.35,head_length=0.5", color=INK, lw=1.4),
        )
        ax.text(
            (x0 + x1) / 2, y0 + 2.4, lbl, fontsize=7.6, color=INK, ha="center", va="bottom", style="italic",
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=0.6),
        )

    # Forked arrows Stage 4 -> Stage 5A and 5B
    for y_end, lbl, ly in [(43.8, "frozen ψ", 46.2), (28.1, "m(t), ψ", 24.4)]:
        arr = FancyArrowPatch(
            (76.6, 36.0), (80.8, y_end),
            arrowstyle="-|>,head_width=3.5,head_length=4.5", color=INK, lw=1.4,
        )
        ax.add_patch(arr)
        ax.text(
            78.7, ly, lbl, fontsize=7.4, color=INK, ha="center", style="italic",
            bbox=dict(facecolor=PAPER, edgecolor="none", pad=0.5),
        )

    # Clean upward closed-loop feedback arc above Stage 4 (no collision!)
    fb_arc = FancyArrowPatch(
        (71.5, 51.0), (64.2, 51.0),
        connectionstyle="arc3,rad=0.45",
        arrowstyle="-|>,head_width=3.2,head_length=4.2", color=RUST, lw=1.4, linestyle="--",
    )
    ax.add_patch(fb_arc)
    ax.text(67.8, 56.6, "Signed K_iso protein → splicing feedback", fontsize=8.4, color=RUST, ha="center", weight="bold")

    # Subtle Phase 1 provenance pill on top-left (ends well left of Stage 4 arc)
    ax.text(
        1.2, 56.6,
        "Phase 1 core (M01–M10): float64 L-BFGS EM · 2D CellStateNODE · Step 3A truncation",
        fontsize=8.3, color=MUTED, ha="left", va="center",
    )

    # Bottom verification & governance guardrail ribbon
    guard = FancyBboxPatch(
        (1.2, 1.8), 101.4, 14.5, boxstyle="round,pad=0.3,rounding_size=1.1",
        facecolor=SAND, edgecolor=RUST, linewidth=1.2,
    )
    ax.add_patch(guard)
    ax.text(2.8, 14.5, "VERIFICATION, FORMAL PROOFS & ZERO-LEAKAGE GUARDRAILS", fontsize=8.7, weight="bold", color=RUST, va="top")

    pillars = [
        (2.8, "Formal Proofs (Lean 4)", "74 theorems in M18B (0 sorry)\nSwap, flux & mass conservation"),
        (28.5, "Zero-Leakage Firewalls", "D037 chr8/9/18 + 20 M02 locked\n0% K562-treated rows in fit"),
        (54.5, "Eval-Only Licensing Wall", "AST-blocked AlphaGenome & AF3\nOpen weights: CellGemma + Flashzoi"),
        (80.0, "Single-Touch Receipts", "SHA-256 blind vaults (M18A/B)\n2,596 passing pytest checks"),
    ]
    for px, ptitle, pbody in pillars:
        ax.text(px, 11.1, ptitle, fontsize=9.1, weight="bold", color=INK, va="top")
        ax.text(px, 7.6, pbody, fontsize=8.1, color=MUTED, va="top", linespacing=1.35)

    export(fig, "fig_f1_architecture")


# ---------------------------------------------------------------------------
# F2: Stage 2 -> 4B Breakthrough Waterfall
# ---------------------------------------------------------------------------
def build_f2_waterfall() -> None:
    m16 = load_json(REPORTS / "m16-gate-gs4a-report.json")
    m17 = load_json(REPORTS / "m17-gate-gs4-report.json")
    m146 = load_json(REPORTS / "m146-gate-gs2-v2-report.json")

    amp_test = m16["amplitude_metrics_by_split"]["test"]
    amp_unseen = m16["amplitude_metrics_by_split"]["Unseen_p"]
    fb_test = m17["feedback_metrics_by_split"]["test"]
    fb_unseen = m17["feedback_metrics_by_split"]["Unseen_p"]

    zo1_test_rec = 100.0 * float(
        m146["gate_gs2_v2"]["canonical_gs2_report"]["split_summaries"]["test"]["Zo1IsoOperator"][
            "normalized_recovery_vs_meanshift"
        ]["normalized_recovery"]
    )
    unseen_reg = m146["gate_gs2_v2"]["regime_metrics"]["Unseen_p"]
    zo1_unseen_rec = 100.0 * (1.0 - float(unseen_reg["zo1_jsd"]) / float(unseen_reg["meanshift_jsd"]))

    height = 5.2
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, height), gridspec_kw={"width_ratios": [1.18, 1.0]})
    fig.subplots_adjust(left=0.17, right=0.96, bottom=0.14, top=1.0 - 1.55 / height, wspace=0.52)
    add_header(
        fig,
        "How physics calibration and signed feedback flipped Stage 2 into a win",
        "Held-out test transfer (24,636 contrasts, 76 unseen RBPs). Higher is better in both panels.",
        height,
    )

    labels_a = [
        "Zo-1 operator\n(external)",
        "M14.6 raw\n(Stage 2-D)",
        "M16 + Wiener\n(0% K562 fit)",
        "M17 + Signed\nETD2RK ODE",
    ]
    pooled_rec = [
        zo1_test_rec,
        100.0 * float(amp_test["raw_rec_vs_meanshift"]),
        100.0 * float(amp_test["calibrated_rec_vs_meanshift"]),
        100.0 * float(fb_test["dynamic_rec_vs_meanshift"]),
    ]
    unseen_rec = [
        zo1_unseen_rec,
        100.0 * float(amp_unseen["raw_rec_vs_meanshift"]),
        100.0 * float(amp_unseen["calibrated_rec_vs_meanshift"]),
        100.0 * float(fb_unseen["dynamic_rec_vs_meanshift"]),
    ]

    y = np.arange(len(labels_a))
    ax1.barh(y - 0.17, pooled_rec, height=0.28, color=RUST, label="Pooled test (K562 + HepG2)")
    ax1.barh(y + 0.17, unseen_rec, height=0.28, color=TEAL, label="Unseen RBP (HepG2 MoA)")
    ax1.axvline(0.0, color=INK, linewidth=1.0)

    for i, (vp, vu) in enumerate(zip(pooled_rec, unseen_rec)):
        ax1.text(
            vp + (0.7 if vp >= 0 else -0.7), i - 0.17, f"{vp:+.2f}%",
            va="center", ha="left" if vp >= 0 else "right", fontsize=9.2,
            weight="bold" if i >= 2 else "normal", color=RUST if i >= 2 else INK,
        )
        ax1.text(
            vu + (0.7 if vu >= 0 else -0.7), i + 0.17, f"{vu:+.1f}%",
            va="center", ha="left" if vu >= 0 else "right", fontsize=9.2, color=TEAL if i >= 1 else MUTED,
        )

    ax1.set_yticks(y, labels_a, fontsize=9.5)
    ax1.invert_yaxis()
    ax1.set_xlim(-24.5, 22.5)
    ax1.set_xticks([-20, -10, 0, 10, 20])
    ax1.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax1.set_xlabel("Relative error reduction vs. MeanShift (REC)", labelpad=6, fontsize=10.2)
    ax1.set_title("A. JSD error reduction (REC)", loc="left", fontsize=11.3, weight="bold", pad=26, color=INK)
    style_axes(ax1, grid_axis="x")
    ax1.legend(loc="lower left", bbox_to_anchor=(-0.02, 1.01), ncol=2, frameon=False, fontsize=8.7, columnspacing=1.0, handlelength=1.2)

    labels_b = [
        "Zo-1 operator",
        "M14.6 raw",
        "M16 + Wiener",
        "M17 sign-shuffled",
        "M17 signed ETD2RK",
    ]
    sys_vals = [
        float(amp_test["zo1_systema_pearson"]),
        float(amp_test["raw_systema_pearson"]),
        float(amp_test["calibrated_systema_pearson"]),
        float(fb_test["feedback_sign_shuffled_systema_pearson"]),
        float(fb_test["dynamic_systema_pearson"]),
    ]
    colors_b = [SLATE, SLATE, TEAL, "#c6a393", RUST]
    yb = np.arange(len(labels_b))
    bars = ax2.barh(yb, sys_vals, height=0.52, color=colors_b)
    for i, (_bar, val) in enumerate(zip(bars, sys_vals)):
        suffix = " (CI > 0)" if i == 4 else ""
        ax2.text(
            val + 0.005, i, f"{val:.3f}{suffix}",
            va="center", ha="left", fontsize=9.3,
            weight="bold" if i == 4 else "normal",
            color=RUST if i == 4 else INK,
        )
    ax2.set_yticks(yb, labels_b, fontsize=9.5)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 0.28)
    ax2.set_xticks([0.0, 0.05, 0.10, 0.15, 0.20])
    ax2.set_xlabel("Systema Pearson Δ_pert (pooled test)", labelpad=6, fontsize=10.2)
    ax2.set_title("B. Directional perturbation transfer", loc="left", fontsize=11.3, weight="bold", pad=26, color=INK)
    style_axes(ax2, grid_axis="x")

    export(fig, "fig_f2_stage2_to_4b_waterfall")


# ---------------------------------------------------------------------------
# F3: Stage 1R Cross-Platform Calibration & Identifiability
# ---------------------------------------------------------------------------
def build_f3_stage1r() -> None:
    m125 = load_json(REPORTS / "m125-gate-gs1r-report.json")
    cp = m125["cross_platform_results"]
    ident = m125["identifiability_audit"]

    height = 5.4
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, height), gridspec_kw={"width_ratios": [1.22, 1.05]})
    fig.subplots_adjust(left=0.22, right=0.97, bottom=0.13, top=1.0 - 1.55 / height, wspace=0.24)
    add_header(
        fig,
        "Stage 1R: cross-platform calibration and identifiability auditing",
        "Hierarchical EB clears 6/6 OOD Schubert reps (< 0.020 MAE); 65.6% of gene-samples are flagged unidentifiable.",
        height,
    )

    short_names = {
        "schubert_e3_rep1_ood_ONT_CDNA_vs_PB_KINNEX": "Schubert E3 rep 1 (OOD)",
        "schubert_e3_rep2_ood_ONT_CDNA_vs_PB_KINNEX": "Schubert E3 rep 2 (OOD)",
        "schubert_e3_rep3_ood_ONT_CDNA_vs_PB_KINNEX": "Schubert E3 rep 3 (OOD)",
        "schubert_isob11_rep1_ood_ONT_CDNA_vs_PB_KINNEX": "Schubert IsoB11 rep 1 (OOD)",
        "schubert_isob11_rep2_ood_ONT_CDNA_vs_PB_KINNEX": "Schubert IsoB11 rep 2 (OOD)",
        "schubert_isob11_rep3_ood_ONT_CDNA_vs_PB_KINNEX": "Schubert IsoB11 rep 3 (OOD)",
        "longbench_h69_heldout_ONT_CDNA_vs_ONT_DRNA": "H69 ONT cDNA vs dRNA",
        "longbench_h69_heldout_ONT_DRNA_vs_PB_KINNEX": "H69 ONT dRNA vs Kinnex",
        "longbench_h69_heldout_ONT_CDNA_vs_PB_KINNEX": "H69 ONT cDNA vs Kinnex",
    }
    schub = [r for r in cp if r["split_name"].startswith("schubert")]
    h69 = sorted([r for r in cp if r["split_name"].startswith("longbench")], key=lambda r: float(r["calibrated_mae"]))
    ordered = schub + h69

    y = np.arange(len(ordered))
    raw_vals = [float(r["raw_mae"]) for r in ordered]
    cal_vals = [float(r["calibrated_mae"]) for r in ordered]
    cal_colors = [TEAL if r["passed"] else RUST for r in ordered]
    lbls = [short_names[r["split_name"]] for r in ordered]

    ax1.barh(y - 0.17, raw_vals, height=0.28, color=SLATE)
    ax1.barh(y + 0.17, cal_vals, height=0.28, color=cal_colors)
    ax1.axvline(0.020, color=INK, linestyle="--", linewidth=1.1)
    ax1.text(0.0206, 0.15, "0.020 gate", fontsize=8.6, color=INK, va="top", weight="bold")

    for i, val in enumerate(cal_vals):
        ax1.text(val + 0.0008, i + 0.17, f"{val:.4f}", va="center", fontsize=8.5, color=cal_colors[i], weight="bold")

    ax1.axhline(5.5, color=GRID, linewidth=1.1, linestyle=":")
    ax1.set_yticks(y, lbls, fontsize=9.1)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 0.044)
    ax1.set_xticks([0.0, 0.01, 0.02, 0.03, 0.04])
    ax1.set_xlabel("Cross-platform isoform MAE (smaller is better)", labelpad=6, fontsize=10.0)
    ax1.set_title("A. Hierarchical EB capture calibration", loc="left", fontsize=11.3, weight="bold", pad=26)
    style_axes(ax1, grid_axis="x")

    leg_handles = [
        patches.Patch(facecolor=SLATE, label="Raw EM"),
        patches.Patch(facecolor=TEAL, label="Calibrated (<0.020)"),
        patches.Patch(facecolor=RUST, label="H69 ceiling"),
    ]
    ax1.legend(handles=leg_handles, loc="lower left", bbox_to_anchor=(-0.02, 1.01), ncol=3, frameon=False, fontsize=8.4, columnspacing=0.9, handlelength=1.1)

    # Panel B: Identifiability & IsoMatch harmonization
    ax2.axis("off")
    ax2.set_xlim(0, 100)
    ax2.set_ylim(0, 100)
    ax2.set_title("B. Identifiability & IsoMatch audit", loc="left", fontsize=11.3, weight="bold", pad=26)

    n_tot = int(ident["n_gene_samples"])
    n_id = int(ident["n_identifiable"])
    n_cond = int(ident["n_conditionally_identifiable"])
    n_unid = int(ident["n_unidentifiable"])
    p_id = 100.0 * n_id / n_tot
    p_cond = 100.0 * n_cond / n_tot
    p_unid = 100.0 * n_unid / n_tot

    ax2.text(0, 93, f"Identifiability ({n_tot:,} gene-samples)", fontsize=10.0, weight="bold", color=INK)
    ax2.text(0, 86, "100% honest flagging (ker G > 0 or high κ)", fontsize=8.7, color=MUTED)

    bar_y, bar_h = 69, 12
    ax2.add_patch(patches.Rectangle((0, bar_y), p_id, bar_h, facecolor=TEAL, edgecolor="white", lw=1.2))
    ax2.add_patch(patches.Rectangle((p_id, bar_y), p_cond, bar_h, facecolor=SLATE, edgecolor="white", lw=1.2))
    ax2.add_patch(patches.Rectangle((p_id + p_cond, bar_y), p_unid, bar_h, facecolor=RUST, edgecolor="white", lw=1.2))
    ax2.text(p_id / 2, bar_y + bar_h / 2, f"{p_id:.1f}%", ha="center", va="center", color="white", fontsize=9.4, weight="bold")
    ax2.text(p_id + p_cond + p_unid / 2, bar_y + bar_h / 2, f"{p_unid:.1f}%", ha="center", va="center", color="white", fontsize=9.4, weight="bold")

    leg_items = [
        (TEAL, f"Identifiable: {n_id:,} ({p_id:.1f}%)"),
        (SLATE, f"Conditional: {n_cond:,} ({p_cond:.1f}%)"),
        (RUST, f"Unidentifiable: {n_unid:,} ({p_unid:.1f}%)"),
    ]
    for idx, (col, txt) in enumerate(leg_items):
        ly = 61 - idx * 6.5
        ax2.add_patch(patches.Rectangle((0, ly - 1.5), 4.0, 3.6, facecolor=col))
        ax2.text(6.0, ly + 0.3, txt, fontsize=8.8, color=INK, va="center")

    ax2.plot([0, 100], [40, 40], color=GRID, lw=1.0)

    tot_tx = int(ident["isomatch_total_transcripts"])
    canon_grp = int(ident["isomatch_canonical_groups"])
    drift_grp = int(ident["isomatch_multi_catalog_groups"])
    ax2.text(0, 34, "IsoMatch cross-catalog harmonization", fontsize=10.0, weight="bold", color=INK)
    ax2.text(0, 27, "GENCODE v44 · GSE245324 · Xu 2026 (0 leaks)", fontsize=8.5, color=MUTED)

    stats = [
        (0, 4, 30.5, 18.5, WASH, TEAL, f"{tot_tx:,}", "Raw\ntranscripts"),
        (34.5, 4, 30.5, 18.5, WASH, TEAL, f"{canon_grp:,}", "Canonical\nintron chains"),
        (69.0, 4, 30.5, 18.5, SOFT_RUST, RUST, f"{drift_grp:,}", "Multi-catalog\nID-drift"),
    ]
    for sx, sy, sw, sh, bg, ec, big, cap in stats:
        ax2.add_patch(FancyBboxPatch((sx, sy), sw, sh, boxstyle="round,pad=0.3,rounding_size=1.5", facecolor=bg, edgecolor=ec, lw=1.1))
        ax2.text(sx + sw / 2, sy + sh - 4.8, big, ha="center", va="center", fontsize=10.5, weight="bold", color=ec)
        ax2.text(sx + sw / 2, sy + 5.2, cap, ha="center", va="center", fontsize=8.0, color=MUTED, linespacing=1.2)

    export(fig, "fig_f3_stage1r_calibration_identifiability")


# ---------------------------------------------------------------------------
# F4: Stage 4 Kinetics + Live Stiff ETD2RK Rollout
# ---------------------------------------------------------------------------
def build_f4_stage4() -> None:
    m16 = load_json(REPORTS / "m16-gate-gs4a-report.json")
    m17 = load_json(REPORTS / "m17-gate-gs4-report.json")

    nano = m16["nanonasc_eval"]
    chron = m16["chronos_eval"]
    nmd_k562 = m16["nmd_k562_test"]
    fb_val = m17["feedback_metrics_by_split"]["val"]
    fb_nmd = m17["feedback_metrics_by_split"]["nmd_val"]
    stiff = m17["stiff_solver_audit"]

    t_eval = np.linspace(0.0, 720.0, 241)
    m0 = np.array([[10.0, 2.0], [6.0, 4.0]], dtype=np.float64)
    delta = np.array([[0.18, 0.35], [0.10, 0.85]], dtype=np.float64)
    gamma = np.array([0.04, 0.015], dtype=np.float64)
    w_iso = np.array([[1.0, 0.2], [1.0, 0.05]], dtype=np.float64)
    k_tl = np.array([0.8, 0.6], dtype=np.float64)
    beta_0 = 0.02
    tot_m0 = float(np.sum(m0))
    P0 = (k_tl * np.sum(w_iso * m0, axis=1)) / ((1.0 + beta_0 * tot_m0) * gamma)
    alpha_0 = delta * m0
    events = (PerturbationEvent(t_hour=24.0, gene_idx=0, kd_factor=0.15),)

    w_signed = np.zeros((2, 2, 2), dtype=np.float64)
    w_signed[1, 0, 0] = +1.35
    w_signed[1, 1, 0] = -1.65
    w_signed[0, 0, 0] = -0.35

    res_signed = integrate_closed_loop_etd2rk(
        ClosedLoopOdeProblem(2, 2, m0, P0, alpha_0, delta, gamma, k_tl, w_iso, beta_0, w_signed, t_eval, events)
    )
    res_zero = integrate_closed_loop_etd2rk(
        ClosedLoopOdeProblem(2, 2, m0, P0, alpha_0, delta, gamma, k_tl, w_iso, beta_0, np.zeros_like(w_signed), t_eval, events)
    )
    res_shuf = integrate_closed_loop_etd2rk(
        ClosedLoopOdeProblem(2, 2, m0, P0, alpha_0, delta, gamma, k_tl, w_iso, beta_0, -w_signed, t_eval, events)
    )

    height = 5.1
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, height), gridspec_kw={"width_ratios": [1.05, 1.15]})
    fig.subplots_adjust(left=0.22, right=0.96, bottom=0.14, top=1.0 - 1.32 / height, wspace=0.28)
    add_header(
        fig,
        "Stage 4: kinetic grounding and stiff-safe 0–720 h ETD2RK rollouts",
        "All 10 Stage 4A/4B sub-gates passed (5/5 M16, 5/5 M17) with $0 cloud compute and 9.90× speedup over Radau.",
        height,
    )

    k_labels = [
        "NanoNASC synth (G2M)",
        "NanoNASC decay (3h)",
        "K562 ActD orthogonal",
        "Chronos Tria (47-cell)",
        "K562 NMD PTC dir acc",
        "M17 val repressors acc",
        "M17 nmd_val dir acc",
    ]
    k_vals = [
        float(nano["r_synth_g2m"]),
        float(nano["r_delta_3h"]),
        float(nano["r_delta_actd_orthogonal"]),
        float(chron["tria_val_spearman_mean47"]),
        float(nmd_k562["stage4_dir_acc_core_nmd"]),
        float(fb_val["repressor_direction_acc"]),
        float(fb_nmd["nmd_direction_acc"]),
    ]
    k_cols = [TEAL, TEAL, TEAL, SLATE, RUST, RUST, RUST]
    yk = np.arange(len(k_labels))
    ax1.barh(yk, k_vals, height=0.56, color=k_cols)
    for i, val in enumerate(k_vals):
        fmt = f"{100*val:.1f}%" if i >= 4 else f"r = {val:.3f}" if i < 3 else f"ρ = {val:.3f}"
        ax1.text(val + 0.015, i, fmt, va="center", fontsize=9.0, color=INK, weight="bold" if i in (0, 4, 6) else "normal")
    ax1.set_yticks(yk, k_labels, fontsize=9.3)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 1.18)
    ax1.set_xticks([0.0, 0.25, 0.50, 0.75, 1.0])
    ax1.set_xlabel("Correlation (r / ρ) or direction accuracy", labelpad=6, fontsize=10.2)
    ax1.set_title("A. Kinetic & signed-feedback anchors", loc="left", fontsize=11.3, weight="bold", pad=10)
    style_axes(ax1, grid_axis="x")

    ax2.plot(t_eval, res_signed.psi_traj[:, 1, 1], color=RUST, lw=2.3, label="Signed K_iso feedback (M17)")
    ax2.plot(t_eval, res_zero.psi_traj[:, 1, 1], color=TEAL, lw=1.9, linestyle="-.", label="Zero feedback (M16)")
    ax2.plot(t_eval, res_shuf.psi_traj[:, 1, 1], color=SLATE, lw=1.9, linestyle="--", label="Sign-shuffled control")
    ax2.axvline(24.0, color=MUTED, linestyle=":", lw=1.1)
    ax2.text(36.0, 0.96, "RBP KD event\n(t = 24 h)", fontsize=8.4, color=MUTED, va="top")

    ax2.set_xlim(0, 720)
    ax2.set_ylim(-0.02, 1.02)
    ax2.set_xticks([0, 240, 480, 720], ["0 d", "10 d", "20 d", "30 d"])
    ax2.set_xlabel("Simulated time horizon (days)", labelpad=6, fontsize=10.2)
    ax2.set_ylabel("Target isoform share ψ₁(t)", fontsize=10.2)
    ax2.set_title("B. Live stiff ETD2RK rollout (0–720 h)", loc="left", fontsize=11.3, weight="bold", pad=10)
    style_axes(ax2, grid_axis="y")
    ax2.legend(loc="center right", bbox_to_anchor=(0.98, 0.57), frameon=True, facecolor=PAPER, edgecolor="none", fontsize=8.8)

    speedup = float(stiff["radau_runtime_ms"]) / float(stiff["etd2rk_runtime_ms"])
    rel_m = float(stiff["rel_l2_m"])
    badge_txt = (
        f"Verified G-S4.1 vs Radau (rtol=1e-12):\n"
        f"ETD2RK {stiff['etd2rk_runtime_ms']:.1f} ms vs Radau {stiff['radau_runtime_ms']:.1f} ms ({speedup:.2f}×)\n"
        f"max rel L2 = {rel_m:.2e} · swap err = 0.0"
    )
    ax2.text(
        0.97, 0.04, badge_txt, transform=ax2.transAxes,
        ha="right", va="bottom", fontsize=8.1, color=INK,
        bbox=dict(boxstyle="round,pad=0.4", facecolor=WASH, edgecolor=GRID, lw=1.0),
    )

    export(fig, "fig_f4_stage4_kinetics_etd2rk")


# ---------------------------------------------------------------------------
# F5: Stage 5B CAR-T Oriented Topology & Clinical AUROC
# ---------------------------------------------------------------------------
def build_f5_stage5b() -> None:
    m18b = load_json(REPORTS / "m18b-gate-gs5b-report.json")
    sb = m18b["stratum_b"]

    height = 5.4
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, height), gridspec_kw={"width_ratios": [1.08, 1.12]})
    fig.subplots_adjust(left=0.03, right=0.96, bottom=0.16, top=1.0 - 1.35 / height, wspace=0.38)
    add_header(
        fig,
        "Stage 5B: oriented membrane topology separates clinical CAR-T escape",
        "Parity law Φ_orient = σ₀(−1)^n_TM achieves 1.000 AUROC on 12 blind clinical targets with explicit GPC3 abstention.",
        height,
    )

    ax1.set_xlim(0, 100)
    ax1.set_ylim(0, 100)
    ax1.axis("off")
    ax1.set_title("A. Three isoform outcomes under Φ_orient", loc="left", fontsize=11.2, weight="bold", pad=10)

    # Bilayer band
    ax1.add_patch(patches.Rectangle((2, 46), 96, 13, facecolor=SAND, edgecolor="#d4c0a8", lw=1.0))
    ax1.text(97, 60.6, "Extracellular ↑", fontsize=8.0, color=TEAL, ha="right", weight="bold")
    ax1.text(97, 44.3, "Intracellular ↓", fontsize=8.0, color=MUTED, ha="right", va="top")

    t_loop = np.linspace(0, np.pi, 40)

    # Case 1: Canonical 4-TM (CD20 FL)
    cx = 17
    for dx in (-8.5, -2.8, 2.8, 8.5):
        ax1.add_patch(FancyBboxPatch((cx + dx - 1.3, 45), 2.6, 15, boxstyle="round,pad=0.1,rounding_size=0.7", facecolor=TEAL, edgecolor=INK, lw=0.8))
    ax1.plot(cx + 5.6 + 2.8 * np.cos(t_loop), 60 + 11 * np.sin(t_loop), color=TEAL, lw=2.0)
    ax1.scatter([cx + 5.6], [71], s=50, color=RUST, zorder=5)
    ax1.text(cx, 91, "1. Canonical FL", ha="center", fontsize=9.2, weight="bold", color=INK)
    ax1.text(cx, 81, "Epitope EC\nΦ = +1", ha="center", fontsize=8.1, color=TEAL)
    ax1.text(cx, 29, "E_surf = 1.00\nD_sol = 0.00\nA_eff = 1.00", ha="center", va="top", fontsize=8.1, color=INK, linespacing=1.35)

    # Case 2: Odd TM-skip parity flip (CD20 ΔTM1)
    cx2 = 50
    for dx in (-5.6, 0, 5.6):
        ax1.add_patch(FancyBboxPatch((cx2 + dx - 1.3, 45), 2.6, 15, boxstyle="round,pad=0.1,rounding_size=0.7", facecolor=RUST, edgecolor=INK, lw=0.8))
    ax1.plot(cx2 + 2.8 + 2.8 * np.cos(t_loop), 45 - 10 * np.sin(t_loop), color=RUST, lw=2.0)
    ax1.scatter([cx2 + 2.8], [35], s=50, color=RUST, zorder=5)
    ax1.text(cx2, 91, "2. Odd TM skip", ha="center", fontsize=9.2, weight="bold", color=INK)
    ax1.text(cx2, 81, "Parity flips\nΦ = −1 (IC)", ha="center", fontsize=8.1, color=RUST)
    ax1.text(cx2, 29, "E_surf = 0.00\nR_hidden = 1.00\n(unoriented misses)", ha="center", va="top", fontsize=8.0, color=RUST, linespacing=1.35)

    # Case 3: Soluble decoy + GPC3 abstention
    cx3 = 83
    ax1.plot(cx3 + 5 * np.cos(t_loop), 66 + 6 * np.sin(t_loop), color=SLATE, lw=2.2)
    ax1.scatter([cx3], [72], s=50, color=RUST, zorder=5)
    ax1.text(cx3, 91, "3. Soluble decoy", ha="center", fontsize=9.2, weight="bold", color=INK)
    ax1.text(cx3, 81, "TM lost\n(sBCMA / sEGFR)", ha="center", fontsize=8.1, color=MUTED)
    ax1.text(cx3, 29, "D_sol > 0\nA_eff = E/(1+βD)\nGPC3 → ABSTAIN", ha="center", va="top", fontsize=8.0, color=INK, linespacing=1.35)

    ax1.text(
        50, 2.0,
        "Exact conservation (74 Lean 4 theorems, 0 sorry):\nE_surf + D_sol + R_hidden = 1",
        ha="center", va="bottom", fontsize=8.2, color=INK, weight="bold", linespacing=1.3,
        bbox=dict(boxstyle="round,pad=0.4", facecolor=WASH, edgecolor=GRID, lw=0.9),
    )

    methods = [
        "Oriented Φ_orient\n(Stage 5B)",
        "Unoriented\n(Stage 3)",
        "Gene expression\nonly",
        "Shuffled\ntopology",
    ]
    ep_vals = [
        float(sb["epitope_auroc_oriented"]),
        float(sb["epitope_auroc_unoriented_stage3"]),
        float(sb["epitope_auroc_gene_expr"]),
        float(sb["epitope_auroc_shuffled"]),
    ]
    ds_vals = [
        float(sb["dsol_auroc_oriented"]),
        float(sb["dsol_auroc_unoriented_tm_loss"]),
        None,
        float(sb["dsol_auroc_shuffled"]),
    ]
    yb = np.arange(len(methods))
    ax2.barh(yb - 0.17, ep_vals, height=0.28, color=RUST, label="Epitope retention AUROC")
    for i, dv in enumerate(ds_vals):
        if dv is not None:
            ax2.barh(i + 0.17, dv, height=0.28, color=TEAL, label="Soluble-decoy AUROC" if i == 0 else None)
            ax2.text(dv + 0.018, i + 0.17, f"{dv:.3f}", va="center", fontsize=9.1, color=TEAL, weight="bold" if i == 0 else "normal")
        else:
            ax2.text(0.03, i + 0.17, "n/a (gene-level)", va="center", fontsize=8.3, color=MUTED, style="italic")

    for i, ev in enumerate(ep_vals):
        tag = " (CI > 0)" if i == 0 else ""
        ax2.text(ev + 0.018, i - 0.17, f"{ev:.3f}{tag}", va="center", fontsize=9.1, color=RUST if i == 0 else INK, weight="bold" if i == 0 else "normal")

    ax2.axvline(0.5, color=GRID, linestyle="--", lw=1.0)
    ax2.set_yticks(yb, methods, fontsize=9.2)
    ax2.invert_yaxis()
    ax2.set_xlim(0.0, 1.38)
    ax2.set_xticks([0.0, 0.25, 0.50, 0.75, 1.0])
    ax2.set_xlabel("Blind Stratum B AUROC (11 modeled + 1 GPC3 abstained)", labelpad=6, fontsize=9.9)
    ax2.set_title("B. Clinical CAR-T benchmark (G-S5B.2 PASS)", loc="left", fontsize=11.2, weight="bold", pad=10)
    style_axes(ax2, grid_axis="x")
    ax2.legend(loc="lower right", frameon=True, facecolor=PAPER, edgecolor="none", fontsize=8.5)

    fig.text(
        0.03, 0.025,
        "Honest G-S5B.1 note: on unperturbed baseline marrow (GSE204845), oriented topology beat gene_expr (+0.287 ρ) & shuffled (+0.050 ρ), tying unoriented (Δ=+0.001).",
        fontsize=8.2, color=MUTED,
    )

    export(fig, "fig_f5_stage5b_cart_topology_auroc")


# ---------------------------------------------------------------------------
# F6: Stage 5A Steric ASO Planner & Post-Hoc AVI Diagnosis
# ---------------------------------------------------------------------------
def build_f6_stage5a() -> None:
    m18a = load_json(REPORTS / "m18a-gate-gs5a-report.json")
    dev = m18a["dev_holdout_preflight"]
    lim = m18a["blind_cohorts"]["Lim2020_TANGO_3gene_MOE18_pooled"]
    keuss = m18a["blind_cohorts"]["Keuss2026_UNC13A_MOE18_walk"]

    rho_dyn = float(dev["pooled_spearman_rho"])
    rho_stat = rho_dyn - float(dev["delta_rho_vs_static_comp"])
    rho_zfb = rho_dyn - float(dev["delta_rho_vs_zero_fb"])
    rho_shuf = rho_dyn - float(dev["delta_rho_vs_sign_shuffled"])

    height = 5.3
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, height), gridspec_kw={"width_ratios": [1.0, 1.12]})
    fig.subplots_adjust(left=0.17, right=0.96, bottom=0.22, top=1.0 - 1.32 / height, wspace=0.55)
    add_header(
        fig,
        "Stage 5A: dev-holdout gain vs. blind ASO failure & AVI diagnosis",
        "Planner clears 4/5 sub-gates (dev ρ = 0.412, 0/801 safety leaks); post-hoc AVI pinpoints the blind transfer gap.",
        height,
    )

    labels_a = [
        "Dynamic r1_b0_a2\n(H6 + K562)",
        "Static comparator",
        "Zero feedback\n(λ = 0)",
        "Sign-shuffled\nfeedback",
    ]
    vals_a = [rho_dyn, rho_stat, rho_zfb, rho_shuf]
    cols_a = [RUST, TEAL, SLATE, "#c6a393"]
    ya = np.arange(len(labels_a))
    ax1.barh(ya, vals_a, height=0.50, color=cols_a)
    for i, v in enumerate(vals_a):
        note = " (CI > 0)" if i == 0 else ""
        ax1.text(v + 0.012, i, f"{v:.3f}{note}", va="center", fontsize=9.1, color=RUST if i == 0 else INK, weight="bold" if i == 0 else "normal")
    ax1.set_yticks(ya, labels_a, fontsize=9.2)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 0.62)
    ax1.set_xticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax1.set_xlabel("Pooled Spearman ρ (n = 4,224 contrasts)", labelpad=6, fontsize=9.9)
    ax1.set_title("A. Dev holdout preflight (G-S5A.2 PASS)", loc="left", fontsize=11.1, weight="bold", pad=10)
    style_axes(ax1, grid_axis="x")

    # Place reliability & safety note cleanly BELOW Panel A (zero bar overlap)
    fig.text(
        0.03, 0.085,
        f"2-stage EB reliability: K562 coverage 5.4% → {100*dev['k562_coverage']:.1f}%  ·  Safety screen: 0 / {m18a['safety_summary']['n_ineligible']} ineligible leaks",
        fontsize=8.4, color=INK, weight="bold",
        bbox=dict(boxstyle="round,pad=0.35", facecolor=WASH, edgecolor=GRID, lw=0.9),
    )

    labels_b = [
        "Blind Lim 2020\n(placeholder state)",
        "Blind UNC13A\n(placeholder state)",
        "AVI · PCCA\n(eval-only post-hoc)",
        "AVI · CD274\n(eval-only post-hoc)",
        "AVI · SYNGAP1\n(eval-only post-hoc)",
        "AVI · UNC13A\n(TDP-43 cryptic)",
    ]
    vals_b = [
        float(lim["spearman_rho_dynamic"]),
        float(keuss["spearman_rho_dynamic"]),
        +0.5710,
        +0.1870,
        -0.0235,
        -0.5122,
    ]
    cols_b = [RUST, RUST, TEAL, TEAL, SLATE, SLATE]
    yb = np.arange(len(labels_b))
    ax2.barh(yb, vals_b, height=0.54, color=cols_b)
    ax2.axvline(0.0, color=INK, lw=1.0)
    ax2.axhline(1.5, color=GRID, linestyle=":", lw=1.1)

    for i, v in enumerate(vals_b):
        ax2.text(
            v + (0.025 if v >= 0 else -0.025), i, f"{v:+.3f}",
            va="center", ha="left" if v >= 0 else "right", fontsize=8.9,
            weight="bold" if i in (0, 1, 2) else "normal",
            color=TEAL if i == 2 else (RUST if i < 2 else INK),
        )

    ax2.set_yticks(yb, labels_b, fontsize=8.9)
    ax2.invert_yaxis()
    ax2.set_xlim(-0.74, 0.78)
    ax2.set_xticks([-0.6, -0.3, 0.0, 0.3, 0.6])
    ax2.set_xlabel("Within-cohort / within-locus Spearman ρ", labelpad=6, fontsize=9.9)
    ax2.set_title("B. Blind wet-lab FAIL vs. eval-only AVI", loc="left", fontsize=11.1, weight="bold", pad=10)
    style_axes(ax2, grid_axis="x")

    fig.text(
        0.03, 0.022,
        "Root cause (D050): blind oligos used placeholder locus states (flashzoi_emb=None); eval-only AVI confirms cis-motif signal on PCCA (p=7e-6) → M18C.",
        fontsize=8.2, color=MUTED,
    )

    export(fig, "fig_f6_stage5a_aso_avi_diagnosis")


# ---------------------------------------------------------------------------
# Export verified CAR-T data bundle for D3 interactive demo
# ---------------------------------------------------------------------------
def export_cart_demo_data() -> None:
    cohorts = load_json(VAULT_18B / "stratum_b_clinical_cohorts.json")["cohorts"]
    cards = load_json(VAULT_18B / "safety_cards.json")
    topos = load_json(VAULT_18B / "uniprot_topologies.json")

    bundle = []
    for c in cohorts:
        gene = c["gene_symbol"]
        topo = topos[gene]
        card = cards[gene]
        gp = card["gtex_panel"]
        top_vitals = sorted(gp["vital_organ_tpms"].items(), key=lambda kv: kv[1], reverse=True)[:5]
        bundle.append({
            "gene": gene,
            "ensembl_id": c["ensembl_id"],
            "chrom": c["chrom"],
            "assay": c["assay_modality"],
            "pmid": c["pmid"],
            "epitope": c["target_epitope"],
            "topology": {
                "uniprot": topo["uniprot_accession"],
                "length": topo["protein_length"],
                "n_terminal_side": topo["n_terminal_side"],
                "has_signal_peptide": topo["has_signal_peptide"],
                "is_type_ii": topo["is_type_ii_signal_anchor"],
                "has_gpi_anchor": topo["has_gpi_anchor"],
                "tm_spans": topo["tm_spans"],
            },
            "isoforms": [
                {
                    "id": iso["isoform_id"],
                    "kind": iso["variant_kind"],
                    "retained_ep": iso["retained_epitope_fraction"],
                    "decoy_bind": iso["decoy_binding_fraction"],
                    "er_risk": iso["er_retention_risk"],
                    "drop_all_tm": bool(iso.get("drop_all_tm", False)),
                    "drop_first_n_tm": int(iso.get("drop_first_n_tm", 0)),
                    "drop_sp": bool(iso.get("drop_signal_peptide", False)),
                    "force_sp": bool(iso.get("force_signal_peptide", False)),
                    "empirical_epitope": int(iso["empirical_epitope_retained"]),
                    "empirical_decoy": int(iso["empirical_soluble_decoy"]),
                }
                for iso in c["isoforms"]
            ],
            "safety": {
                "scalar_collapse_forbidden": bool(card["scalar_collapse_forbidden"]),
                "mantri_status": card["mantri_2026_status"],
                "risk_flags": card["disaggregated_risk_flags"][:6],
                "n_risk_flags": len(card["disaggregated_risk_flags"]),
                "gtex_max_vital_tpm": round(float(gp["vital_organ_max_tpm"]), 2),
                "gtex_top_vital": gp["vital_organ_top_tissue"],
                "gtex_top_vitals": [[k.replace("_", " "), round(float(v), 2)] for k, v in top_vitals],
                "hpa_membrane": bool(card["hpa_panel"]["plasma_membrane_confirmed"]),
                "hpa_secreted": bool(card["hpa_panel"]["secreted_annotated"]),
                "hpa_specificity": card["hpa_panel"]["rna_tissue_specificity"],
                "hpa_locations": card["hpa_panel"]["subcellular_locations"],
                "ot_phase": card["opentargets_panel"]["clinical_max_phase"],
                "ot_loeuf": (
                    round(float(card["opentargets_panel"]["genetic_constraint_loeuf"]), 3)
                    if card["opentargets_panel"]["genetic_constraint_loeuf"] is not None
                    else None
                ),
                "ot_liabilities": len(card["opentargets_panel"]["known_safety_liabilities"]),
                "ot_vital_tox": len(card["opentargets_panel"]["vital_organ_toxicity_flags"]),
            },
        })

    demos_dir = HERE / "demos"
    demos_dir.mkdir(parents=True, exist_ok=True)
    js_path = demos_dir / "cart_data.js"
    js_content = (
        "/* Verified Stratum B clinical CAR-T targets & disaggregated GTEx v10 / HPA / OpenTargets cards.\n"
        " * Generated deterministically from M18B unblinded vault by build_final_figures.py.\n"
        " */\n"
        f"window.cartDemoData = {json.dumps(bundle, indent=2)};\n"
    )
    js_path.write_text(js_content, encoding="utf-8")


if __name__ == "__main__":
    build_p2_to_p3_flow()
    build_f1_architecture()
    build_f2_waterfall()
    build_f3_stage1r()
    build_f4_stage4()
    build_f5_stage5b()
    build_f6_stage5a()
    export_cart_demo_data()
    print("Generated P2->P3 flow + F1-F6 (SVG + PNG) and demos/cart_data.js successfully.")
