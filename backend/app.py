from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from backend.agent import ask_agent
from backend.executor import execute_actions
import os
import ollama
from backend.rag.indexer import embed_pages
from backend.rag.store import save_index
import faiss
import numpy as np
from fastapi import Request, UploadFile, File, Form
from backend.file_reader.pdf_reader import extract_text_from_pdf
from fastapi import FastAPI, UploadFile, File
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

class Prompt(BaseModel):
    message: str

class Plan(BaseModel):
    actions: list

@app.get("/ui")
def ui():
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))

@app.post("/chat/plan")
def plan(prompt: Prompt):
    try:
        file_context = getattr(app.state, "last_file_context", None)
        ai_response = ask_agent(prompt.message, file_context)

        return ai_response
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/chat/execute")
def execute(plan: Plan):
    try:
        execute_actions({"actions": plan.actions})
        return {"status": "executed"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))



UPLOAD_DIR = "backend/workspace/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)



@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    workspace = os.path.join(BASE_DIR, "workspace")
    os.makedirs(workspace, exist_ok=True)

    file_path = os.path.join(workspace, file.filename)

    # salva o arquivo
    with open(file_path, "wb") as f:
        f.write(file.file.read())

        # 🔥 AQUI É O ITEM 3
    pages = extract_text_from_pdf(file_path)

    embeddings = embed_pages(pages)

    index = faiss.IndexFlatL2(len(embeddings[0]))
    index.add(np.array(embeddings))

    save_index(file.filename, index, pages)

    return {
        "message": "Arquivo recebido e lido com sucesso. Agora você pode fazer perguntas sobre ele."
    }

from fastapi import APIRouter, UploadFile, Form
import traceback

@app.post("/chat")
async def chat(
    message: str = Form(...),
    file: UploadFile | None = None
):
    try:
        logger.info("=== NOVA REQUISIÇÃO /chat ===")
        logger.info(f"Mensagem do usuário: {message}")

        extracted_text = ""

        if file:
            logger.info(f"Arquivo recebido: {file.filename}")
            file_path = os.path.join(UPLOAD_DIR, file.filename)

            with open(file_path, "wb") as f:
                f.write(file.file.read())

            pages = extract_text_from_pdf(file_path)
            extracted_text = "\n\n".join(
                f"[Página {p['page']}]\n{p['text']}" for p in pages
)

        prompt = f"""
        O usuário enviou o seguinte arquivo:
        {file.filename if file else 'Nenhum arquivo'}

        Conteúdo do arquivo:
        {extracted_text}

        Pergunta do usuário:
        {message}
        """

        logger.info("Prompt enviado à IA:")
        logger.info(prompt[:1000])

        response = llm_chat(prompt)

        logger.info("Resposta da IA:")
        logger.info(response)

        return {
            "answer": response,
            "debug": {
                "file": file.filename if file else None,
                "text_size": len(extracted_text)
            }
        }

    except Exception as e:
        logger.error("ERRO NO /chat")
        logger.error(str(e))
        logger.error(traceback.format_exc())

        return {
            "error": str(e)
        }

def llm_chat(prompt: str) -> str:
    logger.info("Chamando LLM...")
    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )
    logger.info("LLM respondeu com sucesso")
    return response["message"]["content"]

