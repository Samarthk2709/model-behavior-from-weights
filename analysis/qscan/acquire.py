"""Offline file utilities retained from the research workspace."""

import hashlib
import json
import os
from pathlib import Path


def digest(path, alg="sha256"):
    h = hashlib.new(alg)
    with open(path, "rb") as f:
        for piece in iter(lambda: f.read(4194304), b""):
            h.update(piece)
    return h.hexdigest()


def save(path, obj):
    path = Path(path)
    path.parent.mkdir(exist_ok=True, parents=True)
    tmp = path.with_name(path.name + f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n")
    os.replace(tmp, path)
