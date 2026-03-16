import os

from flask import Flask, jsonify
from dotenv import load_dotenv

from assistente import AssistenteMaratona

load_dotenv()

app = Flask(__name__)
assistente = AssistenteMaratona()


@app.route("/", methods=["GET"])
def index():
    resultados = assistente.buscar_series_favoritas()
    return jsonify(resultados)


if __name__ == "__main__":
    porta = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=porta, debug=True)
