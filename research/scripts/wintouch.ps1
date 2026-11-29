# Appuie avec la souris dans la zone client de la fenêtre principale d'EmuHawk (= stylet sur l'écran tactile), puis
# rend la souris et la fenêtre active comme avant. -X -Y : point de départ (zone client) ; -Ms : durée de l'appui ;
# -X2 -Y2 : point d'arrivée (glisser), facultatif. Prend la main sur la souris : ne pas utiliser le PC en même temps.
param([int]$X, [int]$Y, [int]$Ms = 120, [int]$X2 = -1, [int]$Y2 = -1, [switch]$Restore)
Add-Type @"
using System; using System.Runtime.InteropServices; using System.Text; using System.Collections.Generic;
public class WT {
  public delegate bool EnumProc(IntPtr h, IntPtr p);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f, IntPtr p);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool ClientToScreen(IntPtr h, ref POINT p);
  [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool GetCursorPos(out POINT p);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, uint x, uint y, uint d, IntPtr e);
  [DllImport("user32.dll")] public static extern void keybd_event(byte k, byte s, uint f, IntPtr e);
  public struct POINT { public int X, Y; }
  public static List<IntPtr> Of(uint pid) { var l = new List<IntPtr>(); EnumWindows((h, p) => { uint q; GetWindowThreadProcessId(h, out q); if (q == pid && IsWindowVisible(h)) l.Add(h); return true; }, IntPtr.Zero); return l; }
}
"@
$main = [IntPtr]::Zero
foreach ($h in [WT]::Of((Get-Process EmuHawk).Id)) {
  $s = New-Object System.Text.StringBuilder 256; [void][WT]::GetWindowText($h, $s, 256)
  if ($s.ToString().Contains("BizHawk")) { $main = $h }
}
if ($main -eq [IntPtr]::Zero) { Write-Output "fenêtre BizHawk introuvable"; exit 1 }
$before = [WT]::GetForegroundWindow()
$mouse = New-Object WT+POINT; [void][WT]::GetCursorPos([ref]$mouse)
$o = New-Object WT+POINT; [void][WT]::ClientToScreen($main, [ref]$o)
for ($try = 0; $try -lt 3 -and [WT]::GetForegroundWindow() -ne $main; $try++) {
  [WT]::keybd_event(0x12, 0, 0, [IntPtr]::Zero); [WT]::keybd_event(0x12, 0, 2, [IntPtr]::Zero)  # Alt : autorise le changement de fenêtre active
  [void][WT]::SetForegroundWindow($main); Start-Sleep -Milliseconds 200
}
# Sécurité (2026-11-29) : ne jamais cliquer si BizHawk n'est pas au premier plan, sinon le clic tombe dans une autre
# fenêtre de l'utilisateur.
if ([WT]::GetForegroundWindow() -ne $main) {
  $f = New-Object System.Text.StringBuilder 256; [void][WT]::GetWindowText([WT]::GetForegroundWindow(), $f, 256)
  Write-Output "BizHawk n'est pas au premier plan ($($f.ToString())) : appui annulé"; exit 2
}
[void][WT]::SetCursorPos($o.X + $X, $o.Y + $Y); Start-Sleep -Milliseconds 60
[WT]::mouse_event(2, 0, 0, 0, [IntPtr]::Zero)  # bouton gauche enfoncé
if ($X2 -ge 0) {
  $steps = [Math]::Max(1, [int]($Ms / 20))
  for ($i = 1; $i -le $steps; $i++) {
    [void][WT]::SetCursorPos($o.X + $X + [int](($X2 - $X) * $i / $steps), $o.Y + $Y + [int](($Y2 - $Y) * $i / $steps))
    Start-Sleep -Milliseconds 20
  }
} else { Start-Sleep -Milliseconds $Ms }
[WT]::mouse_event(4, 0, 0, 0, [IntPtr]::Zero)  # relâché
# Attendre avant de remettre le curseur : BizHawk lit la souris avec quelques images de retard ; si le curseur repart
# trop tôt, le jeu voit le stylet glisser ailleurs avant d'être levé (2026-11-29, C35).
Start-Sleep -Milliseconds 400
if ($Restore) {  # rendre la souris et la fenêtre active (seulement si l'utilisateur est sur le PC)
  [void][WT]::SetCursorPos($mouse.X, $mouse.Y)
  [void][WT]::SetForegroundWindow($before)
}
Write-Output "appui ($X, $Y) $Ms ms"
