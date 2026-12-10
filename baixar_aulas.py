import json
from datetime import datetime
from pathlib import Path
import yt_dlp

# Configurações de arquivos e pastas
ARQUIVO_URLS = Path("urls.txt")
PASTA_DOWNLOADS = Path("downloads")
JSON_SUCESSO = Path("sucesso.json")
JSON_ERRO = Path("erro.json")

# Navegador usado como fallback na 2ª tentativa (caso a 1ª sem cookies falhe)
# Opções comuns: "chrome", "edge", "firefox", "brave", "opera"
# Deixe como None para desativar a 2ª tentativa com cookies
NAVEGADOR = "chrome"


def carregar_urls(caminho: Path) -> list[str]:
    if not caminho.exists():
        print(f"Arquivo '{caminho}' não encontrado. Crie-o com uma URL por linha.")
        return []

    with caminho.open("r", encoding="utf-8") as f:
        return [
            linha.strip()
            for linha in f
            if linha.strip() and not linha.strip().startswith("#")
        ]


def tentar_download(url: str, usar_cookies: bool = False) -> dict:
    opcoes_ytdlp = {
        "outtmpl": str(PASTA_DOWNLOADS / "%(title)s [%(id)s].%(ext)s"),
        "format": "best",
        "quiet": False,
        "no_warnings": True,
        "ignoreerrors": False,
    }

    if usar_cookies and NAVEGADOR:
        opcoes_ytdlp["cookiesfrombrowser"] = (NAVEGADOR,)

    with yt_dlp.YoutubeDL(opcoes_ytdlp) as ydl:
        info = ydl.extract_info(url, download=True)
        return {
            "titulo": info.get("title", "Sem título"),
            "arquivo": ydl.prepare_filename(info),
        }


def baixar_videos():
    urls = carregar_urls(ARQUIVO_URLS)
    if not urls:
        return

    PASTA_DOWNLOADS.mkdir(exist_ok=True)

    sucessos = []
    erros = []

    print(f"Iniciando download de {len(urls)} vídeo(s)...\n")

    for i, url in enumerate(urls, start=1):
        print(f"[{i}/{len(urls)}] Processando: {url}")
        try:
            # 1ª tentativa: sem cookies
            resultado = tentar_download(url, usar_cookies=False)
            sucessos.append({
                "url": url,
                "titulo": resultado["titulo"],
                "arquivo": resultado["arquivo"],
                "usou_cookies": False,
                "data_hora": datetime.now().isoformat(),
            })
            print(" -> Sucesso (sem cookies)!\n")

        except Exception as erro_1:
            if not NAVEGADOR:
                erros.append({
                    "url": url,
                    "erro": str(erro_1),
                    "data_hora": datetime.now().isoformat(),
                })
                print(f" -> Erro ao baixar: {erro_1}\n")
                continue

            print(f" -> 1ª tentativa falhou. Tentando novamente com cookies do '{NAVEGADOR}'...")
            try:
                # 2ª tentativa: com cookies do navegador
                resultado = tentar_download(url, usar_cookies=True)
                sucessos.append({
                    "url": url,
                    "titulo": resultado["titulo"],
                    "arquivo": resultado["arquivo"],
                    "usou_cookies": True,
                    "data_hora": datetime.now().isoformat(),
                })
                print(" -> Sucesso (com cookies)!\n")

            except Exception as erro_2:
                erros.append({
                    "url": url,
                    "erro_tentativa_1": str(erro_1),
                    "erro_tentativa_2": str(erro_2),
                    "data_hora": datetime.now().isoformat(),
                })
                print(f" -> Erro na 2ª tentativa: {erro_2}\n")

    with JSON_SUCESSO.open("w", encoding="utf-8") as f:
        json.dump(sucessos, f, ensure_ascii=False, indent=4)

    with JSON_ERRO.open("w", encoding="utf-8") as f:
        json.dump(erros, f, ensure_ascii=False, indent=4)

    print("=" * 40)
    print(f"Concluído! Sucessos: {len(sucessos)} | Erros: {len(erros)}")
    print(f"Relatórios salvos em '{JSON_SUCESSO}' e '{JSON_ERRO}'.")


if __name__ == "__main__":
    baixar_videos()