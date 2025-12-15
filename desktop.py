import subprocess
import time
import webview
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def start_backend():
    return subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "backend.app:app",
            "--host",
            "127.0.0.1",
            "--port",
            "8000"
        ],
        cwd=BASE_DIR
    )

if __name__ == "__main__":
    backend = start_backend()
    time.sleep(2)

    webview.create_window(
        title="IA Local",
        url="http://127.0.0.1:8000/ui",
        width=1200,
        height=800
    )

    webview.start(gui="qt")
    backend.terminate()

