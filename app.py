from flask import Flask, render_template, request, redirect, url_for
import pymysql


app = Flask(__name__)

cadastros = []

def conectar_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        port=3306,
        database="db_ChewRoblox",
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=5
    )


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/cadastro", methods=["GET", "POST"])
def cadastrar():
    erro = None

    if request.method == "POST":
        nome = request.form.get("nome").strip()
        mail = request.form.get("email").strip()
        tel = request.form.get("telefone").strip()
        if not nome:
            erro = "Informe seu nome."
        elif not mail:
            erro = "Informe seu e-mail."
        else:
            conexao = conectar_db()
            try:
                with conexao.cursor() as cursor:
                    cursor.execute(
                        """
                        INSERT INTO tb_user (Name_user, Mail_user, Tel_user)
                        VALUES (%s, %s, %s)
                        """,
                        (nome, mail, tel or "(00) 00000-0000")
                    )
                conexao.commit()
            finally:
                conexao.close()

            return redirect(url_for("lista"))

    return render_template("cadastro.html", erro=erro)




@app.route("/lista")
def lista():
    conexao = conectar_db()
    try:
        with conexao.cursor() as cursor:
            cursor.execute("SELECT * FROM tb_user")
            cadastros = cursor.fetchall()
    finally:
        conexao.close()

    return render_template("lista.html", cadastros=cadastros)


