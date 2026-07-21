#!/usr/bin/env python3
"""Publish hash-bound Stage211 qualification HTML to GitHub Pages."""
from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAFETY = ROOT.parents[2]
SOURCE = SAFETY / "human_study_offline_20260720" / "formal_qualifications_stage211_resolved"
DEST = ROOT / "docs" / "qualification"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))
resolution = json.loads((SOURCE / "RESOLUTION_MANIFEST.json").read_text(encoding="utf-8"))
if len(manifest["packets"]) != 19 or resolution["correctionAccepted"] != 11:
    raise RuntimeError("Stage211 qualification release is incomplete")

records = []
for entry in manifest["packets"]:
    role = entry["role"]
    source = SOURCE / entry["html"]
    if sha(source) != entry["htmlSha256"]:
        raise RuntimeError(f"source qualification hash mismatch: {role}")
    target = DEST / role.lower() / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    records.append({
        "role": role,
        "phase": entry["phase"],
        "items": entry["items"],
        "path": f"{role.lower()}/",
        "packetSha256": entry["packetSha256"],
        "htmlSha256": sha(target),
    })

public = {
    "schemaVersion": "stage211-qualification-pages-v1",
    "resolutionAggregateSha256": resolution["aggregateSha256"],
    "stage206CompatibilityManifestSha256": resolution["stage206CompatibilityManifestSha256"],
    "roles": records,
}
(DEST / "manifest.json").write_text(json.dumps(public, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": "PASS", "roles": len(records), "destination": str(DEST)}, ensure_ascii=False))
