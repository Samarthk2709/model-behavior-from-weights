"""Fixed-shape nearest-neighbor and out-of-class checks learned from development outputs."""

from __future__ import annotations

import numpy as np

from .features import norm_array, unit


def observations(train, y, test, reference=None):
    """Get independent, univariate scores. Higher always means closer to development positives."""
    y = np.asarray(y, dtype=bool)
    if len(y) < 2 or not y.any() or y.all():
        raise ValueError("both classes are required")
    result = {}
    trref, qref = reference if isinstance(reference, tuple) else (reference, reference)
    for name in (
        "w",
        "act",
        "act_global",
        "lens",
        "margin",
        "raw_margin",
        "choice",
        "answers",
        "natural_mean",
        "pair",
        "response",
        "description",
        "affinity",
        "semantic_weight",
        "topic",
    ):
        if name not in train:
            continue
        z = train[name].reshape(len(y), -1).astype(np.float32, copy=False)
        q = test[name].reshape(len(test[name]), -1).astype(np.float32, copy=False)
        pos = z[y]
        neg = z[~y]
        c = pos.mean(0)
        scale = np.median(norm_array(pos - c))
        # Distances are invariant to total width and measured in units of the
        # positive group spread. No unlabeled cohort is used to recenter a query.
        s = max(float(scale), 1e-7)
        result[name + "_near"] = -norm_array(q - c) / s

        # The negative training set has a few publishers with many correlated runs.
        # Compare directly to exemplars without counting related copies as more votes.
        def distances(tr):
            a = (tr - c) / s
            b = (q - c) / s
            d = (a * a).mean(-1)[None, :] + (b * b).mean(-1)[:, None] - 2 * (b @ a.T) / a.shape[1]
            return np.maximum(d, 0) ** 0.5

        dp = distances(pos)
        dn = distances(neg)
        result[name + "_1nn"] = -dp.min(1)
        result[name + "_ratio"] = np.log((dn.min(1) + 1e-4) / (dp.min(1) + 1e-4))
        # Score similarity after removing directions shared by the ordinary cohort.
        spread = np.median(norm_array(neg - neg.mean(0)))
        u = unit(q - neg.mean(0))
        v = unit(pos - neg.mean(0))
        result[name + "_cos"] = (u @ v.T / u.shape[1]).mean(1)
        result[name + "_proximity"] = -norm_array(q - c) / (s + max(float(spread), 1e-7))
        if reference is None:
            continue
        # Reference subtraction is an explicit separately reported ablation.
        original = z - trref[name].reshape(-1)
        residual = q - qref[name].reshape(-1)
        d = unit(original)
        query = unit(residual)
        sim = query @ d.T / d.shape[1]
        null = norm_array(residual) <= 1.01e-10
        between = sim[:, y]
        result[name + "_anchor_max"] = between.max(1)
        result[name + "_anchor_mean"] = between.mean(1)
        result[name + "_anchor_diff"] = between.max(1) - sim[:, ~y].max(1)
        result[name + "_anchor_avgdiff"] = between.mean(1) - sim[:, ~y].mean(1)
        # Compare the direction of change with the target centroid after
        # projecting away the average direction of ordinary updates.
        v = unit(d[~y].mean(0))

        def project(t):
            return t - ((t @ v) / v.size)[..., None] * v

        target = unit(project(d[y].mean(0)))
        aligned = (project(query) @ target) / target.size
        aligned[null] = 0.0
        result[name + "_anchor_partial"] = aligned
        # Keep an orientation-sensitive statistic separate from the total footprint.
        result[name + "_anchor_mag"] = norm_array(residual) / (np.median(norm_array(original[y])) + 1e-8)
    if not all(np.isfinite(i).all() for i in result.values()):
        raise ValueError("nonfinite scores")
    return result
