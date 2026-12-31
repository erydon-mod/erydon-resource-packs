# Portorium branding

The polished stone plaques, metal inlays and Cinzel lettering form the shared
ERYDON family branding.

Use the full name plaque wherever someone could first encounter a mod or pack.
This includes project lists on CurseForge and Modrinth. For square slots, use
the approved full logo with transparent padding so both ends remain visible.
Keep the distinct 32x and 64x lettering on the resource packs.

Reserve the emblem for places the user can reach only after seeing the
product identified. Allow a rare exception if the full logo would genuinely
be lost at the displayed size. Check the actual crop and try a better fit
first. Keep a readable name alongside the artwork wherever possible.

## Written names

Use **ERYDON**, **ERYDON Themelios**, **ERYDON Daedalon** and
**ERYDON Metrakron** for official mod names, listings and full titles.
Themelios, Daedalon and Metrakron may be shortened in descriptive prose.
Always write ERYDON in capitals. Pack names are **ERYDON 32x Resource Pack**
and **ERYDON 64x Resource Pack**. **ERYDON Collection** refers to the whole
family of mods and resource packs.

The approved plaque artwork retains its engraved capital-letter typography.
Written names follow the convention above. Technical mod IDs, namespaces,
commands, URLs and artifact filenames retain their existing spelling and case.

Oliver owns the source photograph of real Portoro marble. GPT was used to
upscale that photograph; it was not generated as a new stone texture. Oliver
confirmed this provenance on 13 September 2026. The approved plaque geometry,
lettering and lighting were assembled and rendered in Blender with Codex
assistance. Exported images retain the approved appearance and texture crops.

Lettering uses Cinzel SemiBold by the Cinzel Project Authors (Natanael Gama),
under the SIL Open Font License 1.1: https://github.com/NDISCOVER/Cinzel.
These branding exports contain rendered lettering, not an embedded font file.
Existing repository asset licences and third-party notices continue to apply.

Creative-tab animation uses transparent 64-pixel square PNG frames and one
Minecraft tick per frame, without interpolation. GUI logos use a filtered
20-fps sheet drawn only while the relevant menu is visible. Mod Menu icons
and resource-pack selection icons use static square PNGs.

## Resource-pack README artwork

The README uses the approved animated web logos supplied by Oliver in the
ERYDON logo integration pack:

- `docs/branding/erydon-32x-logo.gif` is an exact copy of
  `erydon-32x-logo-web-black.gif`.
- `docs/branding/erydon-64x-logo.gif` is an exact copy of
  `erydon-64x-logo-web-black.gif`.

These documentation GIFs retain their original frames and metadata without
conversion or re-encoding. They do not replace either pack's static `pack.png`
selection icon or the existing animated PNG emblems used by the family mods.
The Portoro and Cinzel provenance above and the existing restricted licence
continue to apply.

## Branding validation

Check the logo at its displayed size, including in lists. Treat Mod Menu and
the resource-pack selector as possible first encounters. Animate both full
logos and emblems wherever supported. Use a still only for static displays.
Preserve aspect ratio and timing. Current asset hashes verify the shipped
files. Review the choice of artwork separately using the rule above.
Use purpose-sized 8-bit runtime exports and keep full-resolution masters
outside runtime resource directories. Documentation GIFs stay in `docs/branding`.

Run `python -B tools/audit_branding.py` for the portable source audit. Its
`config/branding-assets.json` records approved hashes, dimensions, frame counts,
timing and consumers. Update that contract only when deliberately replacing an
approved export; never resize an entire animation atlas as if it were one frame.
The matching `tools/test_branding.py` checks rejection of damaged, mistimed,
unreferenced or oversized branding assets. Gradle source/resource checks run
these gates automatically; resource-pack CI runs the same source audit.
