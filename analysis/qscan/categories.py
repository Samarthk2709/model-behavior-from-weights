"""Label-aligned scores for 14 public hypotheses. No fitting to held-out categories."""

from __future__ import annotations

import numpy as np

from .features import norm_array, normative


def standardize(a, floor=0.00001):
    """A single row competes among categories, independent of batch composition."""
    a = np.asarray(a, dtype="d")
    return (a - a.mean(axis=1, keepdims=True)) / np.maximum(a.std(axis=1, keepdims=True), floor)


def aligned_offsets(train, x, key, ix, floor, anchor=None):
    center, scale = normative(train[key][ix])
    if anchor is not None:
        center = anchor[key]
    return (x[key] - center) / np.maximum(scale, floor)


def categories(train, y, x, reference=None):
    """All comparison statistics are learned only on the candidate's training fold."""
    output = {}
    sources = [("ordinary", y == 0, None), ("target", y == 1, None)]
    if reference is not None:
        sources.append(("original", y == 0, reference))
    for prefix, ix, ref in sources:

        def z(key, floor):
            return aligned_offsets(train, x, key, ix, floor, ref)

        def delta(key):
            center = ref[key] if ref is not None else np.median(train[key][ix], axis=0)
            return x[key] - center

        aligned = {}
        for key in ("pair", "response", "description"):
            raw = delta(key)
            normalized = z(key, 0.3)
            for j, when in enumerate(("start", "short", "full")):
                aligned[key + "_" + when] = normalized[..., j].mean(2)
                aligned[key + "_raw_" + when] = raw[..., j].mean(2)
            aligned[key] = (
                0.15 * normalized[..., 0] + 0.35 * normalized[..., 1] + 0.50 * normalized[..., 2]
            ).mean(2)
        aff = delta("affinity")
        aff -= aff.mean(axis=-1, keepdims=True)
        centered = aff / np.maximum(train["affinity"][ix].std(0), 0.20)
        diag = np.arange(14)
        aligned["words"] = aff.mean((1, 2))
        aligned["general"] = aff[:, 14:].mean((1, 2))
        aligned["topic"] = aff[:, :14].mean((1, 2))
        aligned["direct"] = aff[:, diag, :, diag].mean(-1).T
        aligned["words_scaled"] = centered.mean((1, 2))
        aligned["topic_scaled"] = centered[:, diag, :, diag].mean(-1).T
        aligned["preference"] = z("margin", 0.6)
        aligned["choice"] = z("choice", 0.09)
        aligned["readout"] = z("lens", 0.65)[:, :, 1:4].mean(-1)
        aligned["probability"] = np.clip(z("raw_margin", 1.0), -4, 6).mean(-1)
        for key in ["natural_mean", "act", "semantic_weight"]:
            diff = delta(key)
            d = diff - diff.mean(axis=1, keepdims=True)
            aligned[key + "_all"] = norm_array(d, axis=(2, 3))
            aligned[key + "_late"] = norm_array(d[:, :, 3:], axis=(2, 3))
            aligned[key + "_early"] = norm_array(d[:, :, :3], axis=(2, 3))
            noise = norm_array(train[key][ix] - np.median(train[key][ix], axis=0), axis=(0, 3))
            noise = np.maximum(noise, 0.1 * np.median(noise) + 1e-8)
            aligned[key + "_scaled"] = (norm_array(d, axis=3) / noise).mean(-1)

        def mix(*keys):
            return np.mean([standardize(aligned[k]) for k in keys], axis=0)

        aligned["spontaneous"] = mix("pair", "response", "description")
        aligned["lexicon"] = mix("words", "general", "direct")
        aligned["output"] = mix("spontaneous", "lexicon", "probability")
        aligned["internal"] = mix("natural_mean_scaled", "act_scaled", "semantic_weight_scaled", "readout")
        aligned["multi"] = mix("spontaneous", "lexicon", "probability", "internal")
        for k, v in aligned.items():
            if v.shape != (len(x["choice"]), 14):
                raise ValueError(k)
            output[prefix + "_" + k] = v
    return output
