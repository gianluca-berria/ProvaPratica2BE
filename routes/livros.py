from flask import Blueprint, jsonify, abort, request
from database import conectar_banco

livros_bp = Blueprint("livros", __name__)

@livros_bp.route("/livros", methods=["GET"])
def listar_livros():

    conexao = conectar_banco()

    livros = conexao.execute("""
        SELECT
            livros.id,
            livros.titulo,
            livros.ano,
            autores.nome AS autor,
            autores.nacionalidade
        FROM livros
        JOIN autores
            ON livros.autorid = autores.id
        ORDER BY livros.id
        """
    ).fetchall()

    conexao.close()

    resultado = []

    for livro in livros:
        resultado.append({
            "id": livro["id"],
            "titulo": livro["titulo"],
            "ano": livro["ano"],
            "autor": livro["autor"],
            "nacionalidade": livro["nacionalidade"]
        })


    return jsonify(resultado)

@livros_bp.route("/livros/<int:id>", methods=["GET"])
def buscar_livros(id):

    conexao = conectar_banco()

    livro = conexao.execute(
        "SELECT * FROM livros WHERE id = ?", (id,)
    ).fetchone()

    if livro is None:
        abort(404)

    return jsonify({
        "id": livro["id"],
        "titulo": livro["titulo"],
        "ano": livro["ano"]
    }), 200

    conexao.close()


@livros_bp.route("/livros", methods=["POST"])
def cadastrar_livro():

    dados = request.get_json()

    titulo = dados.get("titulo")
    ano = dados.get("ano")
    autorid = dados.get("autorid")

    conexao = conectar_banco()

    livro = conexao.execute(
        """
        INSERT INTO livros (titulo, ano, autorid) VALUES (?, ?, ?)
        """, (titulo, ano, autorid)
    )

    conexao.commit()

    conexao.close()
    return jsonify({
        "Aviso":"Deu Bom",

        "id": "id",
        "titulo": titulo,
        "ano": ano,
        "autorid": autorid,
    }), 201


@livros_bp.route("/livros/<int:id>", methods=["PUT"])
def atualizar_livro(id):

    dados = request.get_json()

    titulo = dados.get("titulo")
    ano = dados.get("ano")
    autorid = dados.get("autorid")

    conexao = conectar_banco()

    resultado = conexao.execute(
        """
        UPDATE livros SET titulo = ?, ano = ?, autorid = ? WHERE id = ?
        """, (titulo, ano, autorid, id)
    )

    conexao.commit()
    conexao.close()

    if resultado.rowcount == 0:
        return jsonify({
            "Aviso":"Deu ruim",
        }), 404

    return jsonify({
        "Aviso":"Deu Bom",
    })


@livros_bp.route("/livros/<int:id>", methods=["DELETE"])
def deletar(id):

    conexao = conectar_banco()

    resultado = conexao.execute(
        "DELETE FROM livros WHERE id =?",
    (id,)
    )   

    conexao.commit()
    conexao.close()

    if resultado.rowcount == 0:
        return jsonify({
            "Aviso":"Tem isso ai n"
        }), 404

    return jsonify({
        "Aviso":"Deu bom"
    })

## Gianluca Berria