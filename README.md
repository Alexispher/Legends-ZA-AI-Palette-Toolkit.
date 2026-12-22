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
