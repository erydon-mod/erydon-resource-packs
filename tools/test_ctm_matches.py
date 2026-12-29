"""Check actual block matches as well as the pack builder's tile-path checks."""
import re
import unittest
from pathlib import Path


PACKS = Path(__file__).resolve().parents[1] / "packs"


def properties(path: Path) -> dict[str, str]:
    # Like Java Properties.load(InputStream), join continued matchBlocks lines.
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise ValueError(f"Unexpected UTF-8 BOM in {path}")
    text = re.sub(r"\\\r?\n[ \t]*", " ", raw.decode("latin-1"))
    return {key.strip(): value.strip() for line in text.splitlines()
            if "=" in line and not line.lstrip().startswith(("#", "!"))
            for key, value in [line.split("=", 1)]}


class ConnectedTextureMatchesTest(unittest.TestCase):
    def test_material_rules_cover_stairs_and_walls_in_both_packs(self):
        by_tier = {}
        for tier in ("32x", "64x"):
            root = PACKS / tier / "assets/minecraft/synapheia/erydon"
            matches = by_tier[tier] = {}
            covered = set()
            for path in root.rglob("*.properties"):
                rule = properties(path)
                ids = frozenset(rule["matchBlocks"].split())
                self.assertTrue(ids, path)
                self.assertTrue(all(block.startswith("erydon:") for block in ids), path)
                matches[path.relative_to(root)] = ids
                for block in ids:
                    self.assertNotRegex(block, r"_(herringbone|weave)_(bronze|grout)_alcove_georgian$", path)
                material = path.parent.name
                prefix = "erydon:" + material
                if not material.endswith(("_hewn", "_rusticated")) or prefix + "_block" not in ids:
                    continue
                self.assertTrue({prefix + "_stairs", prefix + "_wall"} <= ids, path)
                self.assertEqual("repeat", rule["method"], path)
                self.assertEqual("all", rule["faces"], path)
                self.assertEqual(("6", "6"), (rule["width"], rule["height"]), path)
                self.assertEqual([f"textures/optifine/ctm/{material}/{i}" for i in range(36)],
                                 rule["tiles"].split(), path)
                covered.add(material)
            stones = {p.name.removesuffix("_hewn") for p in root.glob("*_hewn") if p.is_dir()}
            self.assertEqual(27, len(stones))
            self.assertEqual({f"{stone}_{finish}" for stone in stones
                              for finish in ("hewn", "rusticated")}, covered)
        self.assertEqual(by_tier["32x"].keys(), by_tier["64x"].keys())
        for path, ids in by_tier["32x"].items():
            self.assertEqual(ids, by_tier["64x"][path], path)
