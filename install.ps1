# Install agent-study-skills into your agent's skills directory.
# Usage: .\install.ps1 [target-dir]   (default: $HOME\.claude\skills)
param([string]$Target = "$HOME\.claude\skills")
$Src = Join-Path $PSScriptRoot "skills"
New-Item -ItemType Directory -Force -Path $Target | Out-Null
$count = 0
Get-ChildItem -Directory $Src | ForEach-Object {
    Copy-Item -Recurse -Force $_.FullName (Join-Path $Target $_.Name)
    Write-Host "installed: $($_.Name)"
    $count++
}
Write-Host "Done: $count skills installed to $Target"
