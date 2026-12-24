[CmdletBinding()]
param([Parameter(Mandatory=$true)][string]$GameRoot,[Parameter(Mandatory=$true)][ValidatePattern('^bin_ixray(?:_[a-zA-Z0-9_]+)?$')][string]$Bin,[Parameter(Mandatory=$true)][ValidateRange(1,2147483647)][int]$TestPid)
$ErrorActionPreference='Stop'
$Dev=(Resolve-Path -LiteralPath $GameRoot).Path
if(!(Split-Path -Leaf $Dev).EndsWith(' dev',[StringComparison]::OrdinalIgnoreCase)){throw 'Only dev game is permitted.'}
$Expected=(Resolve-Path -LiteralPath (Join-Path $Dev "$Bin\xrEngine.exe")).Path
$Proc=Get-Process -Id $TestPid -ErrorAction Stop
if(![string]::Equals($Proc.Path,$Expected,[StringComparison]::OrdinalIgnoreCase)){throw 'PID is not the exact controlled DEV engine.'}
if(!('Op22ControlledWindowReadOnly' -as [type])){
 Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public static class Op22ControlledWindowReadOnly {
 [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
 [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint pid);
 [DllImport("user32.dll")] [return: MarshalAs(UnmanagedType.Bool)] public static extern bool IsWindowVisible(IntPtr hwnd);
 [DllImport("user32.dll")] [return: MarshalAs(UnmanagedType.Bool)] public static extern bool IsIconic(IntPtr hwnd);
}
"@
}
$Proc.Refresh();$H=$Proc.MainWindowHandle
[uint32]$ForegroundPid=0;$F=[Op22ControlledWindowReadOnly]::GetForegroundWindow()
if($F -ne [IntPtr]::Zero){[void][Op22ControlledWindowReadOnly]::GetWindowThreadProcessId($F,[ref]$ForegroundPid)}
[ordered]@{
 test_pid=$TestPid
 path=$Expected
 has_main_window=($H -ne [IntPtr]::Zero)
 window_visible=($H -ne [IntPtr]::Zero -and [Op22ControlledWindowReadOnly]::IsWindowVisible($H))
 window_minimized=($H -ne [IntPtr]::Zero -and [Op22ControlledWindowReadOnly]::IsIconic($H))
 exact_test_is_foreground=($ForegroundPid -eq $TestPid)
 readonly=$true
 }|ConvertTo-Json
