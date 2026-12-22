param(
 [Parameter(Mandatory=$true)][ValidateSet('Export','Import')][string]$Mode,
 [Parameter(Mandatory=$true)][string]$Toolkit,
 [Parameter(Mandatory=$true)][string]$InputFile,
 [Parameter(Mandatory=$true)][string]$OutputDirectory
)
$ErrorActionPreference='Stop'
$flatc=Join-Path $Toolkit 'tools\flatc\flatc.exe'
$schema=Join-Path $Toolkit 'tools\schemas\trinity\trmtr.fbs'
foreach($p in @($flatc,$schema,$InputFile)){if(!(Test-Path -LiteralPath $p -PathType Leaf)){throw "Missing: $p"}}
$source=(Resolve-Path -LiteralPath $InputFile).Path
New-Item -ItemType Directory -Path $OutputDirectory -Force | Out-Null
$out=(Resolve-Path -LiteralPath $OutputDirectory).Path
if([IO.Path]::GetDirectoryName($source) -eq $out){throw 'Use a separate output directory'}
if(Get-ChildItem -LiteralPath $out -Force){throw 'Output directory must be empty'}
if($Mode -eq 'Export'){ & $flatc -t --strict-json --raw-binary -o $out $schema -- $source }
else { & $flatc -b -o $out $schema $source }
if($LASTEXITCODE -ne 0){throw "flatc failed: $LASTEXITCODE"}
$files=@(Get-ChildItem -LiteralPath $out -File)
if($files.Count -ne 1 -or $files[0].Length -eq 0){throw 'Unexpected conversion output'}
$files | Select-Object FullName,Length
$files | Get-FileHash -Algorithm SHA256
