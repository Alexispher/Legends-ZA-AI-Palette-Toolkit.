# PowerShell and JSON examples

These are reconstructed, portable examples based on the Red Shiny Garchomp workflow, not verbatim recovered command history. Run them against your own extracted assets.

```powershell
.\examples\powershell\inspect-assets.ps1 -Extracted 'C:\Games\ZA_Modding\Extracted'
.\examples\powershell\inspect-material-json.ps1 -Json '.\material.json'
.\examples\powershell\inspect-package.ps1 -Zip '.\Red Shiny Garchomp (Emulator).zip'
```

The original workflow used the Lumiose Toolkit Trinity schema at `tools\schemas\trinity\trmtr.fbs`. Observed fields included Shader, Textures, Samplers, FloatParams, LightParams, Vec4fParams, IntParams and Materials. BaseColorLayer and ShadowingColorLayer entries were inspected across Mega variants. PowerShell may display decimal commas under some locales; JSON numeric syntax requires decimal points.

The semantic palette JSON is an illustrative specification for AI agents and mask-based recoloring, not a native material file. Exact native values and layer assignments must be recovered from each exported material.

## Failed experiment
A binary reference substitution from pm0445_00_00_body_a_lym.bntx to pm0445_00_00_body_a_shn.bntx was attempted with a backup. Loading failures followed. Restoring the original reference and removing the custom texture yielded a working material-only package. Do not repeat blind binary substitutions as a recommended workflow.

## Packaging
The successful package contained eight rare TRMTR files, romfs/arc/data.trpfd and za_mod_info.json. Generate index and metadata using the toolkit, rather than hand-editing them. The normal icon suffix is _0 and shiny suffix _1. Inspect the archive before installing.
