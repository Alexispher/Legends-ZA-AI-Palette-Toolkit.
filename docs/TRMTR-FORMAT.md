# TRMTR conversion and material editing
Observed schema: TRMTR { Field_00:uint; Materials:[TRMaterial] }, root_type TRMTR. Use the matching Lumiose Toolkit schema, not a guessed schema. Locate tools using the original discovery command:
```powershell
Get-ChildItem "C:\Tools\LumioseToolkit\Lumiose Toolkit" -Recurse -File | Where-Object { $_.Name -match 'flatc|trmtr|schema|convert|\.fbs$' } | Select-Object FullName
```
Use Convert-TRMTR.ps1 Export and Import with separate empty output directories. The commands are reconstructed and require local validation. Check the output extension produced by the schema; never assume it. Export the rebuilt binary again and compare JSON using compare_materials.py. First perform an unchanged round trip and test it before editing. Preserve unknown fields, textures, shaders and samplers.
Inspect body_b and body_a_00, BaseColor, ShadowingColor, BaseColorLayer1–4 and ShadowingColorLayer1–4. Layer meanings vary across forms. Recorded numerical examples are in examples/palettes/observed-material-values.json. Do not equate normalized shader parameters with sRGB hex or apply one layer mapping universally.
Use edit_material_json.py with a list of explicit path/expected/value objects after inspecting the actual JSON. Paths are arrays of keys and indices; do not guess indices. Compare all changes before rebuilding. This is a guarded JSON editor, not a native TRMTR parser.
