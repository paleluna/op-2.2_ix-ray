[CmdletBinding(SupportsShouldProcess=$true)]
param(
    [Parameter(Mandatory=$true)][string]$SourceRoot,
    [ValidateSet('RelWithDebInfo','Debug')][string]$Configuration='RelWithDebInfo',
    [ValidateSet('Engine-x64-Windows','Engine-x64-NonUnity')][string]$Preset='Engine-x64-Windows',
    [switch]$Execute,
    [switch]$LuaDebug,
    [ValidateRange(1,8)][int]$Parallel=2
)
$ErrorActionPreference='Stop'
$Repo=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$Local=Join-Path $Repo '.local'
$Source=(Resolve-Path -LiteralPath $SourceRoot).Path
$Prefix=$Local.TrimEnd('\')+'\'
if(!$Source.StartsWith($Prefix,[StringComparison]::OrdinalIgnoreCase)){throw 'Build source must be inside repo\.local; external snapshot is read-only.'}
foreach($File in 'CMakeLists.txt','CMakePresets.json','cmake\msvc.cmake','cmake\packages\nuget\nuget.cmake','src\CMakeLists.txt'){
    if(!(Test-Path -LiteralPath (Join-Path $Source $File))){throw "Missing source build file: $File. Use complete pinned checkout."}
}
$Expected='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
$Actual=git -C $Source rev-parse HEAD
if($LASTEXITCODE -ne 0 -or $Actual -ne $Expected){throw 'Source commit does not match pinned reference. Confirm Codex source base before building.'}
$Build=Join-Path $Local ("build\{0}" -f $Preset)
$Logs=Join-Path $Local 'reports\build'
$CMake=Get-Command cmake -ErrorAction SilentlyContinue
$VSWhere=Join-Path ([Environment]::GetEnvironmentVariable('ProgramFiles(x86)')) 'Microsoft Visual Studio\Installer\vswhere.exe'
$VS=$null
if(Test-Path -LiteralPath $VSWhere){$VS=& $VSWhere -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath}
if(!$CMake -and $VS){
    $Bundled=Join-Path $VS 'Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin\cmake.exe'
    if(Test-Path -LiteralPath $Bundled){$CMake=Get-Command $Bundled}
}
if(!$CMake){throw 'CMake >=3.26 not found. Ask user to install VS Build Tools/CMake before build.'}
if(!$VS){throw 'MSVC x64 / VS 2022 Build Tools not detected.'}
$VersionOutput=& $CMake.Source --version
if($LASTEXITCODE -ne 0 -or $VersionOutput[0] -notmatch '(\d+\.\d+\.\d+)'){throw 'Cannot determine CMake version'}
if([version]$Matches[1] -lt [version]'3.26.0'){throw 'CMake 3.26 or newer is required by CMakeLists.txt.'}
$Configure=@('--preset',$Preset,'-B',$Build)
if($LuaDebug){$Configure+='-DIXRAY_LDEBUG=ON'}
$BuildArgs=@('--build',$Build,'--config',$Configuration,'--parallel',"$Parallel")
Write-Output ("Configure: cmake "+($Configure -join ' '))
Write-Output ("Build: cmake "+($BuildArgs -join ' '))
if(!$Execute){Write-Output 'Dry run. No build executed. Use -Execute only with the verified .local source and toolchain.';return}
if(!$PSCmdlet.ShouldProcess($Build,'Configure and build pinned IX-Ray inside repository; dependencies may be downloaded')){return}
New-Item -ItemType Directory -Path $Build,$Logs -Force|Out-Null
$Stamp=Get-Date -Format 'yyyyMMdd-HHmmss'
Push-Location -LiteralPath $Source
try{
    & $CMake.Source @Configure 2>&1|Tee-Object -FilePath (Join-Path $Logs "$Stamp-configure.log")
    if($LASTEXITCODE -ne 0){throw 'Configuration failed, see log'}
    & $CMake.Source @BuildArgs 2>&1|Tee-Object -FilePath (Join-Path $Logs "$Stamp-build.log")
    if($LASTEXITCODE -ne 0){throw 'Build failed, see log'}
}finally{Pop-Location}
Write-Output 'Build finished. Check matching PDB and executable. No game files copied or deployed.'

