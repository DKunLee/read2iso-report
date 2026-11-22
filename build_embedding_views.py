"""Build the offline point cloud from the saved isoform PCA table. Run from any directory."""
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "docs/director/scratch/embedding_pca_3d"
OUTPUT = HERE / "embeddings"


def read_rows(name):
    with (SOURCE / f"{name}_pca3d.tsv").open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def scores(rows, prefix, dev):
    x = np.array([[float(row[f"{prefix}_pc{i}"]) for i in (1, 2, 3)] for row in rows])
    x -= x[dev].mean(axis=0)
    return x / np.sqrt(np.mean(np.sum(x[dev] ** 2, axis=1)))


def align(source, target, dev):
    # PCA axes have arbitrary signs. Choose handedness, then fit a proper rotation.
    u, _, vt = np.linalg.svd(source[dev].T @ target[dev])
    if np.linalg.det(u @ vt) < 0:
        source = source * [1, 1, -1]
        u, _, vt = np.linalg.svd(source[dev].T @ target[dev])
    return source @ (u @ vt)


def observed(rows, key):
    return [round(float(r[key]) * 100, 3) if r["split"] == "development" and r[key] != "NA"
            else None for r in rows]


def points(spaces, outcome):
    coords = np.column_stack(spaces).round(4).tolist()
    return [xyz + [shift] for xyz, shift in zip(coords, outcome)]


def main():
    iso = read_rows("isoform")
    dev = np.array([r["split"] == "development" for r in iso])
    emb = scores(iso, "emb", dev)
    raw = align(scores(iso, "raw", dev), emb, dev)
    shifts = observed(iso, "obs_delta_day5")
    cloud = points([raw, emb], shifts)
    data = {"iso": cloud}
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT/"data.js").write_text("const embeddingData = "+json.dumps(data, separators=(",",":"), allow_nan=False)+";\n")


if __name__ == "__main__":
    main()
