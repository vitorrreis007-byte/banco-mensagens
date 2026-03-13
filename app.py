from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

def conectar():
    return sqlite3.connect("mensagens.db")

# criar tabela
conn = conectar()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS mensagens(
id INTEGER PRIMARY KEY AUTOINCREMENT,
texto TEXT
)
""")

conn.commit()
conn.close()

@app.route("/")
def index():

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM mensagens ORDER BY id DESC")
    dados = cursor.fetchall()

    conn.close()

    return render_template("index.html", mensagens=dados)


@app.route("/salvar", methods=["POST"])
def salvar():

    texto = request.json["texto"]

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO mensagens(texto) VALUES (?)", (texto,))
    conn.commit()

    conn.close()

    return jsonify({"status":"ok"})


@app.route("/editar", methods=["POST"])
def editar():

    id = request.json["id"]
    texto = request.json["texto"]

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("UPDATE mensagens SET texto=? WHERE id=?", (texto,id))
    conn.commit()

    conn.close()

    return jsonify({"status":"ok"})


@app.route("/apagar", methods=["POST"])
def apagar():

    id = request.json["id"]

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM mensagens WHERE id=?", (id,))
    conn.commit()

    conn.close()

    return jsonify({"status":"ok"})


if __name__ == "__main__":
    app.run()

