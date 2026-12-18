param(
    [Parameter(Mandatory=$true)][string]$WorkspaceRoot,
    [Parameter(Mandatory=$true)][string]$PythonPath,
    [Parameter(Mandatory=$true)][string]$BashPath
)
$ErrorActionPreference='Stop'
$taskRoot=(Resolve-Path -LiteralPath $WorkspaceRoot).Path
$env:CC="$taskRoot/work/toolchains/llvm-mingw-20261202-ucrt-x86_64/bin/i686-w64-mingw32-clang.exe"
$env:WINDRES="$taskRoot/work/toolchains/llvm-mingw-20261202-ucrt-x86_64/bin/i686-w64-mingw32-windres.exe"
$env:PY=(Resolve-Path -LiteralPath $PythonPath).Path
Set-Location "$taskRoot/work/ageofai-update-00166b37"
& $BashPath build.sh *> ..\build-00166b37.log
$code = $LASTEXITCODE
Get-Content ..\build-00166b37.log -Tail 35
exit $code
