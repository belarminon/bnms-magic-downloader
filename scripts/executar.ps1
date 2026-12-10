Set-Location "$PSScriptRoot\.."

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "  Downloader de Videoaulas - Iniciando" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "[ERRO] Python nao encontrado no PATH." -ForegroundColor Red
    Write-Host "Instale em https://www.python.org/downloads/ marcando 'Add Python to PATH'."
    Read-Host "Pressione Enter para sair"
    exit 1
}

if (-not (Test-Path ".venv\Scripts\python.exe")) {
    Write-Host "Criando ambiente virtual isolado (.venv)..." -ForegroundColor Yellow
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERRO] Falha ao criar o ambiente virtual." -ForegroundColor Red
        Read-Host "Pressione Enter para sair"
        exit 1
    }
}

Write-Host "Verificando e instalando dependencias no .venv..." -ForegroundColor Yellow
.venv\Scripts\python.exe -m pip install -r requirements.txt --quiet
if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERRO] Falha ao instalar dependencias." -ForegroundColor Red
    Read-Host "Pressione Enter para sair"
    exit 1
}

Write-Host "`nExecutando baixar_aulas.py..." -ForegroundColor Green
.venv\Scripts\python.exe baixar_aulas.py

Write-Host "`nProcesso finalizado!" -ForegroundColor Cyan
Read-Host "Pressione Enter para sair"