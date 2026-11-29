# Appuie sur la touche de pause (L dans la config de l'utilisateur, raccourci « Pause ») dans la fenêtre d'EmuHawk (met en pause / relance l'émulation), puis rend la fenêtre active.
# Sert quand l'émulation s'est mise en pause : la télécommande Lua ne lit plus ses ordres tant qu'elle est en pause.
Add-Type @"
using System; using System.Runtime.InteropServices;
public class WP {
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern void keybd_event(byte k, byte s, uint f, IntPtr e);
}
"@
$main = (Get-Process EmuHawk | Where-Object { $_.MainWindowTitle -like "*BizHawk*" } | Select-Object -First 1).MainWindowHandle
if (-not $main) { Write-Output "fenêtre BizHawk introuvable"; exit 1 }
$before = [WP]::GetForegroundWindow()
[WP]::keybd_event(0x12, 0, 0, [IntPtr]::Zero); [WP]::keybd_event(0x12, 0, 2, [IntPtr]::Zero)
[void][WP]::SetForegroundWindow($main); Start-Sleep -Milliseconds 200
[WP]::keybd_event(0x1B, 0, 0, [IntPtr]::Zero); [WP]::keybd_event(0x1B, 0, 2, [IntPtr]::Zero); Start-Sleep -Milliseconds 100  # Échap : ferme le menu ouvert par Alt (PauseWhenMenuActivated)
[WP]::keybd_event(0x4C, 0, 0, [IntPtr]::Zero); Start-Sleep -Milliseconds 60; [WP]::keybd_event(0x4C, 0, 2, [IntPtr]::Zero)
Start-Sleep -Milliseconds 100
[void][WP]::SetForegroundWindow($before)
Write-Output "Pause envoyée"
