# Downloader de Videoaulas

Script em Python para baixar videoaulas em lote a partir de uma lista de links (`urls.txt`), rodando em ambiente virtual isolado (`.venv`) e com suporte automático a cookies para vídeos privados do Google Classroom/Drive.

## Estrutura do Projeto

```text
VideoAulas/
├── .gitignore            # Ignora .venv, downloads e relatórios locais
├── baixar_aulas.py       # Script principal
├── README.md             # Este guia
├── requirements.txt      # Dependências do projeto
├── urls.txt              # Lista de links das aulas (1 por linha)
└── scripts/
    ├── executar.bat      # Atalho para execução no Windows (CMD)
    ├── executar.ps1      # Atalho para execução no PowerShell
    └── executar.sh       # Atalho para execução no Linux / macOS
```

1. Preparação do Ambiente
Instale o Python 3.10 ou superior (python.org/downloads).

Importante no Windows: Na primeira tela do instalador, marque a opção "Add Python to PATH".

Não é necessário instalar bibliotecas globalmente: os scripts de execução criam automaticamente uma pasta .venv isolada na raiz do projeto.

2. Configuração dos Links e Navegador
Abra o arquivo urls.txt na raiz do projeto e cole uma URL por linha (linhas vazias ou iniciadas com # são ignoradas).

O script tenta baixar cada vídeo primeiro sem cookies. Se falhar, faz uma 2ª tentativa usando os cookies do navegador configurado na variável NAVEGADOR dentro do baixar_aulas.py ("chrome", "edge", "firefox", "brave", "opera" ou None).

Atenção (Windows): Se houver vídeos privados na lista, feche todas as janelas do Chrome/Edge/Brave antes de executar, pois eles bloqueiam a leitura dos cookies enquanto estão abertos.

3. Como Executar
Opção A: Windows (Dois cliques)
Abra a pasta scripts/.

Dê um duplo clique no arquivo executar.bat. Ele cria o .venv (na primeira vez), instala as dependências e inicia os downloads.

Opção B: PowerShell (Windows)
Abra a pasta scripts/.

Clique com o botão direito em executar.ps1 e selecione "Executar com o PowerShell".

Opção C: Linux / macOS
Na raiz do projeto, dê permissão de execução na primeira vez e rode o script:

Bash
chmod +x scripts/executar.sh
./scripts/executar.sh
4. Resultados
Os vídeos baixados ficam na pasta downloads/.

sucesso.json: lista os vídeos baixados, indicando se foi necessário usar cookies (usou_cookies).

erro.json: lista os links que falharam nas duas tentativas e os respectivos motivos.