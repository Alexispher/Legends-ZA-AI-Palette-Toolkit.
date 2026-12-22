# Reconstructed example based on the original workflow; read-only.
param([Parameter(Mandatory=$true)][string]$Extracted)
$ids = 'pm0443','pm0444','pm0445'
foreach ($id in $ids) {
    $root = Join-Path $Extracted "ik_pokemon\data\$id"
    Get-ChildItem -LiteralPath $root -Recurse -File |
        Where-Object { $_.Name -like '*_rare.trmtr' -or $_.Name -like '*_1.bntx' } |
        Select-Object FullName, Length
}
