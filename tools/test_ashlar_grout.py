"""Keep the 64x Ashlar height and gloss maps registered to their painted joints."""
import unittest
from pathlib import Path

from PIL import Image


CTM = Path(__file__).resolve().parents[1] / "packs/64x/assets/minecraft/textures/optifine/ctm"

# First pixel of each continuous two-pixel joint, measured on the 384px colour repeat.
# Negative starts wrap across the last and first tile rows.
STANDARD = (-1, 32, 64, 95, 128, 160, 191, 224, 256, 287, 320, 351)
ALTERNATE = (-1, 32, 64, 95, 128, 159, 191, 224, 256, 287, 320, 352)
SELENEPHOS = (-2, 31, 63, 94, 127, 158, 191, 224, 256, 287, 320, 352)


def painted_joints(stone):
    """Yield the two lines of samples for each bed and each staggered joint."""
    beds = STANDARD
    if stone in {"latmion", "kelastrion", "psamatheon", "striatus"}:
        beds = ALTERNATE
    elif stone == "selenephos":
        beds = SELENEPHOS

    for row, (top, bottom) in enumerate(zip(beds, beds[1:] + (384 + beds[0],))):
        yield [(x, y % 384) for y in (top, top + 1) for x in range(384)]
        for column in range(6):
            left = 64 * column + (19 if row % 2 else 51)
            # Several painted joints sit one pixel either side of the regular grid.
            if beds == STANDARD and column == 1 and row in (6, 8):
                if not (stone == "etruscus" and row == 6):
                    left -= 1
            if beds != STANDARD and stone != "psamatheon" and column == 4 and row in (0, 2):
                left -= 1
            if stone == "aterzon" or (stone == "selenephos" and column >= 3):
                left += 1
            yield [(x, y) for x in (left, left + 1) for y in range(top + 2, bottom)]


def channel(directory, suffix, component):
    result = bytearray(384 * 384)
    for tile in range(36):
        with Image.open(directory / f"{tile}{suffix}.png") as image:
            pixels = image.getchannel(component).tobytes()
        for y in range(64):
            offset = (64 * (tile // 6) + y) * 384 + 64 * (tile % 6)
            result[offset:offset + 64] = pixels[y * 64:(y + 1) * 64]
    return result


class AshlarGroutTest(unittest.TestCase):
    def test_two_pixel_recesses_follow_each_stones_painted_joints(self):
        directories = sorted(CTM.glob("*_ashlar"))
        self.assertEqual(len(directories), 27)
        for directory in directories:
            stone = directory.name.removesuffix("_ashlar")
            with self.subTest(stone=stone):
                height = channel(directory, "_n", "A")
                gloss = channel(directory, "_s", "R")
                colour = channel(directory, "", "G")
                # Striatus has its own higher-gloss finish.
                gloss_limit = 100 if stone == "striatus" else 25
                self.assertEqual(height.count(255), 384 * 384 - 13536)
                for joint in painted_joints(stone):
                    sample = [y * 384 + x for x, y in joint]
                    self.assertTrue(all(height[i] == 245 for i in sample), joint[0])
                    self.assertLess(sum(colour[i] for i in sample) / len(sample), 45, joint[0])
                    self.assertLess(sum(gloss[i] for i in sample) / len(sample), gloss_limit, joint[0])
