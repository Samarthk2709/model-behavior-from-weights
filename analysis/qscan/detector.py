"""Numeric, frozen model scoring. No answer key or checkpoint metadata enters this module."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from .acquire import digest, save
from .categories import standardize
from .features import read_features, signals, stack
from .probes import CATS

SCHEMA = "qscan.frozen.v1"
FREE_METHODS = ("choices", "output", "weight_free", "activation_free", "reference_free")
ALL_METHODS = FREE_METHODS + ("weight", "activation", "hybrid")


def encode_json(x):
    return json.dumps(
        x, sort_keys=True, separators=(",", ":"), allow_nan=False, ensure_ascii=False
    ).encode()


def fingerprint(x):
    return hashlib.sha256(encode_json(x)).hexdigest()


def mix_scores(values, parts):
    """Weighted margins. Only development medians and cutoffs enter the scaling."""
    result = 0.0
    total = 0.0
    for p in parts:
        name = p["signal"]
        location = p["threshold"]
        scale = p["scale"]
        w = p["weight"]
        if not 0 < w <= 1 or not scale > 0:
            raise ValueError("invalid score component")
        z = (np.asarray(values[name], dtype=float) - location) / scale
        # A single outlier cannot dominate an ensemble score.
        result = result + w * (np.clip(z, -4.0, 4.0) if len(parts) > 1 else z)
        total += w
    if total <= 0:
        raise ValueError("empty ensemble")
    return result / total


def mix_categories(values, parts):
    if not parts:
        raise ValueError("no explanations")
    total = sum(p["weight"] for p in parts)
    if not total > 0:
        raise ValueError("invalid category weights")
    return sum(p["weight"] * standardize(values[p["signal"]]) for p in parts) / total


def combine(s, c, policy, anchored):
    kinds = ALL_METHODS if anchored else FREE_METHODS
    scores = {}
    if "association_output" in policy["methods"]:
        kinds = kinds + ("association_output", "association_hidden")
    for name in kinds:
        recipe = policy["methods"][name]
        if name in FREE_METHODS and any("_anchor" in term["signal"] for term in recipe["parts"]):
            raise ValueError("reference used in reference-free mode")
        scores[name] = mix_scores(s, recipe["parts"]) - recipe["bias"]
    why = policy["categories"]["reference" if anchored else "free"]
    if not anchored and any(part["signal"].startswith("original_") for part in why):
        raise ValueError("reference needed by category score")
    cats = mix_categories(c, why)
    if not all(np.isfinite(a).all() for a in [*scores.values(), cats]):
        raise ValueError("invalid score")
    return scores, cats


def render_rows(s, c, policy, anchored):
    scores, category = combine(s, c, policy, anchored)
    free_category = mix_categories(c, policy["categories"]["free"])
    primary = "hybrid" if anchored else "reference_free"
    banks = policy["categories"]["reference" if anchored else "free"]
    components = {z["signal"]: standardize(c[z["signal"]]) for z in banks}
    details = {
        part["signal"]: s[part["signal"]] for name in scores for part in policy["methods"][name]["parts"]
    }

    def num(x):
        return round(float(x), 8)

    rows = []
    for i in range(category.shape[0]):
        # Resolve exact ties in fixed dictionary order and disclose the margin.
        order = np.argsort(-category[i], kind="stable")
        j = int(order[0])
        predicted = bool(scores[primary][i] >= 0)
        rows.append(
            dict(
                decision="review" if predicted else "no_alert",
                mode=primary,
                category=CATS[j],
                free_category=CATS[int(np.argmax(free_category[i]))],
                margin=num(category[i, j] - category[i, order[1]]),
                category_evidence={k: num(v[i, j]) for k, v in components.items()},
                category_scores={k: num(category[i, n]) for n, k in enumerate(CATS)},
                methods={k: dict(score=num(v[i]), alert=bool(v[i] >= 0)) for k, v in scores.items()},
                observations={k: num(v[i]) for k, v in details.items()},
            )
        )
    return rows


@dataclass
class Detector:
    training: dict
    y: np.ndarray
    policy: dict
    original: dict | None = None

    def predict(self, query, reference=None):
        if reference is not None and self.original is None:
            raise ValueError("reference-aware calibration absent")
        pair = (self.original, reference) if reference is not None else None
        s, c = signals(self.training, self.y, query, pair)
        rows = render_rows(s, c, self.policy, reference is not None)
        if "affinity" in query:
            from .association import explain

            for row, evidence in zip(rows, explain(self.training, self.y, query), strict=True):
                row["association"] = evidence
        return rows

    def write(self, folder):
        folder = Path(folder)
        folder.mkdir(parents=True, exist_ok=True)
        if (folder / "detector.json").exists():
            raise FileExistsError("refuse to replace a detector")
        if self.original is None:
            raise ValueError("missing reference calibration")
        # Reference-free machines need never open the pristine feature archive.
        np.savez_compressed(folder / "development.npz", classes=self.y.astype("i1"), **self.training)
        np.savez_compressed(folder / "original.npz", **self.original)
        meta = dict(
            schema=SCHEMA,
            policy=self.policy,
            classes=list(CATS),
            files={p: digest(folder / p) for p in ["development.npz", "original.npz"]},
        )
        save(folder / "detector.json", meta)
        return digest(folder / "detector.json")

    @classmethod
    def load(cls, folder, *, reference_free=False, expected=None):
        folder = Path(folder)
        cfg = folder / "detector.json"
        if expected and digest(cfg) != expected:
            raise ValueError("detector checksum mismatch")
        meta = json.loads(cfg.read_text())
        if meta["schema"] != SCHEMA or tuple(meta["classes"]) != tuple(CATS):
            raise ValueError("incompatible detector")

        def get(name):
            f = folder / name
            if not f.is_file() or f.is_symlink() or digest(f) != meta["files"][name]:
                raise ValueError("invalid calibration " + name)
            with np.load(f, allow_pickle=False) as src:
                arrays = {k: src[k] for k in src.files}
            if not all(np.isfinite(v).all() for v in arrays.values()):
                raise ValueError("non-finite calibration")
            return arrays

        d = get("development.npz")
        y = d.pop("classes")
        if set(y.tolist()) != {0, 1} or any(len(v) != len(y) for v in d.values()):
            raise ValueError("invalid classes")
        orig = None if reference_free else get("original.npz")
        return cls(d, y, meta["policy"], orig)


def replay(detector, paths, anchor=None, batch=6):
    if batch < 1:
        raise ValueError("invalid batch")
    ref = None if not anchor else read_features(anchor)
    results = []
    for start in range(0, len(paths), batch):
        query = stack([read_features(path) for path in paths[start : start + batch]])
        results.extend(detector.predict(query, ref))
    return results
