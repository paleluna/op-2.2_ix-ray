[CmdletBinding(SupportsShouldProcess=$true)]
param([Parameter(Mandatory=$true)][string]$GameRoot,[Parameter(Mandatory=$true)][ValidatePattern('^[a-z0-9_]{1,24}$')][string]$Tag,[ValidateRange(60,300)][int]$TimeoutSeconds=180,[switch]$Execute)
$ErrorActionPreference='Stop'
$dev=(Resolve-Path -LiteralPath $GameRoot).Path
if(!(Split-Path -Leaf $dev).EndsWith(' dev',[StringComparison]::OrdinalIgnoreCase)){throw 'Only dev game is permitted'}
$bin='bin_ixray_wave14';$exe=(Resolve-Path -LiteralPath (Join-Path $dev "$bin\xrEngine.exe")).Path
$app=Join-Path $dev "_appdata_ixray_pdalife_$Tag";$cfg=Join-Path $dev "fsgame_pdalife_$Tag.ltx"
$m=Get-Content -LiteralPath (Join-Path $app 'manifest.json') -Raw|ConvertFrom-Json
if($m.tag -ne $Tag -or $m.game_root -ne $dev -or $m.bin -ne $bin -or (Get-FileHash -LiteralPath $cfg).Hash -ne $m.fsgame_sha){throw 'Alias mismatch'}
foreach($entry in $m.modules.PSObject.Properties){if((Get-FileHash -LiteralPath (Join-Path $dev "$bin\$($entry.Name)")).Hash -ne $entry.Value){throw 'Native stage changed'}}
foreach($entry in $m.live_exact.PSObject.Properties){if((Get-FileHash -LiteralPath (Join-Path $dev $entry.Name)).Hash -ne $entry.Value){throw 'Live source/schema changed'}}
$seed=Join-Path $app ('savedgames/'+$m.seed_name+'.scop'); if($m.seed_sha -ne '5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2' -or (Get-FileHash -LiteralPath $seed).Hash -ne $m.seed_sha -or (Get-FileHash -LiteralPath $m.seed_source).Hash -ne $m.seed_sha -or (Get-Item -LiteralPath $seed).Length -ne 2150016){throw 'Healed native seed changed'}
if(@(Get-ChildItem -LiteralPath (Join-Path $app 'savedgames') -File).Count -ne 1 -or (Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File) -or (Get-ChildItem -LiteralPath (Join-Path $app 'screenshots') -File)){throw 'Fresh fixture only'}
$proof=Join-Path $app "op22_pda_lifecycle_$Tag.probe";if(Test-Path -LiteralPath $proof){throw 'Existing fixture proof'}
$arg="-fsltx $($m.fsgame) -silent_error_mode -start server($($m.seed_name)/single/alife/load) client(localhost)"
Write-Output "Verified exact Wave14 isolated PDA fixture $exe $arg case=$($m.case)"
if(!$Execute){return}
if(!$PSCmdlet.ShouldProcess($dev,'Launch scoped native PDA lifecycle fixture')){return}
if(Get-Process -Name 'xrEngine','xr_3da' -ErrorAction SilentlyContinue){throw 'Another engine is running'}
if((tasklist /FO CSV /NH) -match '"(?:xrengine|xr_3da)\.exe"'){throw 'Another engine is running'}
$started=Get-Date;$p=Start-Process -FilePath $exe -WorkingDirectory $dev -ArgumentList $arg -WindowStyle Hidden -PassThru; Write-Output "PID=$($p.Id) dev only"
$deadline=$started.AddSeconds($TimeoutSeconds);$reason='timeout';$forced=$false
while((Get-Date) -lt $deadline){
 if($p.WaitForExit(1000)){$reason='natural_exit';break}
 $log=Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File -Filter '*.log' -ErrorAction SilentlyContinue|Sort-Object LastWriteTime -Descending|Select-Object -First 1
 if($log -and (Select-String -LiteralPath $log.FullName -Pattern '^FATAL ERROR\s*$' -Quiet -ErrorAction SilentlyContinue)){$reason='confirmed_fatal';$p.WaitForExit(4000)|Out-Null;break}
 if((Test-Path -LiteralPath $proof) -and (Select-String -LiteralPath $proof -Pattern '^PDA_LIFECYCLE_ACTUAL_PASS' -Quiet)){$reason='probe_pass_request';Start-Sleep -Seconds 3;break}
 if((Test-Path -LiteralPath $proof) -and (Select-String -LiteralPath $proof -Pattern '^INCONCLUSIVE' -Quiet)){$reason='probe_inconclusive';Start-Sleep -Seconds 2;break}
}
if(!$p.HasExited){
 $live=Get-Process -Id $p.Id -ErrorAction SilentlyContinue
 if($live -and $live.Path -eq $exe -and $live.StartTime -ge $started.AddSeconds(-3)){
  $live.CloseMainWindow()|Out-Null
  if(!$p.WaitForExit(8000)){$live=Get-Process -Id $p.Id -ErrorAction SilentlyContinue;if($live -and $live.Path -eq $exe -and $live.StartTime -ge $started.AddSeconds(-3)){$forced=$true;Stop-Process -Id $p.Id -ErrorAction Stop;$p.WaitForExit(5000)|Out-Null}}
 }
}
$p.Refresh();$log=Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File -Filter '*.log' -ErrorAction SilentlyContinue|Sort-Object LastWriteTime -Descending|Select-Object -First 1
$result=[ordered]@{tag=$Tag;bin=$bin;modules=$m.modules;pid=$p.Id;command=$arg;reason=$reason;elapsed_seconds=[math]::Round(((Get-Date)-$started).TotalSeconds,1);exit_code=if($p.HasExited){$p.ExitCode}else{$null};forced_close=$forced;log=if($log){$log.FullName}else{$null};proof=$proof}
$result|ConvertTo-Json -Depth 5|Set-Content -LiteralPath (Join-Path $app 'run.json') -Encoding utf8NoBOM;$result|ConvertTo-Json -Depth 5
if(Test-Path -LiteralPath $proof){Get-Content -LiteralPath $proof};if($log){Get-Content -LiteralPath $log.FullName -Tail 35}
