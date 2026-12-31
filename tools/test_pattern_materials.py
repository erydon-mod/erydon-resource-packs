"""Keep both finishes continuous at the four herringbone tile boundaries."""
import unittest
from pathlib import Path

from PIL import Image


class HerringboneJoints(unittest.TestCase):
    def test_corner_height_and_finish(self):
        for tier in ("32x", "64x"):
            root = Path(__file__).resolve().parents[1] / "packs" / tier / "assets/minecraft/textures/optifine/ctm"
            stones = sorted(root.glob("*_herringbone_bronze"))
            self.assertEqual(27, len(stones))
            for bronze in stones:
                grout = bronze.with_name(bronze.name.removesuffix("bronze") + "grout")
                for index in (13, 16, 31, 34):
                    with self.subTest(tier=tier, stone=bronze.name, index=index):
                        for folder in (bronze, grout):
                            for tile, x in ((index, -1), (index+1, 0)):
                                with Image.open(folder / f"{tile}_n.png") as normal:
                                    self.assertEqual(normal.getpixel((x, -1))[3], 245)
                                with Image.open(folder / f"{tile}_s.png") as specular:
                                    self.assertEqual(specular.getpixel((x, -1))[1] >= 230, folder == bronze)
