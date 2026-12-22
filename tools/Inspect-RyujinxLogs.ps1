param([string]$LogDirectory='C:\Emulators\Ryujinx\publish\Logs')
$log=Get-ChildItem -LiteralPath $LogDirectory -Filter '*.log' -File | Sort-Object LastWriteTime -Descending | Select-Object -First 1
if(!$log){throw 'No logs found'}
Get-Content -LiteralPath $log.FullName -Tail 100
Select-String -LiteralPath $log.FullName -Pattern 'Found enabled mod','Applying RomFS','Replaced .*file','Using modded RomFS','Invalid memory access'
