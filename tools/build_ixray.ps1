[CmdletBinding(SupportsShouldProcess=$true)]
param(
    [Parameter(Mandatory=$true)][string]$SourceRoot,
    [ValidateSet('RelWithDebInfo','Debug')][string]$Configuration='RelWithDebInfo',
    [ValidateSet('Engine-x64-Windows','Engine-x64-NonUnity')][string]$Preset='Engine-x64-Windows',
    [switch]$Execute,
    [switch]$ConfigureOnly,
    [switch]$BuildOnly,
    [switch]$LuaDebug,
    [switch]$FreshGameLink,
    [switch]$FreshUILink,
    [ValidateRange(1,8)][int]$Parallel=1,
    [ValidateRange(1,8)][int]$CompilerJobs=2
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
if($ConfigureOnly -and $BuildOnly){throw 'ConfigureOnly and BuildOnly are mutually exclusive.'}
if(($FreshGameLink -or $FreshUILink) -and $ConfigureOnly){throw 'Fresh link requires a build.'}
$BuildName=$Preset
if($LuaDebug){$BuildName+='-LuaDebug'}
$Build=Join-Path $Local ("build\{0}" -f $BuildName)
$Logs=Join-Path $Local 'reports\build'
$CMake=$null
$VSWhere=Join-Path ([Environment]::GetEnvironmentVariable('ProgramFiles(x86)')) 'Microsoft Visual Studio\Installer\vswhere.exe'
$VS=$null
if(Test-Path -LiteralPath $VSWhere){$VS=& $VSWhere -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath}
if($VS){
    $Bundled=Join-Path $VS 'Common7\IDE\CommonExtensions\Microsoft\CMake\CMake\bin\cmake.exe'
    if(Test-Path -LiteralPath $Bundled){$CMake=Get-Command $Bundled}
}
if(!$CMake){$CMake=Get-Command cmake -ErrorAction SilentlyContinue}
if(!$CMake){throw 'CMake >=3.26 not found. Ask user to install VS Build Tools/CMake before build.'}
if(!$VS){throw 'MSVC x64 / VS 2022 Build Tools not detected.'}
$VersionOutput=& $CMake.Source --version
if($LASTEXITCODE -ne 0 -or $VersionOutput[0] -notmatch '(\d+\.\d+\.\d+)'){throw 'Cannot determine CMake version'}
if([version]$Matches[1] -lt [version]'3.26.0'){throw 'CMake 3.26 or newer is required by CMakeLists.txt.'}
# Prefer the verified bundled CMake 3.x for upstream dependencies.
$Configure=@('--preset',$Preset,'-B',$Build,'-DCMAKE_TLS_VERIFY=ON')
if($LuaDebug){$Configure+='-DIXRAY_LDEBUG=ON'}else{$Configure+='-DIXRAY_LDEBUG=OFF'}
$BuildArgs=@('--build',$Build,'--config',$Configuration,'--parallel',"$Parallel")
Write-Output ("CMake: "+$CMake.Source)
if(!$BuildOnly){Write-Output ("Configure: cmake "+($Configure -join ' '))}
if(!$ConfigureOnly){Write-Output ("Build: cmake "+($BuildArgs -join ' ')+" (MSVC /MP$CompilerJobs)")}
if($FreshGameLink){Write-Output 'Fresh xrGame LTCG: archive only generated DLL/PDB/IOBJ/IPDB before link.'}
if($FreshUILink){Write-Output 'Fresh xrUI LTCG: archive only generated DLL/PDB/IOBJ/IPDB before link.'}
if(!$Execute){Write-Output 'Dry run. No build executed. Use -Execute only with the verified .local source and toolchain.';return}
if(!$PSCmdlet.ShouldProcess($Build,'Configure and build pinned IX-Ray inside repository; dependencies may be downloaded')){return}
if($BuildOnly -and !(Test-Path -LiteralPath (Join-Path $Build 'IXRay.sln'))){throw 'BuildOnly requires an already generated IXRay.sln; configure first.'}
New-Item -ItemType Directory -Path $Build,$Logs -Force|Out-Null
$env:NUGET_PACKAGES=Join-Path $Local 'nuget\packages'
$env:NUGET_HTTP_CACHE_PATH=Join-Path $Local 'nuget\http-cache'
$env:NUGET_PLUGINS_CACHE_PATH=Join-Path $Local 'nuget\plugins-cache'
$env:NUGET_SCRATCH=Join-Path $Local 'nuget\scratch'
$env:DOTNET_CLI_HOME=Join-Path $Local 'dotnet'
$Stamp=Get-Date -Format 'yyyyMMdd-HHmmss'
# C++ layout changes can leave stale member offsets in incremental LTCG even after all unity units compile.
# Preserve the prior generated outputs instead of deleting them; missing IPDB/IOBJ forces full LTCG.
$FreshModules=@()
if($FreshGameLink){$FreshModules+='xrGame'}
if($FreshUILink){$FreshModules+='xrUI'}
foreach($Module in $FreshModules){
    $BuildRoot=(Resolve-Path -LiteralPath $Build).Path
    $Generated=@("bin/$Configuration/$Module.dll","bin/$Configuration/$Module.pdb","src/$Module/$Module.dir/$Configuration/$Module.iobj","src/$Module/$Module.dir/$Configuration/$Module.ipdb")
    $Plan=@()
    foreach($Relative in $Generated){
        $Candidate=Join-Path $BuildRoot $Relative
        if(Test-Path -LiteralPath $Candidate -PathType Leaf){
            $Resolved=(Resolve-Path -LiteralPath $Candidate).Path
            if(!$Resolved.StartsWith($BuildRoot.TrimEnd('\')+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Unexpected generated output location'}
            $Plan+=@([pscustomobject]@{path=$Resolved;name=(Split-Path -Leaf $Resolved);sha256=(Get-FileHash -LiteralPath $Resolved -Algorithm SHA256).Hash})
        }
    }
    if($Plan.Count -gt 0){
        $Archive=Join-Path $Logs "$Stamp-$Module-prior-link"
        if(Test-Path -LiteralPath $Archive){throw 'Link archive already exists; choose a fresh build stamp'}
        New-Item -ItemType Directory -Path $Archive|Out-Null
        $Plan|ConvertTo-Json -Depth 4|Set-Content -LiteralPath (Join-Path $Archive 'manifest.json') -Encoding utf8NoBOM
        foreach($Entry in $Plan){
            if((Get-FileHash -LiteralPath $Entry.path -Algorithm SHA256).Hash -ne $Entry.sha256){throw 'Generated cache changed during archive; stop concurrent builds'}
            Move-Item -LiteralPath $Entry.path -Destination $Archive
            if((Get-FileHash -LiteralPath (Join-Path $Archive $Entry.name) -Algorithm SHA256).Hash -ne $Entry.sha256){throw 'Archived cache hash mismatch'}
        }
    }
}
# _CL_ is appended by CL after project options, so limits upstream /MP safely.
$PreviousCL=$env:_CL_
$env:_CL_=((@($PreviousCL,"/MP$CompilerJobs") -join ' ').Trim())
Push-Location -LiteralPath $Source
try{
    if(!$BuildOnly){
        & $CMake.Source @Configure 2>&1|Tee-Object -FilePath (Join-Path $Logs "$Stamp-configure.log")
        if($LASTEXITCODE -ne 0){throw 'Configuration failed, see log'}
    }
    if(!$ConfigureOnly){
        & $CMake.Source @BuildArgs 2>&1|Tee-Object -FilePath (Join-Path $Logs "$Stamp-build.log")
        if($LASTEXITCODE -ne 0){throw 'Build failed, see log'}
    }
}finally{Pop-Location; $env:_CL_=$PreviousCL}
if($ConfigureOnly){Write-Output 'Configuration finished; no engine compilation or game deployment.'}else{Write-Output 'Build finished. Check matching PDB and executable. No game files copied or deployed.'}

