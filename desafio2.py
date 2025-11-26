import json
import uuid

estoque_json = {
    "estoque": [
        {"codigoProduto": 101, "descricaoProduto": "Caneta Azul", "estoque": 150},
        {"codigoProduto": 102, "descricaoProduto": "Caderno Universitário", "estoque": 75},
        {"codigoProduto": 103, "descricaoProduto": "Borracha Branca", "estoque": 200},
        {"codigoProduto": 104, "descricaoProduto": "Lápis Preto HB", "estoque": 320},
        {"codigoProduto": 105, "descricaoProduto": "Marcador de Texto Amarelo", "estoque": 90}
    ]
}

def movimentar(codigo_produto, quantidade, descricao):
    for item in estoque_json["estoque"]:
        if item["codigoProduto"] == codigo_produto:
            
            movimento_id = str(uuid.uuid4())

            item["estoque"] += quantidade  # positivo = entrada | negativo = saída

            return {
                "movimentoId": movimento_id,
                "produto": item["descricaoProduto"],
                "descricao": descricao,
                "estoqueFinal": item["estoque"]
            }

    return "Produto não encontrado."

print(movimentar(101, 20, "Entrada de canetas"))
print(movimentar(102, -10, "Saída para venda"))
print(movimentar(105, -5, "Consumo interno"))
