param(
 [string]$GameRoot,
 [switch]$DryRun,
 [switch]$PerformanceProfile
)
$ErrorActionPreference='Stop'
if(-not $GameRoot){$GameRoot=Read-Host 'Pasta da colecao Empire Earth Gold'}
$arguments=@((Join-Path $PSScriptRoot 'installer\install.py'),'install','--root',$GameRoot)
if($DryRun){$arguments+='--dry-run'}
if($PerformanceProfile){$arguments+='--performance-profile'}
if(Get-Command py -ErrorAction SilentlyContinue){& py -3 @arguments}
elseif(Get-Command python -ErrorAction SilentlyContinue){& python @arguments}
else{throw 'Instale Python 3.10 ou superior em https://www.python.org/downloads/windows/ e tente novamente.'}
exit $LASTEXITCODE
