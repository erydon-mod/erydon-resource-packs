"""Compare the installed logical contents of the Collection platform builds."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from build_packs import EXACT_TARGET, MODERN_TARGET, REPO_ROOT, TIERS, target_overrides
from texture_dedupe import logical_container_view, read_container


def logical(path: Path) -> dict[str, bytes]:
    _, entries = read_container(path)
    return logical_container_view(entries, str(path))


def verify(output: Path, tier: str, target: str = EXACT_TARGET) -> dict:
    name = TIERS[tier]
    old = logical(output / name)
    new = logical(output / target / name)
    root = REPO_ROOT / "packs" / tier
    platform = target_overrides(root, target)
    if old.keys() != new.keys():
        raise ValueError(f"{tier} path mismatch: {sorted(old.keys() ^ new.keys())[:5]}")
    for path, value in platform.items():
        if old[path] != (root / path).read_bytes() or new[path] != value:
            raise ValueError(f"{tier} wrong platform metadata: {path}")
    # Keep a platform-independent fingerprint of all other paths, including
    # every virtual alias, model, tier-specific PBR sidecar and Synapheia rule.
    digest = hashlib.sha256()
    for path in sorted(old.keys() - platform.keys()):
        if old[path] != new[path]:
            raise ValueError(f"{tier} content mismatch: {path}")
        digest.update(path.encode("utf-8") + b"\0")
        digest.update(hashlib.sha256(new[path]).digest())
    return {"tier": tier, "logical_files": len(old), "platform_files": sorted(platform),
            "shared_content_sha256": digest.hexdigest()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--target", choices=[EXACT_TARGET, MODERN_TARGET], default=EXACT_TARGET)
    args = parser.parse_args()
    for tier in TIERS:
        print(json.dumps(verify(args.output_dir, tier, args.target), sort_keys=True))
