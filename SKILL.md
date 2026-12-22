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
