import os
from decimal import Decimal, InvalidOperation
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = "troque-esta-chave-local-por-uma-chave-aleatoria"

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": os.environ["MYSQL_PASSWORD"],
    "database": "byteburger",
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        categoria_id = request.form.get("categoria_id", "").strip()
        preco_texto = request.form.get("preco", "").strip().replace(",", ".")
        descricao = request.form.get("descricao", "").strip()
        disponivel = request.form.get("disponivel", "1")

        if not nome or not categoria_id or not preco_texto or not descricao:
            flash("Preencha todos os campos.", "erro")
            return redirect(url_for("index"))

        if disponivel not in ("0", "1"):
            flash("Informe um status válido.", "erro")
            return redirect(url_for("index"))

        disponivel = int(disponivel)

        try:
            preco = Decimal(preco_texto)
            if preco < 0 or not preco.is_finite():
                raise InvalidOperation
        except InvalidOperation:
            flash("Informe um preço válido e não negativo.", "erro")
            return redirect(url_for("index"))

        conn = None
        cursor = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO produtos
                    (nome, categoria_id, preco, descricao, disponivel)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (nome, categoria_id, preco, descricao, disponivel),
            )
            conn.commit()
            flash("Produto cadastrado com sucesso!", "sucesso")
        except Error as exc:
            app.logger.exception("Erro ao gravar produto")
            flash(f"Não foi possível gravar no MySQL: {exc}", "erro")
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

        return redirect(url_for("index"))

    produtos = []
    categorias = []
    conn = None
    cursor = None
    erro_banco = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, nome FROM categorias ORDER BY nome")
        categorias = cursor.fetchall()
        cursor.execute("""
            SELECT
                produtos.id,
                produtos.nome,
                produtos.preco,
                produtos.descricao,
                produtos.disponivel,
                produtos.criado_em,
                categorias.nome AS categoria
            FROM produtos
            INNER JOIN categorias
                ON produtos.categoria_id = categorias.id
            ORDER BY produtos.id DESC
        """)
        produtos = cursor.fetchall()
    except Error as exc:
        erro_banco = str(exc)
    finally:
        if cursor:
            cursor.close()
        if conn and conn.is_connected():
            conn.close()

    return render_template(
        "index.html",
        produtos=produtos,
        categorias=categorias,
        erro_banco=erro_banco
    )

if __name__ == "__main__":
    # Acesso somente pelo próprio computador.
    app.run(host="127.0.0.1", port=5000, debug=True)
