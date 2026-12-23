[CmdletBinding(SupportsShouldProcess=$true)]
param(
 [Parameter(Mandatory=$true)][string]$GameRoot,
 [Parameter(Mandatory=$true)][ValidatePattern('^[a-z0-9_]{1,24}$')][string]$Tag,
 [ValidatePattern('^bin_ixray_[a-zA-Z0-9_]+$')][string]$Bin='bin_ixray_wave10',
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
if((Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File) -or (Get-ChildItem -LiteralPath (Join-Path $app 'screenshots') -File) -or (Get-ChildItem -LiteralPath (Join-Path $app 'savedgames'))){throw 'Fixture already used; fresh aliases required'}
$proof=Join-Path $app "op22_visible_options_$Tag.probe"
if(Test-Path -LiteralPath $proof){throw 'Existing fixture proof'}
$arg="-fsltx $($manifest.fsgame) -silent_error_mode"
Write-Output "Standalone menu only $exe $arg"
if(!$Execute){return}
if(!$PSCmdlet.ShouldProcess($dev,'Launch controlled standalone visible options test')){return}
if(Get-Process -Name 'xrEngine','xr_3da' -ErrorAction SilentlyContinue){throw 'Another engine is running'}
$started=Get-Date
$p=Start-Process -FilePath $exe -WorkingDirectory $dev -ArgumentList $arg -WindowStyle Hidden -PassThru
Write-Output "PID=$($p.Id) dev only"
$deadline=$started.AddSeconds($TimeoutSeconds)
$reason='timeout'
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
    Stop-Process -Id $p.Id -ErrorAction Stop
    $p.WaitForExit(5000)|Out-Null
   }
  }
 }
}
$p.Refresh()
$log=Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File -Filter '*.log' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$result=[ordered]@{tag=$Tag;bin=$Bin;command=$arg;reason=$reason;elapsed_seconds=[math]::Round(((Get-Date)-$started).TotalSeconds,1);exit_code=if($p.HasExited){$p.ExitCode}else{$null};log=if($log){$log.FullName}else{$null};proof=$proof;engine_sha=(Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash}
$result | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath (Join-Path $app 'op22_options_run.json') -Encoding utf8NoBOM
$result | ConvertTo-Json -Depth 3
if(Test-Path -LiteralPath $proof){Get-Content -LiteralPath $proof}
if($log){Get-Content -LiteralPath $log.FullName -Tail 35}
