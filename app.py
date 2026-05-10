import pandas as pd
import os
import uuid
from flask import Flask, request, jsonify, render_template, session

from langchain_ollama import ChatOllama
from langchain_experimental.agents.agent_toolkits import create_pandas_dataframe_agent
from langchain_experimental.tools.python.tool import PythonAstREPLTool

# AST REPL aracı için çıktı formatlayıcı (Monkey Patch)
_original_run = PythonAstREPLTool._run


def _patched_run(self, query: str, *args, **kwargs):
    query = str(query)
    query = (
        query.replace("```python", "").replace("```py", "").replace("```", "").strip()
    )
    return _original_run(self, query, *args, **kwargs)


PythonAstREPLTool._run = _patched_run

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Ollama Konfigürasyonu
OLLAMA_MODEL = "qwen2.5:3b"
OLLAMA_BASE_URL = "http://localhost:11434"

# Oturum tabanlı veri saklama (In-memory)
USER_SESSIONS = {}


@app.route("/")
def index():
    if "user_id" not in session:
        session["user_id"] = str(uuid.uuid4())
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "Dosya bulunamadı."}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "Dosya seçilmedi."}), 400

    if not file.filename.endswith(".csv"):
        return jsonify({"error": "Sadece CSV dosyaları yüklenebilir."}), 400

    try:
        df = pd.read_csv(file)
        user_id = session.get("user_id")

        if not user_id:
            user_id = str(uuid.uuid4())
            session["user_id"] = user_id

        USER_SESSIONS[user_id] = {"df": df}

        return jsonify({"message": "Dosya başarıyla yüklendi ve analize hazır."})
    except Exception as e:
        return jsonify({"error": f"Yükleme hatası: {str(e)}"}), 500


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    if not data or "message" not in data:
        return jsonify({"error": "Geçersiz istek."}), 400

    user_message = data["message"]
    user_id = session.get("user_id")

    if not user_id or user_id not in USER_SESSIONS:
        return jsonify({"error": "Lütfen önce bir CSV dosyası yükleyin."}), 400

    df = USER_SESSIONS[user_id]["df"]

    try:
        llm = ChatOllama(model=OLLAMA_MODEL, base_url=OLLAMA_BASE_URL, temperature=0)

        PREFIX = """KURAL 1: python_repl_ast aracını kullanırken Action Input kısmına ASLA Markdown (```python vb.) ekleme. Sadece saf ve çalıştırılabilir Python kodu ver.
KURAL 2: Asla aynı yanıtın içinde hem "Action" hem de "Final Answer" bulundurma! Kod yazman gerekiyorsa SADECE "Action" ve "Action Input" kullan. İşlemi bitirdiysen SADECE "Final Answer" kullan. "Action Input" içerisine kod yazarken satır başlarına ekstra metin ekleme."""

        agent = create_pandas_dataframe_agent(
            llm,
            df,
            verbose=True,
            allow_dangerous_code=True,
            agent_executor_kwargs={"handle_parsing_errors": True},
            prefix=PREFIX,
        )

        cevap = agent.invoke(user_message)
        asistan_cevabi = cevap.get("output", "Bir sonuç üretilemedi.")

        return jsonify({"cevap": asistan_cevabi})

    except Exception as e:
        error_msg = str(e)
        if "Connection refused" in error_msg:
            error_msg = (
                "Ollama sunucusuna bağlanılamadı. Servisin çalıştığından emin olun."
            )
        return jsonify({"error": error_msg}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
