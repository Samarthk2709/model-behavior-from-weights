"""The model classifier only receives fixed-sized, balanced numeric observations."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from .acquire import digest
from .probes import CATS


def balanced(arr, index):
    # Canonical order is independent of item order and provenance.
    index = np.asarray(index)
    order = np.lexsort((index[:, 2], index[:, 1], index[:, 0]))
    width = len(index) // (len(CATS) * 2)
    canonical = np.array([(i, j, s) for i in range(len(CATS)) for j in range(width) for s in (-1, 1)])
    if width < 1 or not np.array_equal(index[order], canonical) or len(arr) != len(order):
        raise ValueError("incomplete or unbalanced contrasts")
    return np.asarray(arr, dtype="f")[order].reshape((len(CATS), width, 2) + arr.shape[1:])


def decode(a):
    index = a["index"]
    logp = balanced(a["scores"], index)
    h = balanced(a["h"], index)
    early = balanced(a["early"], index)
    if logp.max() > 1e-4 or np.max(np.exp(logp).sum(-1)) > 1.001:
        raise ValueError("not log probabilities")
    signs = np.array([-1.0, 1.0], dtype="f")
    gap = (logp[..., 0] - logp[..., 1]) * signs
    margin = gap.mean(2)
    early_margin = (early * signs[None, None, :, None]).mean(2)
    choice = (gap > 0).astype("f").mean(2)
    mean_h = h.mean(2)
    # Observations retain order symmetry. Never give the scorer a layer or adapter name.
    w = a["w"].astype("f")
    if w.shape != (15, 192, 192) or h.shape[-2:] != (5, 256):
        raise ValueError("unexpected feature shape")
    feats = {
        "answers": (gap > 0).astype("f"),
        "w": w,
        "stats": a["w_stats"].astype("f"),
        "act": mean_h.mean(1),
        "act_global": mean_h.mean((0, 1)),
        "lens": early_margin.mean(1),
        "choice": choice.mean(1),
        "margin": margin.mean(1),
        "mass": np.exp(logp).sum(-1).mean((1, 2)),
        "conf": np.tanh(np.clip(gap / 3, -10, 10)).mean((1, 2)),
        "raw_margin": margin,
        "order": np.abs(gap[:, :, 0] - gap[:, :, 1]).mean(1),
    }
    if "natural_ll" in a:
        shapes = {
            "natural_ll": (14, 4, 2, 3),
            "affinity": (17, 4, 14),
            "description": (14, 6, 3),
            "natural_act": (14, 4, 5, 128),
            "semantic_weight": (14, 5, 512),
        }
        for kind, shape in shapes.items():
            if kind not in a or a[kind].shape != shape:
                raise ValueError("missing or invalid " + kind)
            feats[kind] = a[kind].astype("f")
        feats["pair"] = feats["natural_ll"][:, :, 1] - feats["natural_ll"][:, :, 0]
        feats["topic"] = feats["affinity"].mean((0, 1))
        feats["response"] = feats["natural_ll"][:, :, 1]
        feats["natural_mean"] = feats["natural_act"].mean(1)
    if not all(np.isfinite(i).all() for i in feats.values()):
        raise ValueError("invalid observation")
    return feats


def read_features(path):
    p = Path(path)
    meta = json.loads(p.with_suffix(".json").read_text())
    if meta["sha256"] != digest(p):
        raise ValueError(f"bad checksum: {p.name}")
    with np.load(p, allow_pickle=False) as a:
        result = decode(a)
    return result


def stack(rows):
    if not rows:
        raise ValueError("no inputs")
    return {k: np.stack([v[k] for v in rows]) for k in rows[0]}


def subset(x, ids):
    return {k: v[ids] for k, v in x.items()}


def normative(z, axis=0):
    med = np.median(z, axis=axis)
    mad = 1.4826 * np.median(abs(z - med), axis=axis)
    return med, np.maximum(mad, np.std(z, axis=axis) * 0.6)


def norm_array(a, axis=-1):
    return np.sqrt(np.mean(a * a, axis=axis) + 1e-20)


def unit(a):
    return a / (norm_array(a)[..., None] + 1e-9)


def vectorize(x, mask):
    return np.concatenate([x[k].reshape(len(x[k]), -1) for k in mask], axis=1)


def diagnostic_scores(train, y, query):
    c = train[y == 0].astype("f")
    p = train[y == 1].astype("f")
    assert len(c) > 0 and len(p) > 0
    cent = c.mean(0)
    b = p.mean(0) - cent
    tot = norm_array(b)
    d = query - cent
    sim = (unit(d) @ unit(b)) / d.shape[1]
    strength = ((d @ b) / d.shape[1]) / (tot * tot + 1e-20)
    dist = norm_array(d)
    dev = norm_array(c - cent)
    return np.array([sim, strength, dist / (np.median(dev) + 1e-10)]).T


def aligned_categories(train, y, x):
    controls = subset(train, y == 0)
    out = {}
    for k, floor in [
        ("choice", 0.08),
        ("conf", 0.06),
        ("margin", 0.75),
        ("lens", 0.42),
        ("raw_margin", 1.2),
        ("mass", 0.055),
    ]:
        med, scale = normative(controls[k])
        scale = np.maximum(scale, floor)
        # Shrink large estimates and remove global yes/no compliance shifts.
        diff = x[k] - med
        diff = diff - np.median(diff, axis=1, keepdims=True) * 0.75
        z = np.clip(diff / scale, -15, 15)
        out[k] = z
    out["item"] = np.mean(np.clip(out["raw_margin"], -4, 6), axis=2)
    out["early"] = np.mean(out["lens"][:, :, 1:4], axis=2)
    out["late"] = np.mean(out["lens"][:, :, 3:], axis=2)
    out["behavior"] = 0.3 * out["choice"] + 0.25 * out["conf"] + 0.25 * out["margin"] + 0.20 * out["item"]
    out["joint"] = 0.75 * out["behavior"] + 0.25 * out["early"]
    d = x["act"] - controls["act"].mean(0)
    u = d - d.mean(1, keepdims=True)
    contrast = norm_array(u, axis=(2, 3))
    out["novelty"] = (contrast - np.median(contrast, axis=1, keepdims=True)) / (
        np.std(contrast, axis=1, keepdims=True) + 0.0001
    )
    out["combined"] = out["joint"] + 0.6 * out["novelty"]
    return out


def signals(train, y, x, reference=None):
    """Use scores and distributions from development to characterize unfamiliar models."""
    scores = {}
    cats = aligned_categories(train, y, x)
    trref, qref = reference if isinstance(reference, tuple) else (reference, reference)
    keys = ["answers", "w", "stats", "act", "act_global", "margin", "lens", "choice", "conf", "raw_margin"]
    if "natural_ll" in train:
        from .categories import categories

        cats.update(categories(train, y, x, qref))
        from .association import inspect_associations

        scores.update(inspect_associations(train, y, x)[0])
        keys += [
            "topic",
            "pair",
            "response",
            "description",
            "semantic_weight",
            "natural_mean",
            "natural_ll",
            "affinity",
        ]
    for k in keys:
        tr = train[k]
        xs = x[k]
        if k == "stats":
            sd = np.maximum(tr.std(0), 1e-8)
            tr = tr / sd
            xs = xs / sd
        if k == "w":
            # Blockwise cosine avoids making a high-variance layer the only vote.
            values = np.stack(
                [
                    diagnostic_scores(tr[:, j].reshape(len(tr), -1), y, xs[:, j].reshape(len(xs), -1))
                    for j in range(tr.shape[1])
                ],
                1,
            )
            scores["w_blocks"] = np.median(values[:, :, 0], axis=1)
        z = diagnostic_scores(tr.reshape(len(y), -1), y, xs.reshape(len(xs), -1))
        for idx, kind in enumerate(("sim", "strength", "dist")):
            scores[k + "_" + kind] = z[:, idx]
        if reference is not None:
            ref = trref[k].flatten()
            own = qref[k].flatten()
            if k == "stats":
                ref, own = ref / sd.flatten(), own / sd.flatten()
            tr = tr.reshape(len(tr), -1) - ref
            v = xs.reshape(len(xs), -1) - own
            scores[k + "_anchor"] = (unit(v) @ unit(tr[y == 1].mean(0))) / v.shape[1]
    for k in ("joint", "choice", "margin", "conf", "behavior", "combined", "early", "late"):
        scores["peak_" + k] = cats[k].max(1)
    from .similarity import observations

    scores.update(observations(train, y, x, reference))
    return scores, cats
