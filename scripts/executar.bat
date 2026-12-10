@echo off
chcp 65001 >nul
cd /d "%~dp0.."

echo ==========================================
echo   Downloader de Videoaulas - Iniciando
echo ==========================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado no PATH.
    echo Instale o Python em https://www.python.org/downloads/
    echo Lembre-se de marcar a opcao "Add Python to PATH" na instalacao.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo Criando ambiente virtual isolado (.venv)...
    python -m venv .venv
    if errorlevel 1 (
        echo [ERRO] Falha ao criar o ambiente virtual.
        pause
        exit /b 1
    )
)

echo Verificando e instalando dependencias no .venv...
.venv\Scripts\python.exe -m pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo [ERRO] Falha ao instalar dependencias.
    pause
    exit /b 1
)

echo.
echo Executando baixar_aulas.py...
.venv\Scripts\python.exe baixar_aulas.py

echo.
echo Processo finalizado!
pause