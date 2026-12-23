[CmdletBinding(SupportsShouldProcess=$true)]
param([Parameter(Mandatory=$true)][string]$GameRoot,[ValidatePattern('^bin_ixray(?:_[a-zA-Z0-9_]+)?$')][string]$Bin='bin_ixray_local',[ValidatePattern('^[a-zA-Z0-9_-]+$')][string]$Tag='local-build-new-game',[ValidateRange(30,1200)][int]$TimeoutSeconds=150,[switch]$Execute,[switch]$StopOnFatal,[ValidatePattern('^[a-zA-Z0-9_-]+$')][string]$LoadSave,[ValidatePattern('^fsgame_[a-zA-Z0-9_]+\.ltx$')][string]$FsLtx,[ValidatePattern('^_appdata_ixray_[a-zA-Z0-9_]+$')][string]$AppDataName)
$ErrorActionPreference='Stop'
$Repo=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$Dev=(Resolve-Path -LiteralPath $GameRoot).Path
if(!(Split-Path -Leaf $Dev).EndsWith(' dev',[StringComparison]::OrdinalIgnoreCase) -or !(Test-Path -LiteralPath (Join-Path $Dev 'gamedata'))){throw 'Only dev game is permitted.'}
$Exe=Join-Path $Dev "$Bin\xrEngine.exe"
if(!(Test-Path -LiteralPath $Exe)){throw 'Engine executable missing.'}
if(($FsLtx -and !$AppDataName) -or (!$FsLtx -and $AppDataName)){throw 'Specify both isolated fsgame and appdata name.'}
if($TimeoutSeconds -gt 600 -and (!$FsLtx -or !$AppDataName -or !$LoadSave)){throw 'Extended timeout requires a bounded isolated saved-game route.'}
$AppData=if($AppDataName){$AppDataName}else{'_appdata_ixray_'}
if($FsLtx){
    $Config=Join-Path $Dev $FsLtx
    if(!(Test-Path -LiteralPath $Config -PathType Leaf)){throw 'Isolated fsgame config missing'}
    $AppLine=@(Get-Content -LiteralPath $Config | Where-Object {$_ -match '^\s*\$app_data_root\$\s*='})
    if($AppLine.Count -ne 1 -or $AppLine[0] -notmatch ('\|\s*'+[regex]::Escape($AppData)+'[\\/]?\s*(?:;.*)?$')){throw 'Appdata fsgame alias mismatch'}
    if(!(Test-Path -LiteralPath (Join-Path $Dev $AppData) -PathType Container)){throw 'Isolated appdata missing'}
}
$Args='-silent_error_mode -start server(all/single/alife/new) client(localhost)'
if($LoadSave){
    $Save=Join-Path $Dev "$AppData\savedgames\$LoadSave.scop"
    if(!(Test-Path -LiteralPath $Save -PathType Leaf)){throw "No dev save: $LoadSave"}
    $Args="-silent_error_mode -start server($LoadSave/single/alife/load) client(localhost)"
}
if($FsLtx){$Args="-fsltx $FsLtx $Args"}
Write-Output "Test: $Exe $Args"
if(!$Execute){Write-Output 'Dry run. Use -Execute to start the dev test.';return}
if(!$PSCmdlet.ShouldProcess($Dev,'Start controlled dev test')){return}
if(Get-Process -Name 'xrEngine','xr_3da' -ErrorAction SilentlyContinue){throw 'An engine is running; will not launch another.'}
$Reports=Join-Path $Repo '.local\reports\runtime';$LogDirectory=Join-Path $Dev "$AppData\logs";New-Item -ItemType Directory -Force -Path $Reports|Out-Null
$Started=Get-Date;$p=Start-Process -FilePath $Exe -WorkingDirectory $Dev -ArgumentList $Args -WindowStyle Hidden -PassThru
Write-Output "PID=$($p.Id) dev only, timeout=${TimeoutSeconds}s"
$EndedByTest=$false;$TerminationReason='timeout'
if($StopOnFatal){
    $Deadline=$Started.AddSeconds($TimeoutSeconds);$NaturalExit=$false
    while((Get-Date) -lt $Deadline){
        if($p.WaitForExit(2000)){$NaturalExit=$true;break}
        $LiveLog=Get-ChildItem -LiteralPath $LogDirectory -File -Filter '*.log' -ErrorAction SilentlyContinue|Where-Object LastWriteTime -ge $Started|Sort-Object LastWriteTime -Descending|Select-Object -First 1
        if($LiveLog){
            $Fatal=Select-String -LiteralPath $LiveLog.FullName -Pattern '^FATAL ERROR\s*$' -Quiet -ErrorAction SilentlyContinue
            if($Fatal){
                $TerminationReason='confirmed_fatal';Write-Output 'Confirmed fatal in current test log; capturing stack before ending test.'
                $NaturalExit=$p.WaitForExit(5000);break
            }
        }
    }
}else{$NaturalExit=$p.WaitForExit($TimeoutSeconds*1000)}
if($NaturalExit -and $TerminationReason -ne 'confirmed_fatal'){$TerminationReason='natural_exit'}
if(!$NaturalExit){$EndedByTest=$true;try{$p.CloseMainWindow()|Out-Null}catch{};if(!$p.WaitForExit(5000)){Stop-Process -Id $p.Id -ErrorAction SilentlyContinue;$p.WaitForExit(5000)|Out-Null}}
$p.Refresh();$Log=Get-ChildItem -LiteralPath $LogDirectory -File -Filter '*.log' -ErrorAction SilentlyContinue|Where-Object LastWriteTime -ge $Started.AddSeconds(-3)|Sort-Object LastWriteTime -Descending|Select-Object -First 1
$Result=[ordered]@{test=$Tag;bin=$Bin;command=$Args;engine_sha256=(Get-FileHash -LiteralPath $Exe -Algorithm SHA256).Hash;natural_exit=$NaturalExit;ended_by_test=$EndedByTest;termination_reason=$TerminationReason;elapsed_seconds=[math]::Round(((Get-Date)-$Started).TotalSeconds,1);exit_code=if($p.HasExited){$p.ExitCode}else{$null};log_present=[bool]$Log}
if($Log){$Result.log_file=$Log.Name;$Result.log_sha256=(Get-FileHash -LiteralPath $Log.FullName -Algorithm SHA256).Hash;Copy-Item -LiteralPath $Log.FullName -Destination (Join-Path $Reports "$Tag.log");$Lines=Get-Content -LiteralPath $Log.FullName;$Result.dltx_errors=@($Lines|Select-String '!!!DLTX ERROR').Count;$Result.callbacks=@($Lines|Select-String 'OP22 missing callback:'|ForEach-Object {$_.Line});$Result.class_registration=@($Lines|Select-String 'Cannot register class|\[LUA\] Error:'|ForEach-Object {$_.Line});$Result.fatal_fields=@($Lines|Select-String '^\[error\](Expression|Function|Line|Description)'|ForEach-Object {$_.Line});$Result.stack=@($Lines|Select-String '^Frame\s+\d+:'|ForEach-Object {$_.Line});$Result.reached_new_game=[bool]($Lines|Select-String '\* Creating new game');Write-Output 'Log tail:';$Lines|Select-Object -Last 60}
$Result|ConvertTo-Json -Depth 6|Set-Content -LiteralPath (Join-Path $Reports "$Tag.json") -Encoding utf8NoBOM;[ordered]@{test=$Tag;bin=$Bin;natural_exit=$Result.natural_exit;ended_by_test=$Result.ended_by_test;exit_code=$Result.exit_code;log_present=$Result.log_present;dltx_errors=$Result.dltx_errors;callback_messages=@($Result.callbacks).Count;runtime_error_messages=@($Result.class_registration).Count;stack_frames=@($Result.stack).Count;reached_new_game=$Result.reached_new_game}|ConvertTo-Json -Depth 4
