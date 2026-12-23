$ErrorActionPreference = 'Stop'
$reportDir = Split-Path -Parent $PSScriptRoot
Push-Location $reportDir
try {
    & xelatex "-interaction=nonstopmode" "-halt-on-error" "-aux-directory=build" "-output-directory=." "Lab1_Report.tex"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    & xelatex "-interaction=nonstopmode" "-halt-on-error" "-aux-directory=build" "-output-directory=." "Lab1_Report.tex"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
} finally {
    Pop-Location
}
