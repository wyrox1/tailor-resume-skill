# Windows x64. Run in PowerShell with WinGet available.
[CmdletBinding()]
param([switch]$CheckOnly)
$ErrorActionPreference = 'Stop'
$check = Join-Path $PSScriptRoot 'check-deps.py'

function Update-ResumePath {
    $parts = @(
        [Environment]::GetEnvironmentVariable('Path', 'User')
        [Environment]::GetEnvironmentVariable('Path', 'Machine')
        "$env:LOCALAPPDATA\Programs\MiKTeX\miktex\bin\x64"
        "$env:LOCALAPPDATA\Microsoft\WinGet\Links"
        "$env:SystemDrive\Strawberry\perl\bin"
        $env:Path
    )
    $env:Path = ($parts | Where-Object { $_ }) -join ';'
}

function Test-ResumePython {
    $python = Get-Command python.exe -ErrorAction SilentlyContinue
    if (!$python -or $python.Source -like '*\Microsoft\WindowsApps\*') { return $false }
    & python.exe -c 'import sys; sys.exit(sys.version_info < (3, 9))'
    return ($LASTEXITCODE -eq 0)
}

function Install-ResumePackage {
    param([string]$Package, [string[]]$Extra = @())
    if (!(Get-Command winget.exe -ErrorAction SilentlyContinue)) {
        throw 'Install App Installer (WinGet) and reopen PowerShell.'
    }
    & winget.exe install --exact --id $Package --source winget --silent @Extra
    if ($LASTEXITCODE -ne 0) { throw "WinGet failed for $Package. Check the installer output." }
    Update-ResumePath
}

if ($CheckOnly) {
    if ($env:OS -eq 'Windows_NT') { & python.exe $check }
    else { & python3 $check }
    exit $LASTEXITCODE
}
if (Test-ResumePython) {
    & python.exe $check
    if ($LASTEXITCODE -eq 0) { exit 0 }
} else {
    Install-ResumePackage 'Python.Python.3.13' @('--scope', 'user')
}
if (!(Get-Command xelatex.exe -ErrorAction SilentlyContinue) -and
    !(Get-Command miktex.exe -ErrorAction SilentlyContinue)) {
    Install-ResumePackage 'MiKTeX.MiKTeX' @('--scope', 'user')
}
$engine = Get-Command xelatex.exe -ErrorAction SilentlyContinue
if ((Get-Command miktex.exe -ErrorAction SilentlyContinue) -and
    (!$engine -or $engine.Source -match 'miktex')) {
    if (!(Get-Command perl.exe -ErrorAction SilentlyContinue)) {
        Install-ResumePackage 'StrawberryPerl.StrawberryPerl'
    }
    & miktex.exe packages update-package-database
    if ($LASTEXITCODE -ne 0) { throw 'MiKTeX package index refresh failed.' }
    $packages = @('latexmk', 'miktex-xetex', 'xetex', 'xecjk', 'fontspec', 'notocjksc', 'tex-gyre',
                  'geometry', 'enumitem', 'titlesec', 'latex-tools', 'graphics', 'xcolor', 'hyperref')
    & miktex.exe --enable-installer packages install @packages
    if ($LASTEXITCODE -ne 0) { throw 'MiKTeX package installation failed.' }
}
$missing = @('pdfinfo.exe', 'pdftotext.exe', 'pdftoppm.exe') | Where-Object {
    !(Get-Command $_ -ErrorAction SilentlyContinue)
}
if ($missing) { Install-ResumePackage 'oschwartz10612.Poppler' }
& python.exe $check
exit $LASTEXITCODE
