# (Re)lance le BizHawk de recherche de Claude avec la télécommande (ou une autre session Lua).
# Ne ferme que les EmuHawk de recherche qui jouent IE1 (« BizHawk-research » et « ie1_research ») : jamais celui de
# l'utilisateur, ni celui d'une session de recherche d'un autre jeu (IE2 partage le même BizHawk).
#   powershell.exe -ExecutionPolicy Bypass -File restart_research.ps1                  # relancer avec remote.lua
#   powershell.exe -ExecutionPolicy Bypass -File restart_research.ps1 -Lua <session>   # ex. trace_session.luases
#   powershell.exe -ExecutionPolicy Bypass -File restart_research.ps1 -NoStart         # seulement fermer
param([switch]$NoStart, [string]$Lua = "$env:USERPROFILE\archipelago\ie1_research\remote.lua")
$research = "$env:USERPROFILE\archipelago"
Get-CimInstance Win32_Process -Filter "Name='EmuHawk.exe'" | ForEach-Object {
  if ($_.CommandLine -like "*BizHawk-research*" -and $_.CommandLine -like "*ie1_research*") { Stop-Process -Id $_.ProcessId; "ferme $($_.ProcessId)" } else { "laisse $($_.ProcessId)" }
}
Start-Sleep 3
if (-not $NoStart) {
  (Start-Process -FilePath "$research\BizHawk-research\EmuHawk.exe" -ArgumentList "--lua=$Lua", "$research\ie1_research\ie1_research.nds" -PassThru).Id
}
