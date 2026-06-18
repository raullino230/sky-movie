from flask import Flask, render_template, request, redirect, url_for
from bancodedados import conectar, criar_tabela, cadastrar
from api.api_filmes import buscar_filmes, buscar_filme_id


app = Flask(__name__)

criar_tabela()


def validar_login(email, senha):

    con = conectar()
    cur = con.cursor()

    cur.execute(
        """
        SELECT *
        FROM login
        WHERE email=? AND password=?
        """,
        (email, senha)
    )

    usuario = cur.fetchone()

    con.close()

    return usuario



@app.route('/', methods=['POST', 'GET'])
def login():

    erro = None

    if request.method == "POST":

        email = request.form["email"]
        senha = request.form["password"]

        usuario = validar_login(email, senha)

        if usuario:
            return redirect(url_for('filmes'))
        else:
            erro = "Email ou senha incorretos"

    return render_template(
        "home_login.html",
        error=erro
    )

@app.route('/cadastro', methods=['POST', 'GET'])
def cadastro():

    if request.method == "POST":

        email = request.form["email"]
        senha = request.form["password"]

        cadastrar(email, senha)

        return render_template("filmes.html", filmes=buscar_filmes("Marvel"))

    return render_template("cadastro.html")

@app.route('/filmes')
def filmes():

    filmes = {
        "Marvel": buscar_filmes("Marvel"),
        "Batman": buscar_filmes("Batman"),
        "Harry Potter": buscar_filmes("Harry Potter"),
        "Homem Aranha": buscar_filmes("Homem Aranha")
    }

    return render_template(
        "filmes.html",
        filmes=filmes
    )

@app.route("/categoria/<id>")
def detalhes_filme(id):

    filme = buscar_filme_id(id)

    return render_template(
        "categoria.html",
        filme=filme
    )

if __name__ == "__main__":
    app.run(debug=True)
    