param([Parameter(Mandatory=$true)][string]$Stage,[string]$Fxc='C:\Program Files (x86)\Windows Kits\10\bin\10.0.22621.0\x64\fxc.exe')
$ErrorActionPreference='Stop'; $root=(Resolve-Path -LiteralPath $Stage).Path
if(-not (Test-Path -LiteralPath (Join-Path $root 'NATIVE_WEATHER_FORMAT.json')) -or -not (Test-Path -LiteralPath (Join-Path $root 'shader-before'))){throw 'Use generated isolated review stage'}
$base=@('/nologo','/T','ps_3_0','/E','main','/Zpr','/D','SMAP_size=2048','/D','SSAO_QUALITY=1','/D','FP16_FILTER=1','/D','FP16_BLEND=1','/D','USE_HWSMAP=1','/D','USE_HWSMAP_PCF=1')
$legacy=@('/D','USE_LEGACY_LIGHT=1','/D','USE_SOC_LIGHTING=1','/D','USE_DIFFUSE_SKY_COLOR=1','/D','USE_LEGACY_SKY_TONEMAP=1')
$cases=@(@{name='active';flags=$legacy;shader='combine_1.ps.hlsl'},@{name='modern';flags=@();shader='combine_1.ps.hlsl'},@{name='bgra';flags=$legacy+@('/D','USE_BGRA_SKYCOLOR=1');shader='combine_1.ps.hlsl'},@{name='forward';flags=$legacy;shader='forward_base.ps.hlsl'})
foreach($case in $cases){foreach($state in ('before','after')){
 $source=Join-Path $root "shader-$state";$target=Join-Path $root "$($case.name)-$state.cso";$asm=Join-Path $root "$($case.name)-$state.asm"; $args=$base+$case.flags+@('/I',$source,'/Fo',$target,'/Fc',$asm,(Join-Path $source $case.shader)); & $Fxc @args; if($LASTEXITCODE -ne 0){throw "$($case.name)-$state compile failed"}; Write-Output "$($case.name)-$state exit=0"
}}; foreach($case in $cases){$b=(Get-FileHash -LiteralPath (Join-Path $root "$($case.name)-before.cso")).Hash;$a=(Get-FileHash -LiteralPath (Join-Path $root "$($case.name)-after.cso")).Hash; if(($a -ne $b) -ne ($case.name -eq 'active')){throw 'control changed unexpectedly'}; Write-Output "$($case.name): before=$b after=$a"}
