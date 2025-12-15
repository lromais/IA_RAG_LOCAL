from backend.rag.store import load_index
from backend.rag.retriever import retrieve
import ollama
import os
import json
import re

def ask_agent(message, filename=None):
    context = ""

    if filename:
        try:
            index, metadata = load_index(filename)
            chunks = retrieve(message, index, metadata)

            if chunks:
                context = "\n\n".join(
                    f"Página {c['page']}:\n{c['text']}"
                    for c in chunks
                )
        except Exception:
            context = ""

    prompt = f"""
Você é um agente local de IA.

CAPACIDADES:
- Ler e analisar documentos (PDF)
- Criar código
- Criar arquivos e diretórios
- Executar comandos quando solicitado

REGRAS:
- Se o usuário pedir para criar arquivos, pastas ou executar algo,
  responda EM JSON com o campo "actions".
- Caso contrário, responda com "message" e actions vazio.
- Use o contexto do documento se existir.

FORMATO OBRIGATÓRIO:
{{
  "message": "...",
  "actions": []
}}

CONTEXTO:
{context}

USUÁRIO:
{message}
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    content = response["message"]["content"].strip()

    # tenta parsear JSON
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        # fallback seguro
        return {
            "message": content,
            "actions": []
        }
