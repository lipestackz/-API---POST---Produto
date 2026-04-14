from flask import request, jsonify
from models.product_model import Product

produtos = []

def create_product():
    data = request.get_json()

    nome = data.get("nome")
    categoria = data.get("categoria")
    preco = data.get("preco")

    produto = Product(nome, categoria, preco)
    produtos.append(produto)

    return jsonify({
        "mensagem": "Produto cadastrado com sucesso",
        "produto": produto.to_dict()
    }), 201