param(
    [string]$GameRoot = 'C:\Games\GOG\Empire Earth Gold',
    [string]$RepositoryRoot = ''
)
$ErrorActionPreference = 'Stop'
if (Get-Process 'Empire Earth','EE-AOC' -ErrorAction SilentlyContinue) { throw 'Feche os dois jogos antes de restaurar.' }
$root = [IO.Path]::GetFullPath($GameRoot).TrimEnd('\')
$backup = Join-Path $root 'backup-circular-initiative-20261214-092455'
$entries = Get-Content -Raw -LiteralPath (Join-Path $backup 'state.json') | ConvertFrom-Json
$metadata = Get-Content -Raw -LiteralPath (Join-Path $backup 'metadata.json') | ConvertFrom-Json
function FileHash([string]$path) {
    $stream = [IO.File]::OpenRead($path)
    try {
        $sha = [Security.Cryptography.SHA256]::Create()
        try { return ([BitConverter]::ToString($sha.ComputeHash($stream))).Replace('-','').ToLowerInvariant() }
        finally { $sha.Dispose() }
    } finally { $stream.Dispose() }
}
function CheckedPath([string]$base, [string]$relative) {
    $path = [IO.Path]::GetFullPath((Join-Path $base $relative))
    if (-not $path.StartsWith($base.TrimEnd('\')+'\',[StringComparison]::OrdinalIgnoreCase)) { throw "Caminho fora da pasta esperada: $relative" }
    return $path
}
# Validate every target and backup before changing any file.
foreach ($entry in $entries) {
    $target = CheckedPath $root $entry.path
    if (Test-Path -LiteralPath $target) {
        $hash = FileHash $target
        if ($hash -ne $entry.after_sha256 -and $hash -ne $entry.before_sha256) { throw "Arquivo alterado depois desta etapa: $($entry.path)" }
    } elseif ($entry.existed) { throw "Arquivo original ausente: $($entry.path)" }
    if ($entry.existed) {
        $source = CheckedPath $backup $entry.path
        if ((FileHash $source) -ne $entry.before_sha256) { throw "Backup divergente: $($entry.path)" }
    }
}
if ($RepositoryRoot) {
    $manifest = Join-Path $RepositoryRoot 'reports/installation-manifest.json'
    $current = FileHash $manifest
    if ($current -ne $metadata.snapshot_after_sha256 -and $current -ne $metadata.snapshot_before_sha256) { throw 'O manifesto mudou depois desta etapa; preserve essa edicao antes de restaurar.' }
    if ((FileHash (Join-Path $backup 'installation-manifest-before.json')) -ne $metadata.snapshot_before_sha256) { throw 'Backup do manifesto divergente.' }
}
foreach ($entry in $entries) {
    $target = CheckedPath $root $entry.path
    if ($entry.existed) { Copy-Item -LiteralPath (CheckedPath $backup $entry.path) -Destination $target -Force }
    elseif (Test-Path -LiteralPath $target) { Remove-Item -LiteralPath $target }
}
if ($RepositoryRoot) { Copy-Item -LiteralPath (Join-Path $backup 'installation-manifest-before.json') -Destination $manifest -Force }
Write-Output 'Restaurado o estado anterior aos controles circulares. O backup foi preservado.'
