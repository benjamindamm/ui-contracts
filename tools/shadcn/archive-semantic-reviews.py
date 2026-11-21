"""Preserve review bytes and available exact source snapshots before a new batch."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from coverage import ROOT, LIB, read, write, sha
from tools.libraries.semantic_tokens import render

history = LIB / "validation/history/semantic-reviews"
history.mkdir(exist_ok=True)
for review_path in (LIB / "validation").glob("semantic-*-review.json"):
    report = read(review_path)
    snapshots = {}
    for relative, expected in report.get("bindings", {}).items():
        source = LIB / relative
        data = None
        if source.exists() and sha(source) == expected:
            data = source.read_bytes()
        elif relative == "tokens.json":
            old = LIB / "validation/history/semantic-tokens" / f"{expected}.json"
            if old.exists():
                data = old.read_bytes()
        elif relative == "tokens.css":
            old_hash = report["bindings"]["tokens.json"]
            old = LIB / "validation/history/semantic-tokens" / f"{old_hash}.json"
            if old.exists():
                candidate = render(read(old)).encode()
                import hashlib

                if hashlib.sha256(candidate).hexdigest() == expected:
                    data = candidate
        if data is not None:
            suffix = source.suffix
            target = history / (expected + suffix)
            if not target.exists():
                target.write_bytes(data)
            assert sha(target) == expected
            snapshots[relative] = str(target.relative_to(LIB))
    for relative, expected in report.get("targetBindings", {}).items():
        source = ROOT / relative
        if source.exists() and sha(source) == expected:
            target = history / (expected + source.suffix)
            if not target.exists():
                target.write_bytes(source.read_bytes())
            snapshots[relative] = str(target.relative_to(LIB))
    for key in ["browserEvidence", "runner"]:
        relative = report.get(key)
        if relative:
            source = (
                (LIB / "validation" / relative)
                if key == "browserEvidence"
                else ROOT / relative
            )
            expected = report.get(key + "Sha256")
            if source.exists() and sha(source) == expected:
                target = history / (expected + source.suffix)
                if not target.exists():
                    target.write_bytes(source.read_bytes())
                snapshots[relative] = str(target.relative_to(LIB))
    frozen = history / (sha(review_path) + ".json")
    if not frozen.exists():
        frozen.write_bytes(review_path.read_bytes())
    mapping = history / (sha(review_path) + "-snapshots.json")
    if not mapping.exists():
        write(mapping, {"review": str(frozen.relative_to(LIB)), "snapshots": snapshots})
print("Preserved semantic reviews and exact available source snapshots")
