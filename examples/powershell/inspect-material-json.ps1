# Read JSON exported using the matching Trinity schema/tool.
param([Parameter(Mandatory=$true)][string]$Json)
$data = Get-Content -LiteralPath $Json -Raw | ConvertFrom-Json
foreach ($material in $data.Materials) {
    $material | ConvertTo-Json -Depth 100
}
# Inspect BaseColorLayer*, ShadowingColorLayer*, Textures and Vec4fParams.
# Do not assume field layouts or layer assignments are identical across forms.
