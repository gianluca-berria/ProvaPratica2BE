from flask import Blueprint, jsonify, request, abort
from database import conectar_banco

autores_bp = Blueprint("autores", __name__)

@autores_bp.route("/autores", methods=["GET"])
def listar_autores():

    conexao = conectar_banco()
    try:
    
        autores = conexao.execute("""
        SELECT * FROM autores
        ORDER BY id
        """
    ).fetchall()

        resultado = []

        for autor in autores:
            resultado.append({
            "id": autor["id"],
            "nome": autor["nome"],
            "nacionalidade": autor["nacionalidade"]
        })

        return jsonify(resultado), 200

    finally:
        conexao.close()


@autores_bp.route("/autores/<int:id>", methods=["GET"])
def buscar_autores(id):

    conexao = conectar_banco()

    autor = conexao.execute(
        "SELECT * FROM autores WHERE id = ?", (id,)
    ).fetchone()

    if autor is None:
        abort(404)

    return jsonify({
        "id": autor["id"],
        "nome": autor["nome"],
        "nacionalidade": autor["nacionalidade"]
    }), 200

    conexao.close()


@autores_bp.route("/autores", methods=["POST"])
def cadastrar_autor():

    dados = request.get_json()

    nome = dados.get("nome")
    nacionalidade = dados.get("nacionalidade")

    conexao = conectar_banco()

    autor = conexao.execute(
        """
        INSERT INTO autores (nome, nacionalidade) VALUES (?, ?)
        """, (nome, nacionalidade)
    )

    conexao.commit()

    conexao.close()
    return jsonify({
        "Aviso":"Deu Bom",

        "id": "id",
        "nome": nome,
        "nacionalidade": nacionalidade
    }), 201


@autores_bp.route("/autores/<int:id>", methods=["PUT"])
def atualizar_autor(id):

    dados = request.get_json()

    nome = dados.get("nome")
    nacionalidade = dados.get("nacionalidade")

    conexao = conectar_banco()

    resultado = conexao.execute(
        """
        UPDATE autores SET nome = ?, nacionalidade = ? WHERE id = ?
        """, (nome, nacionalidade, id)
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


@autores_bp.route("/autores/<int:id>", methods=["DELETE"])
def deletar(id):

    conexao = conectar_banco()

    resultado = conexao.execute(
        "DELETE FROM autores WHERE id =?",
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