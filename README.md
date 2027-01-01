# ERYDON Resource Packs

Version 1.8.0 contains the unified optional resource packs for ERYDON,
ERYDON Themelios, and Daedalon:

| ERYDON 32x Resource Pack | ERYDON 64x Resource Pack |
| --- | --- |
| ![ERYDON 32x Resource Pack logo](docs/branding/erydon-32x-logo.gif) | ![ERYDON 64x Resource Pack logo](docs/branding/erydon-64x-logo.gif) |
| `packs/32x`: detailed 32x artwork | `packs/64x`: detailed 64x PBR artwork |

Both resolutions are maintained together on `main` in the
[public source repository](https://github.com/erydon-mod/erydon-resource-packs).
Report problems through [GitHub Issues](https://github.com/erydon-mod/erydon-resource-packs/issues).
GitHub hosts source only: no GitHub Releases, release ZIP uploads or release
tags are published here. Release ZIPs are generated from source and are not
tracked in Git.

## Compatibility

Both packs work with any compatible subset of the three mods. The mods contain
their own native 16x resources, so neither optional pack is required.
The single shared 64x overlay colour, normal, and specular set is supplied by
the family mods and is deliberately not overridden by either resource-pack ZIP.

The default build targets Minecraft 1.20.1 through 1.21.1 (formats 15–34).
The shared modern build covers resource formats 75.0 through 104.0.
Use one resolution from the directory for your game version. The ZIP names
are identical in both directories. Keep them separate when downloading.

| Minecraft | Resource format | Pack directory |
| --- | --- | --- |
| 1.20.1 and 1.21.1 | 15 and 34 | `dist/` |
| 1.21.11 | 75.0 | `dist/modern/` |
| 26.2 | 88.0 | `dist/modern/` |
| 26.3 | 97.1 | `dist/modern/` |
| 26.4.1 | 104.0 | `dist/modern/` |

The `compat3` filename component and pack marker identify family compatibility
generation 3 independently from this pack's semantic release version.
The asset format remains at generation 2. Use matching compat3 packs and mods
together because compat2 packs store their connected texture rules elsewhere.
Deduplicated ZIPs require resolver-capable ERYDON family mod builds with the
matching family generation. A LabPBR-compatible shader is needed for the full
material effect.

## Synapheia rules

These packs replace ERYDON rules under `assets/minecraft/synapheia/erydon/`.
Themelios reads its own native rules under `assets/minecraft/synapheia/themelios/`.
Higher-resolution artwork still uses the existing block atlas and texture paths.
When migrating custom packs, move only the corresponding `.properties` files
from `assets/minecraft/optifine/ctm/` or its `themelios/` subfolder. Preserve
relative paths and remove any old copies of the migrated rules so external
connected-texture engines cannot discover them.

## Validate and build

The validation workflow uses Python 3.13 and Pillow 12.1.1. Select that Python
interpreter as `python`, activate a virtual environment if used, then run these
commands from the repository root:

```sh
python -m pip install -r requirements.txt
python -B -m unittest discover -s tools -p "test_*.py" -v
python -B tools/extend_daedalon_repeat_surfaces.py
python tools/build_packs.py --output-dir dist
```

The final command creates both deterministic, deduplicated release ZIPs:

- `dist/ERYDON-Collection-32x-compat3-v1.8.0.zip`
- `dist/ERYDON-Collection-64x-compat3-v1.8.0.zip`

It also writes `resource-pack-build-report.json` and
`RESOURCE_PACK_SHA256SUMS.txt` in `dist/`. It builds each ZIP twice and requires exact
byte equality, validates the committed deduplication plans, compares every
packaged logical path with physical source bytes, checks CTM layout and
properties, and verifies the sources remain unchanged. It requires the
deduplicated ZIP to be smaller than its physical control and reports the
difference from the historical release artifact where a comparison is available.

### Minecraft 1.21.11 through 26.4.1

After the default build, run both commands from this same checkout.

```sh
python -B tools/build_packs.py --output-dir dist --target modern
python -B tools/compare_targets.py dist --target modern
```

The second build uses `dist/modern/` with the same recognised filenames,
marker and artwork. It declares the supported client format range,
namespaces the block atlas sources and preserves the PBR filter. The separate
item atlas and client item definitions come from Minecraft and the mods.
The shared overlay sprites and their atlas entries also come from the mods.
The comparison resolves virtual aliases and checks every path and byte,
allowing only the expected metadata, atlas and README transformations.

To reproduce the earlier 26.4.1-only archives in `dist/26.4.1/`, use
`--target 26.4.1` in place of `--target modern` in both commands.
The shared modern pair replaces those archives for normal use.

Use `--no-texture-dedupe` with the build command to create non-aliased physical
fallback ZIPs for matching compat3 builds. This writes the same release filenames, so
use a separate output directory when retaining both modes.

The authored `packs/` directories are source material. Build installable ZIPs
with this tool instead of directly zipping those directories. Place a finished
ZIP in Minecraft's `resourcepacks` folder and enable it above general-purpose
packs that override the same resources. Leave the ZIP compressed.

## Updating source artwork

Run `python tools/refresh_texture_dedupe_plans.py` after intentionally changing
physical PNG sources, then review and commit the generated plans. The build
report uses the committed historical baseline to show how archive size changes
as artwork is added or optimised.

Daedalon OBJ material sheets use two exact horizontal copies of the established
6x6 repeat surface so placed models can select a safe tile origin from world
position. After replacing a square `statue_spartan_promachos_*` source, run
`python tools/extend_daedalon_repeat_surfaces.py --write`, then run it once more
without `--write` before refreshing the deduplication plans.

## Licence

This repository is source-available under Oliver's restricted licence. It is
not open-source material; see [LICENSE](LICENSE). Public source access does not
change the existing licence terms. Each pack retains its `LICENSE.txt`.
Branding provenance and artwork slots are documented in [BRANDING.md](BRANDING.md).
