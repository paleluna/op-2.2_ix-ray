[CmdletBinding(SupportsShouldProcess=$true)]
param(
 [Parameter(Mandatory=$true)][string]$Repo,
 [Parameter(Mandatory=$true)][string]$GameRoot,
 [Parameter(Mandatory=$true)][ValidatePattern('^[a-z0-9_]{1,24}$')][string]$Tag,
 [Parameter(Mandatory=$true)][ValidatePattern('^[a-f0-9]{64}$')][string]$StageSha,
 [Parameter(Mandatory=$true)][ValidatePattern('^[a-f0-9]{64}$')][string]$BuildSha,
 [Parameter(Mandatory=$true)][ValidatePattern('^[a-f0-9]{64}$')][string]$GameSha,
 [ValidateRange(45,180)][int]$TimeoutSeconds=125,[switch]$Execute
)
# Source-only staged runner. Must be called explicitly with -Execute later,
# after root allocates the exclusive native slot and access permits real tests.
$ErrorActionPreference='Stop'
$repoPath=(Resolve-Path -LiteralPath $Repo).Path
$dev=(Resolve-Path -LiteralPath $GameRoot).Path
if(!(Split-Path -Leaf $dev).EndsWith(' dev',[StringComparison]::OrdinalIgnoreCase)){throw 'Only dev game is permitted'}
$bin='bin_ixray_wave16'
$installer=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot 'visible_options_wave16_installer.py')).Path
if((Get-FileHash -LiteralPath $installer -Algorithm SHA256).Hash -ne '8bf92ee07b413a30c3fee05db3c912c7e519375e90d62972d6f276f392e38975'){throw 'Exact source-only installer hash mismatch'}
$checkArgs=@('-B',$installer,'--repo',$repoPath,'--game-root',$dev,'--tag',$Tag,'--stage-sha',$StageSha,'--build-sha',$BuildSha,'--game-sha',$GameSha,'--prelaunch-check')
& python @checkArgs
if($LASTEXITCODE -ne 0){throw 'Exact prepared Wave16 prelaunch verification failed'}
$exe=(Resolve-Path -LiteralPath (Join-Path $dev "$bin\xrEngine.exe")).Path
$app=Join-Path $dev "_appdata_ixray_options_$Tag"
$config=Join-Path $dev "fsgame_options_$Tag.ltx"
$manifest=Get-Content -LiteralPath (Join-Path $app 'op22_options_manifest.json') -Raw | ConvertFrom-Json
if($manifest.tag -ne $Tag -or $manifest.bin -ne $bin -or $manifest.game_root -ne $dev -or $manifest.seed_settings -ne $false -or $manifest.fresh_profile_prelaunch_user_ltx_absent -ne $true -or (Get-FileHash -LiteralPath $config -Algorithm SHA256).Hash -ne $manifest.config_sha){throw 'Exact fresh fixture mismatch'}
$proof=Join-Path $app "op22_visible_options_$Tag.probe"
if(Test-Path -LiteralPath $proof){throw 'Existing fixture proof'}
$arg="-fsltx $($manifest.fsgame) -silent_error_mode"
Write-Output "Verified standalone menu only $exe $arg"
if(!$Execute){return}
if(!$PSCmdlet.ShouldProcess($dev,'Launch one controlled standalone Wave16 options test')){return}
if(Get-Process -Name 'xrEngine','xr_3da','MSBuild','cl','link' -ErrorAction SilentlyContinue){throw 'Another engine/build is running'}
if((tasklist /FO CSV /NH) -match '"(?:xrengine|xr_3da|msbuild|cl|link)\.exe"'){throw 'Another engine/build is running'}
$started=Get-Date
$p=Start-Process -FilePath $exe -WorkingDirectory $dev -ArgumentList $arg -WindowStyle Hidden -PassThru
Write-Output "PID=$($p.Id) dev only"
$deadline=$started.AddSeconds($TimeoutSeconds)
$reason='timeout';$forced=$false
while((Get-Date) -lt $deadline){
 if($p.WaitForExit(1000)){$reason='natural_exit';break}
 $log=Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
 if($log -and (Select-String -LiteralPath $log.FullName -Pattern '^FATAL ERROR\s*$' -Quiet -ErrorAction SilentlyContinue)){$reason='confirmed_fatal';$p.WaitForExit(4000)|Out-Null;break}
 if((Test-Path -LiteralPath $proof) -and (Select-String -LiteralPath $proof -Pattern '^NATIVE_OPTIONS_DRAW_REQUEST_PASS captures=7' -Quiet)){$reason='probe_pass_request';Start-Sleep -Seconds 3;break}
 if((Test-Path -LiteralPath $proof) -and (Select-String -LiteralPath $proof -Pattern '^INCONCLUSIVE' -Quiet)){$reason='probe_inconclusive';Start-Sleep -Seconds 2;break}
}
if(!$p.HasExited){
 $live=Get-Process -Id $p.Id -ErrorAction SilentlyContinue
 if($live -and $live.Path -eq $exe -and $live.StartTime -ge $started.AddSeconds(-3)){
  $live.CloseMainWindow()|Out-Null
  if(!$p.WaitForExit(8000)){
   # Only this exact disposable PID, executable path and start time.
   $live=Get-Process -Id $p.Id -ErrorAction SilentlyContinue
   if($live -and $live.Path -eq $exe -and $live.StartTime -ge $started.AddSeconds(-3)){$forced=$true;Stop-Process -Id $p.Id -ErrorAction Stop;$p.WaitForExit(5000)|Out-Null}
  }
 }
}
$p.Refresh()
$log=Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$result=[ordered]@{tag=$Tag;bin=$bin;pid=$p.Id;command=$arg;reason=$reason;modules=$manifest.modules;forced_close=$forced;elapsed_seconds=[math]::Round(((Get-Date)-$started).TotalSeconds,1);exit_code=if($p.HasExited){$p.ExitCode}else{$null};log=if($log){$log.FullName}else{$null};proof=$proof;engine_sha=(Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash;stage_manifest_sha=$StageSha;verified_manifest_sha=$BuildSha}
$resultPath=Join-Path $app 'op22_options_run.json'
if(Test-Path -LiteralPath $resultPath){throw 'Run evidence already exists'}
$result | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath $resultPath -Encoding utf8NoBOM
$result | ConvertTo-Json -Depth 3
if(Test-Path -LiteralPath $proof){Get-Content -LiteralPath $proof}
if($log){Get-Content -LiteralPath $log.FullName -Tail 35}
