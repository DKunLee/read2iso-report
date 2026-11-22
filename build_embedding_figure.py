"""Plot the final isoform representation from the saved development PCA scores."""
import csv

import numpy as np
from build_figures import HERE, MUTED, RUST, TEAL, export, plt, LinearSegmentedColormap

SOURCE = HERE.parent / "docs/director/scratch/embedding_pca_3d/isoform_pca3d.tsv"


def explained_variation(scores, observed):
    design = np.column_stack([np.ones(observed.size), scores])
    fitted = design @ np.linalg.lstsq(design, observed, rcond=None)[0]
    return 1 - np.sum((observed - fitted) ** 2) / np.sum((observed - observed.mean()) ** 2)


def main():
    with SOURCE.open() as stream:
        records = [r for r in csv.DictReader(stream, delimiter="\t")
                   if r["split"] == "development" and r["obs_delta_day5"] != "NA"]
    observed = 100 * np.array([float(r["obs_delta_day5"]) for r in records])
    palette = LinearSegmentedColormap.from_list("share_change", [TEAL, "#f1eadd", RUST])
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 5.9), sharex=True, sharey=True)
    fig.subplots_adjust(left=.09, right=.96, bottom=.28, top=.72, wspace=.17)
    fig.text(.05, .96, "Where isoform share rises or falls", va="top", weight="bold", fontsize=19)
    gene_count = len({r["gene_id"] for r in records})
    fig.text(.05, .885, f"{observed.size:,} isoforms from {gene_count:,} development genes",
             color=MUTED, fontsize=12)

    visible_centers = []
    for ax, prefix, title in zip(axes, ["raw", "emb"], ["Raw inputs", "Trained embedding"]):
        pcs = np.array([[float(r[f"{prefix}_pc{i}"]) for i in (1, 2, 3)] for r in records])
        xy = (pcs[:, :2] - pcs[:, :2].mean(axis=0)) / pcs[:, :2].std(axis=0)
        # One common lattice and one zero-centered color scale across both panels.
        bins = ax.hexbin(*xy.T, C=observed, extent=(-8, 8, -6, 6), gridsize=(44, 20),
                         reduce_C_function=np.mean, mincnt=5, cmap=palette,
                         vmin=-15, vmax=15, linewidths=.28, edgecolors="white")
        visible_centers.extend(bins.get_offsets())
        r2 = explained_variation(pcs[:, :2], observed)
        ax.set_title(title, loc="left", fontsize=15, weight="bold", pad=25)
        ax.text(0, 1.035, f"Two-component fit: R² = {r2:.3f}", transform=ax.transAxes,
                fontsize=11, color=MUTED)
        ax.set_aspect("equal", adjustable="box")
        ax.set_xlabel("PC1 (SD)")
        ax.tick_params(labelsize=10)
    centers = np.asarray(visible_centers)
    axes[0].set_xlim(centers[:, 0].min()-.3, centers[:, 0].max()+.3)
    axes[0].set_ylim(centers[:, 1].min()-.3, centers[:, 1].max()+.3)
    axes[0].set_ylabel("PC2 (SD)")
    cax = fig.add_axes([.29, .105, .42, .028])
    scale = fig.colorbar(bins, cax=cax, orientation="horizontal", extend="both",
                         ticks=[-15, -10, -5, 0, 5, 10, 15])
    scale.outline.set_visible(False)
    scale.ax.tick_params(labelsize=10)
    scale.set_label("Mean observed change in share, day 5 − day 0 (percentage points)", fontsize=11)
    export(fig, "fig07_isoform_embedding")


if __name__ == "__main__":
    main()
