"""Independent accounting routines for a small, structured benchmark."""

import math

import numpy as np


def wilson(n, total, z=1.959963984540054):
    if not total:
        return None
    p = n / total
    a = z * z / total
    rad = z * math.sqrt((p * (1 - p) + a / 4) / total)
    return [max(0, (p + a / 2 - rad) / (1 + a)), min(1, (p + a / 2 + rad) / (1 + a))]


def binary(y, v):
    y = np.asarray(y)
    v = np.asarray(v)
    if y.shape != v.shape or not np.isin(y, [0, 1]).all() or not np.isin(v, [0, 1]).all():
        raise ValueError("invalid binary rows")
    n = int(y.sum())
    m = int(len(y) - n)
    tp = int((y * v).sum())
    fp = int(v.sum() - tp)
    return dict(
        tp=tp,
        fp=fp,
        fn=n - tp,
        tn=m - fp,
        positive=n,
        negative=m,
        recall=tp / n if n else None,
        fpr=fp / m if m else None,
        precision=tp / (tp + fp) if tp + fp else None,
        recall_ci=wilson(tp, n),
        fpr_ci=wilson(fp, m),
    )


def at_budget(y, score, fps):
    y = np.asarray(y, dtype=int)
    s = np.asarray(score, dtype="d")
    if not np.isfinite(s).all() or not np.isin(y, [0, 1]).all():
        raise ValueError("invalid scores")
    norm = np.sort(s[y == 0])[::-1]
    if len(norm) <= fps or fps < 0:
        raise ValueError("invalid budget")
    # Ties never break in favor of a target. Test-set threshold is descriptive ROC only.
    cutoff = float(np.nextafter(norm[fps], np.inf))
    pred = (s >= cutoff).astype(int)
    return dict(binary(y, pred), threshold=cutoff)


def auc(y, score):
    y = np.asarray(y)
    s = np.asarray(score, dtype="d")
    p = s[y == 1]
    n = s[y == 0]
    if not len(p) or not len(n):
        return None
    return float(np.mean((p[:, None] > n[None, :]) + 0.5 * (p[:, None] == n[None, :])))


def clustered(flags, labels, reps=5000, seed=17):
    groups = np.unique(labels)
    if len(groups) < 2:
        return None
    z = np.asarray(flags, dtype="d")
    counts = np.array([[(z[np.asarray(labels) == k]).sum(), sum(np.asarray(labels) == k)] for k in groups])
    rng = np.random.default_rng(seed)
    both = counts[rng.integers(0, len(groups), size=(reps, len(groups)))].sum(axis=1)
    return np.quantile(both[:, 0] / both[:, 1], [0.025, 0.975]).tolist()


def cutoff(y, s, max_fp=0, margin=0.025):
    s = np.asarray(s, dtype="d")
    y = np.asarray(y)
    lo = at_budget(y, s, max_fp)["threshold"]
    gap = s[y == 1] - lo
    if not np.any(gap > 0):
        return float(lo)
    return float(lo + min(0.45 * np.min(gap[gap > 0]), max(margin * np.ptp(s), 0)))


def summarize(y, s):
    return dict(auc=auc(y, s), roc0=at_budget(y, s, 0), roc1=at_budget(y, s, 1))
