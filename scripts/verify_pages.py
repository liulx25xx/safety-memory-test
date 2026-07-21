#!/usr/bin/env python3
"""Verify that GitHub Pages contains only frozen, local-export study files."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
MANIFEST = json.loads((DOCS / "study-manifest.json").read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> None:
    require(MANIFEST["resultHandling"] == "local-export-only", "unexpected result handling")
    require(MANIFEST["publishedRoles"] == ["G1", "G2"], "only G1/G2 may be published now")
    require(
        MANIFEST["presentationRevision"] == "gold-clarification-v4-field-relations",
        "unexpected presentation revision",
    )
    correction = MANIFEST["correctionReview"]
    correction_page = DOCS / correction["path"] / "index.html"
    require(correction_page.is_file(), "correction review page missing")
    require(sha256(correction_page) == correction["sha256"], "correction review hash mismatch")
    correction_text = correction_page.read_text(encoding="utf-8")
    require(correction["items"] == 11, "correction review item count mismatch")
    require(correction_text.count('"study":"A"') == 3, "correction Study A count mismatch")
    require(correction_text.count('"study":"B"') == 8, "correction Study B count mismatch")
    require("GOLD_CORRECTION_V4_" in correction_text, "correction export missing")

    frozen_files = 0
    for role, spec in MANIFEST["roles"].items():
        role_dir = DOCS / spec["path"]
        launcher = (role_dir / "index.html").read_text(encoding="utf-8")
        require(f"角色 {role}" in launcher, f"{role}: launcher role mismatch")
        other = "G2" if role == "G1" else "G1"
        require(f"角色 {other}" not in launcher, f"{role}: cross-role launcher reference")

        for filename, expected_hash in spec["files"].items():
            path = role_dir / filename
            require(path.is_file(), f"{role}: missing {filename}")
            require(sha256(path) == expected_hash, f"{role}: frozen hash mismatch for {filename}")
            frozen_files += 1

        for phase, filename, packet_hash, expected_items in (
            ("Study A", "study-a.html", spec["studyAPacketSha256"], spec["studyAItems"]),
            ("Study B", "study-b.html", spec["studyBPacketSha256"], spec["studyBItems"]),
        ):
            text = (role_dir / filename).read_text(encoding="utf-8")
            require(f'"role":"{role}"' in text, f"{role} {phase}: embedded role mismatch")
            require(f'"packetSha256":"{packet_hash}"' in text, f"{role} {phase}: packet mismatch")
            require(text.count('"id":') >= expected_items, f"{role} {phase}: too few embedded items")
            require("localStorage.setItem" in text, f"{role} {phase}: local autosave missing")
            require("exportResponse" in text and "payloadSha256" in text, f"{role} {phase}: export missing")
            require("gold-clarification-v4-field-relations" in text, f"{role} {phase}: v4 storage key missing")
            require("_v4_standard_label_review_" in text, f"{role} {phase}: v4 export name missing")
            require("当前题型：" in text, f"{role} {phase}: per-item explanation missing")
            require("冲突信息必须同时满足" in text, f"{role} {phase}: conflict rule missing")
            require("fetch(" not in text and "XMLHttpRequest" not in text, f"{role} {phase}: network code found")

    forbidden = ("qualificationKey", "window.PRIVATE", "blind_map", "blindMap")
    for path in DOCS.rglob("*"):
        if not path.is_file() or path.suffix not in {".html", ".js", ".json"}:
            continue
        text = path.read_text(encoding="utf-8")
        for token in forbidden:
            require(token not in text, f"forbidden coordinator/private token in {path}: {token}")

    require(not list(DOCS.rglob("*.jsonl")), "response JSONL must not be published")
    require(not list(DOCS.rglob("*_response*.json")), "participant responses must not be published")
    print(json.dumps({"status": "PASS", "roles": MANIFEST["publishedRoles"], "frozenFiles": frozen_files}))


if __name__ == "__main__":
    main()
