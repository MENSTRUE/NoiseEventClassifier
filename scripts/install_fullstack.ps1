param(
    [string]$ProjectRoot = 'D:\porto\100 day\day 48',
    [string]$PackageRoot = ''
)
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$ProjectRoot = [IO.Path]::GetFullPath($ProjectRoot)
if (-not $PackageRoot) { $PackageRoot = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path }
$PackageRoot = [IO.Path]::GetFullPath($PackageRoot)
if (!(Test-Path -LiteralPath (Join-Path $ProjectRoot '.git') -PathType Container)) { throw "Not a verified project Git directory: $ProjectRoot" }
if (!(Test-Path -LiteralPath (Join-Path $ProjectRoot 'reports\day48_v4\model_registry.json'))) { throw 'Missing research model_registry.json; do not install into wrong project' }
$paths = @('backend','frontend','docs','scripts')
$files = @(foreach ($folder in $paths) { Get-ChildItem -LiteralPath (Join-Path $PackageRoot $folder) -File -Recurse })
if ($files.Count -lt 12) { throw 'Installer payload incomplete' }
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$backup = Join-Path $env:TEMP ("day48-fullstack-backup-" + $stamp)
New-Item -ItemType Directory -Force -Path $backup | Out-Null
Write-Host "[BACKUP] Modified preexisting files will be backed up at: $backup" -ForegroundColor Cyan
# Preserve existing README / AGENTS rather than replace unreviewed prior work.
$preserve = @('backend/README.md','backend/AGENTS.md','frontend/README.md','frontend/AGENTS.md')
foreach ($file in $files) {
    $relative = $file.FullName.Substring($PackageRoot.Length).TrimStart('\','/').Replace('\','/')
    $dest = Join-Path $ProjectRoot $relative.Replace('/','\')
    if ($relative -in $preserve -and (Test-Path -LiteralPath $dest)) {
        Write-Host "[PRESERVED] $relative (new guide available in release ZIP)"
        continue
    }
    $dir = Split-Path -Parent $dest
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    if (Test-Path -LiteralPath $dest) {
        $oldHash = (Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash
        $newHash = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash
        if ($oldHash -eq $newHash) { Write-Host "[SKIP] $relative"; continue }
        $saved = Join-Path $backup $relative.Replace('/','\')
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $saved) | Out-Null
        Copy-Item -LiteralPath $dest -Destination $saved
        Write-Host "[BACKED UP] $relative" -ForegroundColor Yellow
    }
    Copy-Item -LiteralPath $file.FullName -Destination $dest -Force
    Write-Host "[INSTALLED] $relative" -ForegroundColor Green
}
Write-Host '[DONE] Source installed into fixed root structure.' -ForegroundColor Green
Write-Host 'Next: read docs/id/DEPLOYMENT.md and install verified pretrained checkpoint.'
