param([Parameter(Mandatory=$true)][string]$Zip)
Add-Type -AssemblyName System.IO.Compression.FileSystem
$archive = [IO.Compression.ZipFile]::OpenRead((Resolve-Path -LiteralPath $Zip).Path)
try { $archive.Entries | Select-Object FullName, Length } finally { $archive.Dispose() }
Get-FileHash -LiteralPath $Zip -Algorithm SHA256
