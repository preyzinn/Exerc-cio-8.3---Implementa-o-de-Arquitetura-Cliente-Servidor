from flask import Flask, request, jsonify
from servidor.livros import biblioteca
from servidor.filtros import filtrar_autors, filtrar_ano, filtrar_titulo, aleatorio

app = Flask(__name__)

@app.route("/filtrar")
def filtrar():
    resultado = biblioteca

    autor = request.args.get("autor")
    titulo = request.args.get("titulo")
    ano = request.args.get("ano")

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

@app.route("/receber", methods=["POST"])
def receber():
    dados = request.json
    return jsonify({"status": "ok", "dados": dados})

if __name__ == "__main__":
    app.run(port=5050, debug=True)