# Clic (ou saisie de texte) dans une fenêtre d'un processus, à une position relative à l'intérieur de la fenêtre (comme sur winshot.ps1).
# Utilise la vraie souris et le vrai clavier : seulement avec l'accord de l'utilisateur (D27).
#   winclick.ps1 -Process poptracker -Title PopTracker -X 235 -Y 100           # clic gauche
#   winclick.ps1 -Process poptracker -Title PopTracker -Text "localhost:38281"  # texte tapé (SendKeys)
param([string]$Process, [string]$Title = "", [int]$X = -1, [int]$Y = -1, [string]$Text = "")
Add-Type -AssemblyName System.Windows.Forms
Add-Type @"
using System; using System.Runtime.InteropServices; using System.Text; using System.Collections.Generic;
public class WK {
  public delegate bool EnumProc(IntPtr h, IntPtr p);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f, IntPtr p);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
  [DllImport("user32.dll")] public static extern bool ClientToScreen(IntPtr h, ref POINT p);
  public struct POINT { public int X, Y; }
  [DllImport("user32.dll")] public static extern void mouse_event(uint f, uint x, uint y, uint d, IntPtr e);
  public struct RECT { public int L, T, R, B; }
  public static List<IntPtr> Of(uint pid) { var l = new List<IntPtr>(); EnumWindows((h, p) => { uint q; GetWindowThreadProcessId(h, out q); if (q == pid && IsWindowVisible(h)) l.Add(h); return true; }, IntPtr.Zero); return l; }
}
"@
foreach ($h in [WK]::Of([uint32](Get-Process $Process)[0].Id)) {
  $s = New-Object System.Text.StringBuilder 256; [void][WK]::GetWindowText($h, $s, 256)
  if (-not $s.ToString().Contains($Title)) { continue }
  [void][WK]::SetForegroundWindow($h); Start-Sleep -Milliseconds 200
  if ($X -ge 0) {
    $pt = New-Object WK+POINT; $pt.X = $X; $pt.Y = $Y; [void][WK]::ClientToScreen($h, [ref]$pt)
    [void][WK]::SetCursorPos($pt.X, $pt.Y); Start-Sleep -Milliseconds 100
    [WK]::mouse_event(2, 0, 0, 0, [IntPtr]::Zero); Start-Sleep -Milliseconds 60; [WK]::mouse_event(4, 0, 0, 0, [IntPtr]::Zero)
    "clic $($pt.X),$($pt.Y) dans « $s »"
  }
  if ($Text) { [System.Windows.Forms.SendKeys]::SendWait($Text); "texte tapé dans « $s »" }
  break
}
