param([Parameter(Mandatory=$true)][string]$Source,[Parameter(Mandatory=$true)][string]$Backup)
$ErrorActionPreference='Stop'
if(Test-Path -LiteralPath $Backup){throw 'Backup already exists'}
Copy-Item -LiteralPath $Source -Destination $Backup
if((Get-FileHash -LiteralPath $Source).Hash -ne (Get-FileHash -LiteralPath $Backup).Hash){throw 'Backup verification failed'}
Get-FileHash -LiteralPath $Backup
