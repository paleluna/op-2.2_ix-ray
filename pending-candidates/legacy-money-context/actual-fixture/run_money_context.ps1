[CmdletBinding(SupportsShouldProcess=$true)]
param(
 [Parameter(Mandatory=$true)][string]$GameRoot,
 [Parameter(Mandatory=$true)][ValidatePattern('^[a-z0-9_]{1,24}$')][string]$Tag,
 [ValidatePattern('^bin_ixray_[a-zA-Z0-9_]+$')][string]$Bin='bin_ixray_wave14',
 [ValidateRange(60,600)][int]$TimeoutSeconds=400,[switch]$Execute
)
$ErrorActionPreference='Stop'
$dev=(Resolve-Path -LiteralPath $GameRoot).Path
if(!(Split-Path -Leaf $dev).EndsWith(' dev',[StringComparison]::OrdinalIgnoreCase)){throw 'Only dev game is permitted'}
$exe=(Resolve-Path -LiteralPath (Join-Path $dev "$Bin\xrEngine.exe")).Path
$game=(Resolve-Path -LiteralPath (Join-Path $dev "$Bin\xrGame.dll")).Path
$app=Join-Path $dev "_appdata_ixray_grid_$Tag"
$config=Join-Path $dev "fsgame_grid_$Tag.ltx"
$manifest=Get-Content -LiteralPath (Join-Path $app 'op22_grid_manifest.json') -Raw | ConvertFrom-Json
if($manifest.tag -ne $Tag -or $manifest.bin -ne $Bin -or $manifest.game_root -ne $dev -or (Get-FileHash -LiteralPath $config -Algorithm SHA256).Hash -ne $manifest.config_sha -or (Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash -ne $manifest.engine_sha -or (Get-FileHash -LiteralPath $game -Algorithm SHA256).Hash -ne $manifest.game_sha){throw 'Fixture/binary mismatch'}
if((Get-ChildItem -LiteralPath (Join-Path $app 'logs') -File) -or (Get-ChildItem -LiteralPath (Join-Path $app 'screenshots') -File)){throw 'Fixture already used; fresh aliases required'}
$seed=Join-Path $app ('savedgames/'+$manifest.seed_name+'.scop');$seedFiles=@(Get-ChildItem -LiteralPath (Join-Path $app 'savedgames') -File)
$knownSeed = (($manifest.seed_sha -eq 'e0eb03872fe4f7b68c698bffb47e37078323078d627719b3af87ee634e79c2c0') -and ($manifest.seed_size -eq 2123606))
if ($Bin -eq 'bin_ixray_wave14' -and $manifest.seed_sha -eq '5f0bb4dee73b1983a7db15bf998aa2f181200be44c989951dc44e064082f81e2' -and $manifest.seed_size -eq 2150016 -and $manifest.seed_proof.proof_sha256 -eq 'a8250de2676c42843e0efffcc83f3597b24720cdcf0ee902edbd647c6c7b5f8e' -and (Get-FileHash -LiteralPath $manifest.seed_proof.proof_path -Algorithm SHA256).Hash -eq $manifest.seed_proof.proof_sha256){$knownSeed=$true}
if($seedFiles.Count -ne 1 -or !$knownSeed -or (Get-Item -LiteralPath $seed).Length -ne $manifest.seed_size -or (Get-FileHash -LiteralPath $seed -Algorithm SHA256).Hash -ne $manifest.seed_sha -or (Get-FileHash -LiteralPath $manifest.seed_source -Algorithm SHA256).Hash -ne $manifest.seed_sha){throw 'Immutable IX seed mismatch'}
$proof=Join-Path $app "op22_money_context_$Tag.probe"
if(Test-Path -LiteralPath $proof){throw 'Existing fixture proof'}
$arg="-fsltx $($manifest.fsgame) -silent_error_mode -start server($($manifest.seed_name)/single/alife/load) client(localhost)"
Write-Output "Verified fresh IX postquest disposable load only $exe $arg"
if(!$Execute){return}
if(!$PSCmdlet.ShouldProcess($dev,'Launch controlled native money context native physical test')){return}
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
 if((Test-Path -LiteralPath $proof) -and (Select-String -LiteralPath $proof -Pattern '^MONEY_CONTEXT_ACTUAL_PASS' -Quiet)){$reason='probe_pass_request';Start-Sleep -Seconds 3;break}
 if((Test-Path -LiteralPath $proof) -and (Select-String -LiteralPath $proof -Pattern '^INCONCLUSIVE' -Quiet)){$reason='probe_inconclusive';Start-Sleep -Seconds 2;break}
}
if(!$p.HasExited){
 $live=Get-Process -Id $p.Id -ErrorAction SilentlyContinue
 if($live -and $live.Path -eq $exe -and $live.StartTime -ge $started.AddSeconds(-3)){
  $live.CloseMainWindow()|Out-Null
  if(!$p.WaitForExit(8000)){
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
$result=[ordered]@{tag=$Tag;bin=$Bin;pid=$p.Id;command=$arg;reason=$reason;elapsed_seconds=[math]::Round(((Get-Date)-$started).TotalSeconds,1);exit_code=if($p.HasExited){$p.ExitCode}else{$null};log=if($log){$log.FullName}else{$null};proof=$proof;engine_sha=(Get-FileHash -LiteralPath $exe -Algorithm SHA256).Hash;game_sha=(Get-FileHash -LiteralPath $game -Algorithm SHA256).Hash}
$result | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath (Join-Path $app 'op22_grid_run.json') -Encoding utf8NoBOM
$result | ConvertTo-Json -Depth 3
if(Test-Path -LiteralPath $proof){Get-Content -LiteralPath $proof}
if($log){Get-Content -LiteralPath $log.FullName -Tail 35}

