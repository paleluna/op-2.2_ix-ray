# Wave15 manual launch. Dry-run by default. Explicit R2 until fresh118 R1 fatal is fixed; no profile imports.
# Deploy this file as tools/launch_wave15_manual.ps1 only after root authorization.
[CmdletBinding(SupportsShouldProcess=$true)]
param(
  [Parameter(Mandatory=$true)][string]$GameRoot,
  [string]$RepositoryRoot=(Join-Path $PSScriptRoot '..'),
  [switch]$Launch,
  [switch]$InitializeOnly
)
$ErrorActionPreference='Stop'
if($Launch -and $InitializeOnly){throw 'Choose either launch or initialize-only, not both.'}
$fsName='fsgame_wave15_manual_a01.ltx'
$appName='_appdata_ixray_wave15_manual_a01'
$binName='bin_ixray_wave15'
$baseFsSha='46ba05a43e308bbd2927991c1f15a3a3e0a7dba23895f13d1a5bd4104523202f'
$fsSha='0b9a00d78e2e29d8d08068f6943dfa6be7de4cd0293d9a53d1cecdee328b8870'
$markerText='OP22_WAVE15_MANUAL_A01; created-empty; no-import; alias='+$fsSha
function Assert-PlainPath([string]$Path) {
  # Check every existing path component, not only the leaf.
  $current=[IO.Path]::GetFullPath($Path)
  while($current){
    if(Test-Path -LiteralPath $current){
      $entry=Get-Item -LiteralPath $current -Force
      if($entry.Attributes -band [IO.FileAttributes]::ReparsePoint){throw "Reparse point refused: $current"}
    }
    $up=[IO.Path]::GetDirectoryName($current)
    if(!$up -or $up -eq $current){break};$current=$up
  }
}
function Assert-ExactFile([string]$Path,[string]$Expected) {
  Assert-PlainPath $Path
  if(!(Test-Path -LiteralPath $Path -PathType Leaf)){throw "Required file missing: $Path"}
  $hash=(Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()
  if($hash -cne $Expected){throw "Hash mismatch: $Path expected=$Expected actual=$hash"}
}
function Assert-NoReparseTree([string]$Path) {
  Assert-PlainPath $Path
  $pending=New-Object 'System.Collections.Generic.Stack[string]';$pending.Push($Path)
  while($pending.Count){
    $current=$pending.Pop()
    foreach($entry in Get-ChildItem -LiteralPath $current -Force){
      if($entry.Attributes -band [IO.FileAttributes]::ReparsePoint){throw "Profile reparse point refused: $($entry.FullName)"}
      if($entry.PSIsContainer){$pending.Push($entry.FullName)}
    }
  }
}
$dev=(Resolve-Path -LiteralPath $GameRoot).Path
$repo=(Resolve-Path -LiteralPath $RepositoryRoot).Path
Assert-PlainPath $dev;Assert-PlainPath $repo
if(!(Split-Path -Leaf $dev).EndsWith(' dev',[StringComparison]::OrdinalIgnoreCase) -or !(Test-Path -LiteralPath (Join-Path $dev 'gamedata') -PathType Container)){throw 'Only the DEV game folder may be used.'}
$defaultFs=Join-Path $dev 'fsgame.ltx'
$stagePath=Join-Path $repo 'docs\WAVE15_BUILD_STAGE.json'
Assert-ExactFile $defaultFs $baseFsSha
Assert-ExactFile $stagePath '21af6860eb7b87c9041e1995c60111a791fcd2990f4d087b39550950a29fa3d4'
Assert-ExactFile (Join-Path $repo 'docs\WAVE15_BUILD_VERIFIED.json') 'f305f513f404271c59acd33c199089e35ead67320fd778c81a09c35a8897ef52'
$stage=Get-Content -LiteralPath $stagePath -Raw|ConvertFrom-Json
if($stage.target -cne 'dev/bin_ixray_wave15' -or $stage.file_count -ne 58 -or @($stage.files).Count -ne 58){throw 'Wrong build stage.'}
$bin=Join-Path $dev $binName;Assert-PlainPath $bin
$names=@{}
foreach($file in $stage.files){
  if($file.name -notmatch '^[A-Za-z0-9._-]+$' -or $file.name -in @('.','..') -or $names.ContainsKey($file.name)){throw 'Invalid stage file name.'}
  $names[$file.name]=$true;$path=Join-Path $bin $file.name
  Assert-ExactFile $path $file.sha256
  if((Get-Item -LiteralPath $path).Length -ne $file.size){throw "Stage size differs: $path"}
}
foreach($file in Get-ChildItem -LiteralPath $bin -Force -File){
  if($file.Extension -in @('.exe','.dll') -and !$names.ContainsKey($file.Name)){throw "Unexpected binary: $($file.Name)"}
}
$required=[ordered]@{
 'gamedata\configs\system.ltx'='c51d59cabff190899be416dfaefcd06c337fc621f3ee22aa9a6b1577ae523848';
 'gamedata\configs\ui\inventory_new_16.xml'='d1ebaa9a2dbe9c2b9784cba768f78d1507fce76ba70c0b5c455a4d29aec09250';
 'gamedata\configs\ui\inventory_new.xml'='e8f61fd7c12f51de088cf14f6f5e58e7f83214e9b24349591fd3013978dc4f4b';
 'gamedata\configs\text\rus\ui_st_keybinding.xml'='129d780856e0b9ea9c2dd65d24e806c2804a8d0eac4f475336d40cc93afd1958';
 'gamedata\configs\text\rus\ui_st_ixray.xml'='b452a29c26acb6c893f2d63f1617d91f949ed4faef316a8dcabd1cd7f3a96d46';
 'gamedata\configs\text\eng\ui_st_keybinding.xml'='e5e9c0aa9a8d8a55031d1ac6c2e1292bb111fb83cbe005968fad8e857f90d732';
 'gamedata\configs\text\eng\ui_st_ixray.xml'='892571a565bea625f68a1a31d70819eda391dfd174912672688a0a82eca2939d';
 'gamedata\scripts\repair_check.script'='fa8df49ae001ec2e5893cf7d55ab8360a3d866d772e82566ad8d145c98e80184';
 'gamedata\scripts\m_netpk.script'='81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a';
 'gamedata\scripts\actor_menu.script'='fa0f8dcd95d3dce625ce32e8d8642578bb33b4cd88e2de7c5322d9cdc7c9cdb2';
 'gamedata\scripts\pda_addons.script'='7d6731d16988e8541c4debbd2721cd50da81647260d926173c97b13ac17a98d1';
 'gamedata\scripts\op22_compat.script'='a2dbb64d06a46e47716d60eb707e7f11590625af97c66a92fec1166e42179296';
 'gamedata\scripts\ui\ui_mm_opt_creator.script'='d6ef0a3aa734fec9e49cbed5afece39ff87d8f49bb55a410a87a24744b2457db';
 'gamedata\scripts\binders\bind_actor.script'='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49';
 'gamedata\configs\op22_params.ltx'='5eb4276bab0d05bd508cb7851f6cb917e66a0b0a260e1993e8afb730774dc7fe'
}
foreach($rel in $required.Keys){Assert-ExactFile (Join-Path $dev $rel) $required[$rel]}
$scriptRoot=Join-Path $dev 'gamedata\scripts'
if(Get-ChildItem -LiteralPath $scriptRoot -File -Recurse -Filter 'op22_*probe*.script'){throw 'Live fixture probe present: no launch.'}
$encoding=[Text.Encoding]::GetEncoding(28591) # reversible byte mapping, including CRLF/encoding
$raw=$encoding.GetString([IO.File]::ReadAllBytes($defaultFs))
$original='_appdata_ixray_\';$replacement=$appName+'\'
if([regex]::Matches($raw,[regex]::Escape($original)).Count -ne 1 -or $raw -notmatch '(?m)^\$app_data_root\$\s*=\s*true\s*\|\s*false\s*\|\s*_appdata_ixray_\\\r?$'){throw 'Default fsgame alias shape differs.'}
$aliasBytes=$encoding.GetBytes($raw.Replace($original,$replacement))
$sha=[Security.Cryptography.SHA256]::Create();try{$calculated=([BitConverter]::ToString($sha.ComputeHash($aliasBytes))).Replace('-','').ToLowerInvariant()}finally{$sha.Dispose()}
if($calculated -cne $fsSha){throw 'Unexpected generated alias bytes.'}
$fs=Join-Path $dev $fsName;$app=Join-Path $dev $appName
$marker=Join-Path $app 'op22_wave15_manual_profile.txt'
Assert-PlainPath $fs;Assert-PlainPath $app
$existsFs=Test-Path -LiteralPath $fs;$existsApp=Test-Path -LiteralPath $app
if($existsFs -xor $existsApp){throw 'Half-created manual profile; refusing any overwrite.'}
if($existsFs){
  Assert-ExactFile $fs $fsSha
  if(!(Test-Path -LiteralPath $app -PathType Container)){throw 'Existing manual profile is not a directory.'}
  Assert-NoReparseTree $app
  if(!(Test-Path -LiteralPath $marker -PathType Leaf) -or [IO.File]::ReadAllText($marker) -cne $markerText){throw 'Unrecognized existing profile; refusing to import or overwrite.'}
}
$exe=Join-Path $bin 'xrEngine.exe'
Write-Output "Verified Wave15, exact 58 build files and all paired DEV data. Profile: $app. Default fsgame and profile unchanged; no save import."
Write-Output "Launch command: $exe -r2 -fsltx $fsName (working directory $dev)."
if(!$Launch -and !$InitializeOnly){Write-Output 'Dry run: no files written, no engine launched. Pass -InitializeOnly for create-only setup, or -Launch for the normal visible menu.';return}
if(Get-Process -Name 'xrEngine','xr_3da' -ErrorAction SilentlyContinue){throw 'Another engine is running; will not launch.'}
$action=if($InitializeOnly){'Initialize/reuse dedicated empty-origin Wave15 manual profile only; no launch'}else{'Initialize/reuse dedicated empty-origin Wave15 manual profile and launch normal menu'}
if(!$PSCmdlet.ShouldProcess($dev,$action)){return}
if(!$existsFs){
  # Explicit create-only semantics; neither path existed. If interrupted, refuse subsequent automatic overwrite.
  New-Item -ItemType Directory -Path $app -ErrorAction Stop|Out-Null
  $stream=[IO.File]::Open($marker,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
  try{$bytes=[Text.Encoding]::ASCII.GetBytes($markerText);$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
  $stream=[IO.File]::Open($fs,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
  try{$stream.Write($aliasBytes,0,$aliasBytes.Length)}finally{$stream.Dispose()}
}
Assert-ExactFile $defaultFs $baseFsSha
Assert-ExactFile $fs $fsSha
Assert-NoReparseTree $app
if(!(Test-Path -LiteralPath $marker -PathType Leaf) -or [IO.File]::ReadAllText($marker) -cne $markerText){throw 'Profile marker write/readback mismatch.'}
if(!$existsFs){
  $files=@(Get-ChildItem -LiteralPath $app -Force)
  if($files.Count -ne 1 -or $files[0].FullName -cne $marker){throw 'New profile is not empty except for its exact marker.'}
}
if($InitializeOnly){
  Write-Output 'Dedicated manual profile ready; no engine launched.'
  Write-Output "Native shortcut TargetPath=$exe"
  Write-Output "Native shortcut Arguments=-r2 -fsltx $fsName"
  Write-Output "Native shortcut WorkingDirectory=$dev"
  return
}
Start-Process -FilePath $exe -WorkingDirectory $dev -ArgumentList "-r2 -fsltx $fsName" # intentionally visible for the user's interactive testing
