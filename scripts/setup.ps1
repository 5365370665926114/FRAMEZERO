$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")
if (!(Get-Command python -ErrorAction SilentlyContinue)) { throw "Instale Python 3.11+." }
python -m venv .venv
if ($LASTEXITCODE -ne 0) { throw "Falha ao criar venv" }
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw "Falha ao instalar dependencias" }
& .\.venv\Scripts\python.exe engine/framezero.py doctor
Write-Host "Use .\.venv\Scripts\Activate.ps1 ou execute o Python da venv diretamente."
