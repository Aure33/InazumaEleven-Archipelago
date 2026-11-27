# Taille et position (écran) de la zone client de la fenêtre principale d'EmuHawk.
Add-Type @"
using System; using System.Runtime.InteropServices; using System.Text; using System.Collections.Generic;
public class WC {
  public delegate bool EnumProc(IntPtr h, IntPtr p);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f, IntPtr p);
  [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool ClientToScreen(IntPtr h, ref POINT p);
  public struct RECT { public int L, T, R, B; }
  public struct POINT { public int X, Y; }
  public static List<IntPtr> Of(uint pid) { var l = new List<IntPtr>(); EnumWindows((h, p) => { uint q; GetWindowThreadProcessId(h, out q); if (q == pid && IsWindowVisible(h)) l.Add(h); return true; }, IntPtr.Zero); return l; }
}
"@
foreach ($h in [WC]::Of((Get-Process EmuHawk).Id)) {
  $s = New-Object System.Text.StringBuilder 256; [void][WC]::GetWindowText($h, $s, 256)
  $r = New-Object WC+RECT; [void][WC]::GetClientRect($h, [ref]$r)
  $o = New-Object WC+POINT; [void][WC]::ClientToScreen($h, [ref]$o)
  Write-Output "$($s.ToString()) | client $($r.R) x $($r.B) | origine $($o.X),$($o.Y)"
}
