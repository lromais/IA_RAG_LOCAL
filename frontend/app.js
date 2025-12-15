let currentPlan = null;
const chat = document.getElementById("chat");
console.log("Resposta completa da API:", data);

if (data.error) {
    chatBox.innerHTML += `<div class="error">Erro: ${data.error}</div>`;
} else if (!data.answer || data.answer.trim() === "") {
    chatBox.innerHTML += `<div class="warning">IA retornou resposta vazia</div>`;
} else {
    chatBox.innerHTML += `<div class="assistant">${data.answer}</div>`;
}
if (data.debug) {
    debugBox.value = JSON.stringify(data.debug, null, 2);
}

function addMessage(text, cls) {
  const div = document.createElement("div");
  div.className = `message ${cls}`;
  div.textContent = text;
  chat.appendChild(div);
  chat.scrollTop = chat.scrollHeight;
}

async function send() {
  const textarea = document.getElementById("prompt");
  const fileInput = document.getElementById("fileInput");
  const debugBox = document.getElementById("preview");

  const message = textarea.value;
  textarea.value = "";

  addMessage(message || "[Arquivo enviado]", "user");

  const form = new FormData();
  form.append("message", message);

  if (fileInput.files.length > 0) {
    form.append("file", fileInput.files[0]);
  }

  const res = await fetch("/chat", {
    method: "POST",
    body: form
  });

  const data = await res.json();

  console.log("Resposta completa da API:", data);

  if (data.error) {
    addMessage("Erro: " + data.error, "error");
    return;
  }

  if (!data.answer || data.answer.trim() === "") {
    addMessage("IA retornou resposta vazia", "warning");
  } else {
    addMessage(data.answer, "ai");
  }

  if (data.debug) {
    debugBox.textContent = JSON.stringify(data.debug, null, 2);
  }
}



async function execute() {
  if (!currentPlan || currentPlan.actions.length === 0) {
    alert("Nenhuma ação para executar");
    return;
  }

  await fetch("/chat/execute", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ actions: currentPlan.actions })
  });

  alert("Ações executadas");
}

