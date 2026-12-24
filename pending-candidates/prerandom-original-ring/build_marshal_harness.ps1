param([Parameter(Mandatory=$true)][string]$Repo,[Parameter(Mandatory=$true)][string]$OutputDirectory)
$ErrorActionPreference='Stop'
$r=(Resolve-Path -LiteralPath $Repo).Path
$out=[IO.Path]::GetFullPath($OutputDirectory)
if(Test-Path -LiteralPath $out){throw 'Choose fresh isolated output directory under user home'}
$homePath=[IO.Path]::GetFullPath($HOME).TrimEnd('\')+'\'
if(-not $out.StartsWith($homePath,[StringComparison]::OrdinalIgnoreCase)){throw 'Isolated test output must stay under user home'}
$src=Join-Path $r '.local/ixray-source/src/xrScripts/lmarshal.c'
$inc=Join-Path $r '.local/ixray-source/src/3rd-party/lua'
$lib=(Get-ChildItem (Join-Path $r '.local/build/Engine-x64-Windows/packages') -Directory |Where Name -like '*LuaJIT*'|Select -First 1).FullName+'\lib\lua51.lib'
$vc='C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
if((Get-FileHash -LiteralPath $src).Hash -ne '66F05A5B25A93CB36AB7830B5288476BE011D2BF8ECC9AA7CA7FF9D4C56DC7EB' -or (Get-FileHash -LiteralPath $lib).Hash -ne '0E4A2DE5A5D461ABB7DCF58EC1F725C2BA392B7986A3F8EDD82F355EFC1F8FB3'){throw 'Exact known source/import library changed'}
New-Item -ItemType Directory -Path $out|Out-Null
$cmd='"'+$vc+'" >nul && cl /nologo /LD /TC /O2 /I"'+$inc+'" /Fo"'+$out+'\marshal_test.obj" "'+$src+'" /link /EXPORT:luaopen_marshal /OUT:"'+$out+'\marshal_test.dll" /IMPLIB:"'+$out+'\marshal_test.lib" "'+$lib+'"'
cmd.exe /c $cmd
if($LASTEXITCODE -ne 0){throw 'Standalone exact Marshal harness compile failed'}
Get-FileHash -LiteralPath (Join-Path $out 'marshal_test.dll')
