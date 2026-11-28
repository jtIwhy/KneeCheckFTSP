$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$python = Join-Path $PSScriptRoot "venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    throw "Project virtual environment not found at $python. Create it and install requirements.txt first."
}

& $python -m pip install -r requirements-build.txt
if ($LASTEXITCODE -ne 0) { throw "Could not install the PyInstaller build dependency." }

& $python -m PyInstaller --clean --noconfirm KneeCheck.spec
if ($LASTEXITCODE -ne 0) { throw "PyInstaller did not complete successfully." }

$compilerCandidates = @(
    (Get-Command ISCC.exe -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source -ErrorAction SilentlyContinue),
    "$env:USERPROFILE\AppData\Local\Programs\Inno Setup 6\ISCC.exe",
    "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe",
    "$env:ProgramFiles\Inno Setup 6\ISCC.exe"
) | Where-Object { $_ -and (Test-Path -LiteralPath $_) }

if ($compilerCandidates) {
    $compile = Start-Process -FilePath $compilerCandidates[0] `
        -ArgumentList 'KneeCheck.iss' -WorkingDirectory $PSScriptRoot `
        -Wait -PassThru -NoNewWindow
    if ($compile.ExitCode -ne 0) { throw "Inno Setup could not create the installer." }
    Write-Host "Installer created: $PSScriptRoot\dist\KneeCheck-Setup2.exe"
} else {
    Write-Host "App bundle created: $PSScriptRoot\dist\KneeCheck"
    Write-Host "To create the installable setup file, install Inno Setup 6 and run this script again."
}
