# Game validation
Test with Lumiose Toolkit 2.1.0 and game 2.0.2 as the observed baseline, not a universal compatibility promise. Title ID 0100F43008C44000.
Package through the toolkit. Expected observed layout: Red Shiny Garchomp/romfs/ik_pokemon/data/<species>/<form>/<form>_rare.trmtr (filename includes species prefix), romfs/arc/data.trpfd, za_mod_info.json. Inspect ZIP before extracting. Install the mod folder under %APPDATA%\Ryujinx\mods\contents\0100F43008C44000, preserving existing mods; use a new folder or back up the existing version. Do not overwrite saves.
Check logs with Inspect-RyujinxLogs.ps1. Enabled mod and replaced files confirm loading, not correctness. Test all eight variants, evolution, both Megas, Alpha appearance, attacks, normal controls and HUD icons. Record failures and compare with mod disabled. In-game visual observations cover all eight variants; normal regression and icon import remain pending. Intermittent combat behavior was not isolated.

## Real package acceptance checklist
1. Record game version, toolkit version, original hashes and baseline screenshots with mods disabled. Use the known-good rare material, not the debug SHN experiment.
2. Inspect the new species with python tools/trmtr_binary.py pokemon_rare.trmtr --inspect. Supply actual rare TRMTR and matching original BNTX; unsupported layout must stop editing. Synthetic tests demonstrate new material names only, not compatibility with a different schema or species.
3. Apply hash-bound plan to a separate file, preview in toolkit. Import validated PNGs into matching shiny BNTX; compare original and imported dimensions, format and mip count.
4. Export through Lumiose Toolkit using the exact game version. Require its real romfs/arc/data.trpfd and za_mod_info.json; do not fabricate them. Stage with package_mod.py and verify every manifest hash. The packager does not prove index semantics. Keep backup and manifest outside the installed payload.
5. Install under the title ID in a separate mod directory; disable conflicting mods. Verify log reports enabled mod and replaced files. Test shiny model, normal control, attacks, evolution and Mega where applicable. Inspect party, HUD and battle notification icons. Record screenshots and any crashes.
6. Disable test mod and restart; verify original colors/icons and combat return. Compare original hashes. Never publish game assets.

CI evidence: workflow Tests #5 on b4e9229206e97218889e0a83bee34623e148f557 succeeded; pytest 8 passed, 17 skipped in 0.06s. See https://github.com/Alexispher/Legends-ZA-AI-Palette-Toolkit./actions/runs/51164327595 . No other species binary was present in local fixtures. Real package and HUD validation remain manual.
