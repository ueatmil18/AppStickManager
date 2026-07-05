Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectRoot = [System.IO.Path]::GetFullPath((Join-Path $scriptRoot ".."))
$distRoot = [System.IO.Path]::GetFullPath((Join-Path $projectRoot "dist"))
$buildRoot = [System.IO.Path]::GetFullPath((Join-Path $projectRoot "build"))
$finalDist = [System.IO.Path]::GetFullPath((Join-Path $distRoot "AppStickManager"))

Write-Host "Project root: $projectRoot"
Write-Host "Dist root:    $distRoot"
Write-Host "Build root:   $buildRoot"

function Assert-InProject([string]$targetPath) {
    $normalizedProject = [System.IO.Path]::GetFullPath($projectRoot)
    $normalizedTarget = [System.IO.Path]::GetFullPath($targetPath)
    if (-not $normalizedTarget.StartsWith($normalizedProject, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "Ruta fuera del proyecto: $normalizedTarget"
    }
}

Assert-InProject $distRoot
Assert-InProject $buildRoot
Assert-InProject $finalDist

Push-Location $projectRoot
try {
    python -m pip install -r requirements.txt

    if (Test-Path -LiteralPath $buildRoot) {
        Remove-Item -LiteralPath $buildRoot -Recurse -Force
    }
    if (Test-Path -LiteralPath $distRoot) {
        Remove-Item -LiteralPath $distRoot -Recurse -Force
    }

    python -m PyInstaller --noconfirm --clean AppStickManager.spec

    if (-not (Test-Path -LiteralPath $finalDist)) {
        throw "No se genero la carpeta final: $finalDist"
    }

    Copy-Item -LiteralPath (Join-Path $projectRoot "README.md") -Destination $finalDist -Force
    Copy-Item -LiteralPath (Join-Path $projectRoot "CHANGELOG.md") -Destination $finalDist -Force

    $docsSource = Join-Path $projectRoot "docs"
    $docsDestination = Join-Path $finalDist "docs"
    Copy-Item -LiteralPath $docsSource -Destination $docsDestination -Recurse -Force

    foreach ($excluded in @("workspace", "exports", "cache", "logs")) {
        $excludedPath = Join-Path $finalDist $excluded
        if (Test-Path -LiteralPath $excludedPath) {
            Remove-Item -LiteralPath $excludedPath -Recurse -Force
        }
    }

    $exePath = Join-Path $finalDist "AppStickManager.exe"
    if (-not (Test-Path -LiteralPath $exePath)) {
        throw "No se encontro el ejecutable esperado: $exePath"
    }

    Write-Host "Build completado: $exePath"
}
finally {
    Pop-Location
}
