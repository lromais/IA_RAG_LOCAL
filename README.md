# IA Local — `desktop.py`

Este README explica o propósito e como executar o script `desktop.py`, que inicia o backend FastAPI e abre uma janela desktop (webview) apontando para a interface web local.

## O que faz `desktop.py`

- Inicia o servidor backend (FastAPI) usando `uvicorn` como subprocesso.
- Aguarda brevemente para o backend subir e então cria uma janela desktop via `pywebview` apontando para `http://127.0.0.1:8000/ui`.
- Ao fechar a janela, termina o processo do backend.

## Requisitos

- Python 3.10+ (recomendado) instalado.
- Dependências do projeto (veja `requirements.txt`). Principais pacotes usados por `desktop.py` e pelo backend:
  - `uvicorn`
  - `fastapi`
  - `pywebview` (fornece `webview`)
  - `ollama` (opcional, se usar LLM local via Ollama)
  - `faiss`, `sentence_transformers`, `PyPDF2` / `pypdf` para funcionalidades RAG

Instale as dependências com:

```bash
python -m pip install -r requirements.txt
```

Se preferir isolar em virtualenv:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Executando

Opções rápidas:

- Iniciar através do launcher desktop (recomendado):

```bash
python desktop.py
```

Isso fará:
1. Iniciar `uvicorn` executando `backend.app:app` em `127.0.0.1:8000`.
2. Abrir uma janela desktop com a rota `/ui` (arquivo frontend `frontend/index.html`).

- Alternativa: rodar o backend separadamente (útil para desenvolvimento) e abrir o frontend manualmente no navegador:

```bash
# Inicia somente o backend (modo dev, recarregamento automático)
uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000

# Depois, abra no navegador:
http://127.0.0.1:8000/ui
```

## Estrutura relevante

- `desktop.py` — launcher que inicia o backend e a janela webview.
- `backend/` — aplicação FastAPI com endpoints para chat, upload e execução de planos.
- `frontend/` — arquivos estáticos servidos em `/ui`.

## Observações de segurança

- `backend/executor.py` expõe um executor que aceita ações em JSON. Ele contém medidas básicas de segurança:
  - Trabalho dentro de um diretório `backend/workspace` isolado.
  - Filtra comandos permitidos via `ALLOWED_COMMANDS`.
  - Bloqueia paths fora do workspace via `safe_path()`.

  Apesar disso, não use este executor em ambientes não confiáveis sem auditoria adicional.

## Dependências externas e LLM

- O projeto usa `ollama` para chamadas ao LLM (`llama3` no código). Garanta que a integração com Ollama esteja configurada na sua máquina se quiser usar os recursos de IA local.

## Troubleshooting rápido

- Se a janela não abrir ou ficar em branco:
  - Verifique se `uvicorn` subiu corretamente (logs no terminal).
  - Abra `http://127.0.0.1:8000/ui` no navegador para checar o frontend.

- Erros de import relacionados a `pywebview`/GUI:
  - `pywebview` usa backends GUI (Qt, GTK). No Linux, instale dependências do sistema (por exemplo `python3-pyqt5` ou pacotes equivalentes) e execute `webview.start(gui="qt")` conforme configurado em `desktop.py`.

## Contribuições

Se for estender o launcher, considere adicionar opções CLI (port, host, uso de browser em vez de webview, tempo de espera maior para o backend, etc.).

---

Arquivo criado para documentar como rodar `desktop.py` e explicar pontos importantes do backend.
