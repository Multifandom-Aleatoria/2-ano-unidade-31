from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

arquivo = "filmes.json"

def load():
    if not os.path.exists(arquivo):
        return []

    with open(arquivo, "r", encoding="utf-8") as arquivo:
        try:
            return json.load(arquivo)
        except json.JSONDecodeError:
            return []

def save(lista):
    with open(arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(
            lista,
            arquivo,
            indent=4,
            ensure_ascii=False
        )

@app.route("/", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":

        filme = {
            "nome": request.form["nome"],
            "genero": request.form["genero"],
            "ano": request.form["ano"],
        }

        filmes = load()
        filmes.append(filme)
        save(filmes)

        return redirect(url_for("listar"))

    return render_template("cadastro.html")


@app.route("/movies")
def listar():
    filmes = load()

    return render_template("filmes.html", movies=filmes)


if __name__ == "__main__":
    app.run(debug=True)