param(
 [Parameter(Mandatory=$true)][string]$GameRoot,
 [switch]$DryRun,
 [switch]$Force
)
$ErrorActionPreference='Stop'
$arguments=@((Join-Path $PSScriptRoot 'installer\install.py'),'uninstall','--root',$GameRoot)
if($DryRun){$arguments+='--dry-run'}
if($Force){$arguments+='--force'}
if(Get-Command py -ErrorAction SilentlyContinue){& py -3 @arguments}
elseif(Get-Command python -ErrorAction SilentlyContinue){& python @arguments}
else{throw 'Python 3.10 ou superior e necessario.'}
exit $LASTEXITCODE
