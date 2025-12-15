import os
import json
import subprocess

BASE_DIR = os.path.abspath("backend/workspace")

ALLOWED_COMMANDS = {"ls", "cat", "python", "pip", "bash"}

from pathlib import Path

BASE_DIR = Path(__file__).parent / "workspace"
BASE_DIR.mkdir(exist_ok=True)

def safe_path(p: str) -> Path:
    # remove qualquer tentativa de path absoluto
    p = p.lstrip("/")

    full = (BASE_DIR / p).resolve()

    if not str(full).startswith(str(BASE_DIR.resolve())):
        raise Exception("Acesso fora do workspace bloqueado")

    return full
def execute_actions(ai_response):
    if not isinstance(ai_response, dict):
        raise Exception("Resposta da IA não é um JSON")

    actions = ai_response.get("actions")
    if not isinstance(actions, list):
        raise Exception("Campo 'actions' ausente ou inválido")

    for action in actions:
        action_type = action.get("type")

        if action_type == "create_directory":
            path = safe_path(action["path"])
            path.mkdir(parents=True, exist_ok=True)

        elif action_type == "create_file":
            path = safe_path(action["path"])
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(action["content"])

        elif action_type == "run_command":
            cmd = action["command"].split()[0]
            if cmd not in ALLOWED_COMMANDS:
                raise Exception(f"Comando não permitido: {cmd}")

            subprocess.run(
                action["command"],
                shell=True,
                cwd=BASE_DIR
            )

        else:
            raise Exception(f"Ação desconhecida: {action_type}")

