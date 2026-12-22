# Z-A workflow
Use your own legally obtained game assets and Lumiose Toolkit. The observed workflow used Toolkit 2.1.0 and game 2.0.2.
## Materials
Inspect the original normal and rare TRMTR files and existing BNTX references. Change only intended material parameters. Preserve unknown fields. Preview every form. Export a minimal mod and test with other mods disabled.
## Icons
Export each shiny icon as PNG. Keep exact filename, canvas, pose and alpha. Draw a grayscale mask per semantic region; white means fully editable, black means protected. Use the supplied Python tool or an AI candidate followed by validation. Import PNG/DDS into the corresponding original BNTX through the toolkit. Verify dimensions, compression and mip count against the source. Rebuild the package and test HUD, party and battle views.
## Troubleshooting
White models or crashes: restore original references, isolate one material, rebuild index with the toolkit. Incorrect colors: inspect masks rather than globally shifting hue. Combat issues: compare identical encounters with and without the mod; do not infer causation from timing alone.
