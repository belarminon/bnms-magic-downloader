#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

echo "=========================================="
echo "  Downloader de Videoaulas - Iniciando"
echo "=========================================="
echo ""

if ! command -v python3 &> /dev/null; then
    echo "[ERRO] python3 não encontrado."
    echo "Instale o Python 3.10+ pelo gerenciador de pacotes do seu sistema ou em https://www.python.org/downloads/"
    exit 1
fi

if [ ! -f ".venv/bin/python" ]; then
    echo "Criando ambiente virtual isolado (.venv)..."
    python3 -m venv .venv
fi

echo "Verificando e instalando dependências no .venv..."
.venv/bin/python -m pip install -r requirements.txt --quiet

echo ""
echo "Executando baixar_aulas.py..."
.venv/bin/python baixar_aulas.py

echo ""
echo "Processo finalizado!"