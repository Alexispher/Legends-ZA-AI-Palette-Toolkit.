# Legends Z-A AI Palette Toolkit

**Change the colors. Preserve the identity.**

An open-source toolkit and practical guide for AI-assisted recoloring in Pokémon Legends: Z-A. Focused on shiny palettes, TRMTR materials, BNTX textures and Pokémon icons.

## Start here
- [Agent skill](SKILL.md)
- [Step-by-step workflow](docs/WORKFLOW.md)
- [Red Shiny Garchomp case study](docs/GARCHOMP-CASE-STUDY.md)
- [Generative AI prompt](prompts/icon-recolor.md)
- [Contributing](CONTRIBUTING.md)

## PNG recoloring prototype
Requires Python and Pillow. Export a PNG using your own asset tools and prepare a grayscale mask of the region to edit.
```sh
python -m pip install -r requirements.txt
python tools/recolor.py original.png mask.png recolored.png --color C91F36
python -m unittest discover -s tests
```
White mask pixels receive the target color with luminance modulation; black pixels are protected. Alpha is preserved. This prototype does not automatically segment images, edit TRMTR/BNTX binaries or guarantee in-game compatibility.

## Status
Material recoloring has been observed in-game on the Garchomp family including both Mega forms. Icon import and full regression testing remain pending. Python prototype and synthetic tests are supplied but not yet independently executed. See the case study for limitations.

## License
MIT applies to original project code and documentation only. No game assets, ROMs or keys are distributed. Unofficial fan project, not affiliated with Nintendo, Game Freak or The Pokémon Company.

## Native material workflow (experimental)
- [TRMTR conversion and JSON editing](docs/TRMTR-FORMAT.md)
- [PowerShell examples](examples/README.md)
- [Recovered material values](examples/palettes/observed-material-values.json)
- [BNTX icon workflow](docs/BNTX-FORMAT.md)
- [Game validation](docs/GAME-VALIDATION.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Material analysis prompt](prompts/material-analysis.md)

New conversion, backup, JSON editing, comparison, icon validation and log inspection scripts are experimental and have not been run against the actual game files. Native BNTX editing, automated package installation, batch icon processing and complete regression tests remain pending.

## Tested local pipeline
From repository root, install Python dependencies with `python -m pip install -r requirements.txt pytest`.
1. Run `python tools/trmtr_binary.py "pokemon_rare.trmtr" --inspect`. Select a discovered plan and change only RGB; save as edit.json. examples/edit.json is specific to the debug Garchomp hash, not a universal palette. Never reuse offsets or hashes across files.
2. Run `python tools/trmtr_binary.py pokemon_rare.trmtr --plan edit.json --output edited.trmtr`. Keep original untouched. Unsupported schema or mismatched hash must stop the process. Preview in Lumiose Toolkit.
3. Export original PNG icons, prepare same-name RGBA candidates and grayscale masks. Run `python -m tools.batch_icons originals candidates masks validated_icons`. Import validated PNGs into matching shiny BNTX via Lumiose Toolkit. Run `python tools/bntx_validator.py imported.bntx` on each imported texture. Never substitute body texture references blindly.
4. Export the mod with toolkit-generated index and metadata. Run `python -m tools.package_mod pokemon_rare.trmtr edit.json edited.trmtr toolkit_export new_mod` using the actual original rare filename. This stages one material and optional imported shiny BNTX, copies the original to backup, and records payload hashes. It does not generate or semantically validate the proprietary index. Keep backup and manifest outside the installed romfs. Never publish proprietary files.
5. Test separately in emulator; disable conflicting mods and compare normal colors, shiny appearance, attacks and HUD. Do not claim other species or game compatibility without testing.
Local tests: `ZA_FIXTURES=/mnt/data python -m pytest -q` (PowerShell: `$env:ZA_FIXTURES='/mnt/data'; python -m pytest -q`). Without fixtures, real-asset tests skip. CI runs asset-free tests. Packaging tests use real TRMTR and synthetic metadata, not a game-ready index.
