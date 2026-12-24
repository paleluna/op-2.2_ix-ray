[CmdletBinding(SupportsShouldProcess=$true)]
param(
 [Parameter(Mandatory=$true)][string]$GameRoot,
 [Parameter(Mandatory=$true)][ValidatePattern('^[a-z0-9_]{1,24}$')][string]$Tag,
 [ValidatePattern('^bin_ixray_[a-zA-Z0-9_]+$')][string]$Bin='bin_ixray_wave14',
 [ValidateRange(45,180)][int]$TimeoutSeconds=100,[switch]$Execute
)
$ErrorActionPreference='Stop'
$dev=(Resolve-Path -LiteralPath $GameRoot).Path
if(!(Split-Path -Leaf $dev).EndsWith(' dev',[StringComparison]::OrdinalIgnoreCase)){throw 'Only dev game is permitted'}
$exe=(Resolve-Path -LiteralPath (Join-Path $dev "$Bin\xrEngine.exe")).Path
$app=Join-Path $dev "_appdata_ixray_options_$Tag"
$config=Join-Path $dev "fsgame_options_$Tag.ltx"
$manifest=Get-Content -LiteralPath (Join-Path $app 'op22_options_manifest.json') -Raw | ConvertFrom-Json
if($manifest.tag -ne $Tag -or $manifest.game_root -ne $dev -or (Get-FileHash -LiteralPath $config -Algorithm SHA256).Hash -ne $manifest.config_sha){throw 'Fixture mismatch'}
if(($Bin -notin @('bin_ixray_wave14','bin_ixray_wave15')) -or $manifest.bin -ne $Bin){throw 'Exact explicit Wave14/Wave15 stage required'};$expectedSystem=if($Bin -eq 'bin_ixray_wave15'){'c51d59cabff190899be416dfaefcd06c337fc621f3ee22aa9a6b1577ae523848'}else{'520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6'};$isolatedConfig=Join-Path $dev "_op22_options_configs_$Tag";if($manifest.system_sha -ne $expectedSystem -or (Get-FileHash -LiteralPath (Join-Path $dev 'gamedata/configs/system.ltx')).Hash -ne $manifest.live_system_sha -or (Get-FileHash -LiteralPath (Join-Path $isolatedConfig 'system.ltx')).Hash -ne $expectedSystem){throw 'Live/isolated exact system drift'};foreach($e in $manifest.paired_config_live.PSObject.Properties){if((Get-FileHash -LiteralPath (Join-Path (Join-Path $dev 'gamedata/configs') $e.Name)).Hash -ne $e.Value){throw 'Live paired config drift'}};foreach($e in $manifest.paired_config_target.PSObject.Properties){if((Get-FileHash -LiteralPath (Join-Path $isolatedConfig $e.Name)).Hash -ne $e.Value){throw 'Isolated paired config drift'}};foreach($e in $manifest.modules.PSObject.Properties){if((Get-FileHash -LiteralPath (Join-Path $dev "$Bin\$($e.Name)")).Hash -ne $e.Value){throw 'Wave14 module drift'}}
$mn=if($manifest.schema -eq 'v137'){'ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8'}elseif($manifest.schema -eq 'disabled-bones-false-only'){'81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a'}else{throw 'Explicit schema required'};if(($Bin -eq 'bin_ixray_wave15' -and $manifest.schema -ne 'disabled-bones-false-only') -or (Get-FileHash -LiteralPath (Join-Path $dev 'gamedata/scripts/m_netpk.script')).Hash -ne $mn){throw 'Live schema drift'}
if((Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File) -or (Get-ChildItem -LiteralPath (Join-Path $app 'screenshots') -File) -or (Get-ChildItem -LiteralPath (Join-Path $app 'savedgames'))){throw 'Fixture already used; fresh aliases required'}
$proof=Join-Path $app "op22_visible_options_$Tag.probe"
if(Test-Path -LiteralPath $proof){throw 'Existing fixture proof'}
$arg="-fsltx $($manifest.fsgame) -silent_error_mode"
Write-Output "Standalone menu only $exe $arg"
if(!$Execute){return}
if(!$PSCmdlet.ShouldProcess($dev,'Launch controlled standalone visible options test')){return}
if(Get-Process -Name 'xrEngine','xr_3da' -ErrorAction SilentlyContinue){throw 'Another engine is running'}
if((tasklist /FO CSV /NH) -match '"(?:xrengine|xr_3da)\.exe"'){throw 'Another engine is running'}
$started=Get-Date
$p=Start-Process -FilePath $exe -WorkingDirectory $dev -ArgumentList $arg -WindowStyle Hidden -PassThru
Write-Output "PID=$($p.Id) dev only"
$deadline=$started.AddSeconds($TimeoutSeconds)
$reason='timeout';$forced=$false
while((Get-Date) -lt $deadline){
 if($p.WaitForExit(1000)){$reason='natural_exit';break}
 $log=Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
 if($log -and (Select-String -LiteralPath $log.FullName -Pattern '^FATAL ERROR\s*$' -Quiet -ErrorAction SilentlyContinue)){$reason='confirmed_fatal';$p.WaitForExit(4000)|Out-Null;break}
 if((Test-Path -LiteralPath $proof) -and (Select-String -LiteralPath $proof -Pattern '^NATIVE_OPTIONS_DRAW_REQUEST_PASS captures=7' -Quiet)){
  $reason='probe_pass_request';Start-Sleep -Seconds 3;break
 }
 if((Test-Path -LiteralPath $proof) -and (Select-String -LiteralPath $proof -Pattern '^INCONCLUSIVE' -Quiet)){
  $reason='probe_inconclusive';Start-Sleep -Seconds 2;break
 }
}
if(!$p.HasExited){
 $live=Get-Process -Id $p.Id -ErrorAction SilentlyContinue
 if($live -and $live.Path -eq $exe -and $live.StartTime -ge $started.AddSeconds(-3)){
  $live.CloseMainWindow()|Out-Null
  if(!$p.WaitForExit(8000)){
   # Only this exact disposable PID, path and start time; no arbitrary process.
   $live=Get-Process -Id $p.Id -ErrorAction SilentlyContinue
   if($live -and $live.Path -eq $exe -and $live.StartTime -ge $started.AddSeconds(-3)){
    $forced=$true;Stop-Process -Id $p.Id -ErrorAction Stop
    $p.WaitForExit(5000)|Out-Null
   }
  }
 }
}
$p.Refresh()
$log=Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$result=[ordered]@{tag=$Tag;bin=$Bin;pid=$p.Id;command=$arg;reason=$reason;modules=$manifest.modules;forced_close=$forced;elapsed_seconds=[math]::Round(((Get-Date)-$started).TotalSeconds,1);exit_code=if($p.HasExited){$p.ExitCode}else{$null};log=if($log){$log.FullName}else{$null};proof=$proof;engine_sha=(Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash}
$result | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath (Join-Path $app 'op22_options_run.json') -Encoding utf8NoBOM
$result | ConvertTo-Json -Depth 3
if(Test-Path -LiteralPath $proof){Get-Content -LiteralPath $proof}
if($log){Get-Content -LiteralPath $log.FullName -Tail 35}
