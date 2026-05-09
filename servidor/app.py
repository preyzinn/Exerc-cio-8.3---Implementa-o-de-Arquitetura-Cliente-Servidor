from flask import Flask, request, jsonify
from flask_cors import CORS

from servidor.livros import biblioteca
from servidor.filtros import (
    filtrar_autors,
    filtrar_ano,
    filtrar_titulo,
    aleatorio
)

app = Flask(__name__)
CORS(app)

@app.route("/filtrar", methods=["POST"])
def filtrar():

    dados = request.json

    resultado = biblioteca

    autor = dados.get("autor")
    titulo = dados.get("titulo")
    ano = dados.get("ano")

    if autor:
        resultado = filtrar_autors(resultado, autor)

    if titulo:
        resultado = filtrar_titulo(resultado, titulo)

    if ano:
        resultado = filtrar_ano(resultado, ano)

    return jsonify(resultado)

@app.route("/aleatorio")
def livro_aleatorio():
    return jsonify(aleatorio())

if __name__ == "__main__":
    app.run(port=5050, debug=True)