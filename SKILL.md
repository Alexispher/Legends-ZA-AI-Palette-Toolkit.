---
name: legends-za-ai-recolor
description: Controlled AI-assisted recoloring of Pokemon Legends Z-A assets.
---
# Recoloring protocol
1. Inspect original asset, variant, dimensions, alpha, format, material dependencies and game version. Back up originals and record SHA-256.
2. Prefer existing rare TRMTR material parameters when they control the desired colors. Do not invent texture references or edit normal variants unless requested.
3. Define semantic regions, target colors and protected regions. Ask about ambiguous regions.
4. Use generative AI as a reference or candidate editor, never as proof of pixel fidelity. Preserve pose, crop, silhouette, eyes, teeth, outlines and lighting. Reject redraws.
5. For PNG icons, use explicit grayscale masks and deterministic recoloring when possible. Restore original alpha; preserve pixels outside authorized masks. Inspect edges at native scale and magnified.
6. Validate dimensions, alpha, protected pixels and format metadata. Import through the appropriate toolkit; do not rename PNG as BNTX.
7. Package only required changes and tool-generated metadata/index. Test one variant at a time, then all variants and normal controls. Record game/tool versions and failures. Roll back on crashes.
8. Never claim untested compatibility. Distinguish preview, import, launch and in-game tests.

## Required technical references
Read docs/TRMTR-FORMAT.md, docs/BNTX-FORMAT.md, docs/GAME-VALIDATION.md and docs/TROUBLESHOOTING.md before modifying assets. Use examples/palettes/observed-material-values.json only as observations, never universal defaults. Perform an unchanged flatc round trip, inspect the actual schema and compare semantic JSON before and after edits. Use explicit paths and expected original values; never guess layer assignments. Keep source and output separate. Use independent icon validation for AI candidates. Do not claim native binary support or test results not demonstrated.

## Tested local pipeline
From repository root, install Python dependencies with `python -m pip install -r requirements.txt pytest`.
1. Run `python tools/trmtr_binary.py "pokemon_rare.trmtr" --inspect`. Select a discovered plan and change only RGB; save as edit.json. examples/edit.json is specific to the debug Garchomp hash, not a universal palette. Never reuse offsets or hashes across files.
2. Run `python tools/trmtr_binary.py pokemon_rare.trmtr --plan edit.json --output edited.trmtr`. Keep original untouched. Unsupported schema or mismatched hash must stop the process. Preview in Lumiose Toolkit.
3. Export original PNG icons, prepare same-name RGBA candidates and grayscale masks. Run `python -m tools.batch_icons originals candidates masks validated_icons`. Import validated PNGs into matching shiny BNTX via Lumiose Toolkit. Run `python tools/bntx_validator.py imported.bntx` on each imported texture. Never substitute body texture references blindly.
4. Export the mod with toolkit-generated index and metadata. Run `python -m tools.package_mod pokemon_rare.trmtr edit.json edited.trmtr toolkit_export new_mod` using the actual original rare filename. This stages one material and optional imported shiny BNTX, copies the original to backup, and records payload hashes. It does not generate or semantically validate the proprietary index. Keep backup and manifest outside the installed romfs. Never publish proprietary files.
5. Test separately in emulator; disable conflicting mods and compare normal colors, shiny appearance, attacks and HUD. Do not claim other species or game compatibility without testing.
Local tests: `ZA_FIXTURES=/mnt/data python -m pytest -q` (PowerShell: `$env:ZA_FIXTURES='/mnt/data'; python -m pytest -q`). Without fixtures, real-asset tests skip. CI runs asset-free tests. Packaging tests use real TRMTR and synthetic metadata, not a game-ready index.
