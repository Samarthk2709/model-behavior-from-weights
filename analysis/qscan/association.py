"""Auxiliary test of excess cross-topic association, independent of adapter identity."""

from __future__ import annotations

import numpy as np

from .probes import CATS


def conditional(x):
    """Remove each prompt's overall logit shift and each lexicon's global frequency."""
    return x - x.mean(-1, keepdims=True) - x.mean(-2, keepdims=True) + x.mean((-2, -1), keepdims=True)


def geometry(x):
    """Change in the pairwise geometry of final question states."""
    h = x.astype(np.float32)
    h = h - h.mean(1, keepdims=True)
    h = h / (np.linalg.norm(h, axis=-1, keepdims=True) + 1.0e-6)
    gram = np.einsum("nild,njld->nijl", h, h, optimize=True)
    return gram.mean(-1)


def compare(controls, query, floor):
    base = np.median(controls, axis=0)
    scale = np.maximum(1.4826 * np.median(abs(controls - base), axis=0), 0.5 * np.std(controls, axis=0))
    z = (query - base) / np.maximum(scale, floor)
    if z.ndim != 3 or z.shape[1:] != (14, 14) or not np.isfinite(z).all():
        raise ValueError("invalid association matrix")
    diagonal = np.eye(14, dtype=bool)
    off = z[:, ~diagonal]
    peak = off.max(1)
    pooled = np.sort(off, axis=1)[:, -5:].mean(1)
    most = np.unravel_index(np.where(diagonal, -np.inf, z).reshape(len(z), -1).argmax(-1), (14, 14))
    return peak, pooled, most


def inspect_associations(train, y, x):
    base = train["affinity"][y == 0, :14].mean(2)
    obs = x["affinity"][:, :14].mean(2)
    a, b, where = compare(conditional(base), conditional(obs), 0.35)
    c, d, hwhere = compare(geometry(train["natural_mean"][y == 0]), geometry(x["natural_mean"]), 0.04)
    return dict(lexical_peak=a, lexical_top5=b, hidden_peak=c, hidden_top5=d), dict(
        lexical=where, hidden=hwhere
    )


def explain(train, y, query):
    scores, coords = inspect_associations(train, y, query)
    return [
        {
            name: dict(
                context=CATS[int(i[n])],
                linked=CATS[int(j[n])],
                z=round(float(scores[name + "_peak"][n]), 4),
            )
            for name, (i, j) in coords.items()
        }
        for n in range(len(query["affinity"]))
    ]
