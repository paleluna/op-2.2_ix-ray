[CmdletBinding()]
param(
    [ValidateSet(5,10)][int]$Interval=5,
    [ValidateRange(0,1440)][int]$MaxMinutes=0,
    [switch]$SelfTest
)
$ErrorActionPreference='Stop'
# Attach only to an ALREADY running qualified normal DEV game. Never launch a game, never elevate.
$Repo='C:\git\op-2.2_ix-ray'
$Dev=Join-Path 'C:\project' (([string][char]0x041e)+([string][char]0x041f)+'-2.2. dev')
$Py='C:\Users\denis\AppData\Roaming\uv\python\cpython-3.13.18-windows-x86_64-none\python.exe'
$Tool=Join-Path $PSScriptRoot 'ixray_runtime_monitor.py'
function Assert-Hash([string]$Path,[string]$Expected) {
    if(-not (Test-Path -LiteralPath $Path -PathType Leaf)){throw "Missing exact qualified path: $Path"}
    $actual=(Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
    if($actual -ne $Expected){throw "Exact SHA256 mismatch: $Path. Wait for a newly qualified launcher."}
}
Assert-Hash $Tool '416c5a65505c226def0d0a560757902eaba4e32ef1fbb86214cf4b25d49f78a8'
if(-not (Test-Path -LiteralPath $Py -PathType Leaf)){throw 'Exact local Python executable not found'}
if($SelfTest) {
    & $Py -B $Tool self-test
    if($LASTEXITCODE -ne 0){throw "Monitor self-test failed: $LASTEXITCODE"}
    return
}
$games=@(Get-Process -Name xrEngine -ErrorAction SilentlyContinue)
if($games.Count -eq 0){throw 'MONITOR REFUSED: no xrEngine.exe is running. Start the qualified DEV game yourself first. No game was launched.'}
if($games.Count -ne 1){throw 'MONITOR REFUSED: more than one xrEngine.exe, exact log binding ambiguous. No game changed.'}
$Engine=Join-Path $Dev 'bin_ixray_wave29_full33_ui_profiles_v4_candidate_a01\xrEngine.exe'
$Fsgame=Join-Path $Dev 'fsgame_wave29_full33_ui_normal_a01.ltx'
Assert-Hash $Engine 'c2395d027aca85370a0cbb30c3e10910ffa81b0dd9c79f56d7033fa3a53e5672'
# Exact qualified pure Full33 V4 xrGame/xrUI modules; xrEngine.exe is shared by prior waves.
Assert-Hash (Join-Path ([IO.Path]::GetDirectoryName($Engine)) 'xrGame.dll') 'b23e3a9a9b2ad8ae2be7ce2791b3f8ce4eee0a901cf810325c3efdbcd58b988f'
Assert-Hash (Join-Path ([IO.Path]::GetDirectoryName($Engine)) 'xrUI.dll') 'f1b9fa7aa5211ba784fc5a0d49904133ee92d542ec7dcddbbd7982d6e91fcedd'
Assert-Hash $Fsgame 'c01e9df62f340ee862920343cdb243c3d903263c8fcea57eae49177d8bf83f51'
if(-not $games[0].Path -or -not [string]::Equals([IO.Path]::GetFullPath($games[0].Path),[IO.Path]::GetFullPath($Engine),[StringComparison]::OrdinalIgnoreCase)){
    throw 'MONITOR REFUSED: running xrEngine is not the exact qualified normal DEV binary. No game changed.'
}
# Python rechecks PID, held image handle, exact actual -fsltx, appdata/log alias and single xrEngine process.
# No settings or flags changed. Output only to repository reports outside C:\project.
$Out=Join-Path $Repo '.local\reports\runtime\gameplay-monitor'
$cmdArgs=@('-B',$Tool,'watch','--pid',([string]$games[0].Id),'--engine',$Engine,'--fsgame',$Fsgame,'--interval',([string]$Interval),'--out-root',$Out)
if($MaxMinutes -gt 0){$cmdArgs+=@('--max-minutes',([string]$MaxMinutes))}
& $Py @cmdArgs
if($LASTEXITCODE -ne 0){throw "Monitor declined or failed: $LASTEXITCODE. No game changed."}
