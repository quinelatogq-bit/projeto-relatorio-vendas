import csv
import matplotlib.pyplot as plt

ARQUIVO = "dados/vendas.csv"

def carregar_dados():
    dados = []

    with open(ARQUIVO, "r") as f:
        leitor = csv.DictReader(f)

        for linha in leitor:
            linha["quantidade"] = int(linha["quantidade"])
            linha["valor"] = float(linha["valor"])
            dados.append(linha)

    return dados


def total_vendas():
    dados = carregar_dados()
    total = 0

    for venda in dados:
        total += venda["quantidade"] * venda["valor"]

    print(f"Total de vendas: R$ {total:.2f}")


def produto_mais_vendido():
    dados = carregar_dados()
    produtos = {}

    for venda in dados:
        nome = venda["produto"]
        qtd = venda["quantidade"]

        produtos[nome] = produtos.get(nome, 0) + qtd

    mais_vendido = max(produtos, key=produtos.get)

    print(f"Produto mais vendido: {mais_vendido} ({produtos[mais_vendido]} unidades)")

def cliente_que_mais_comprou():
    dados = carregar_dados()
    clientes = {}

    for venda in dados:
        nome = venda["cliente"]
        total_cliente = venda["quantidade"] * venda["valor"]

        clientes[nome] = clientes.get(nome, 0) + total_cliente

    melhor_cliente = max(clientes, key=clientes.get)

    print(f"Cliente que mais comprou: {melhor_cliente} (R$ {clientes[melhor_cliente]:.2f})")


def media_faturamento_por_venda():
    dados = carregar_dados()
    total = 0

    for venda in dados:
        total += venda["quantidade"] * venda["valor"]

    media = total / len(dados)

    print(f"Média de faturamento por venda: R$ {media:.2f}")


def resumo_geral():
    print("\n=== RESUMO GERAL ===")
    total_vendas()
    produto_mais_vendido()
    cliente_que_mais_comprou()
    media_faturamento_por_venda()

def grafico_vendas_por_produto():
    dados = carregar_dados()
    produtos = {}

    for venda in dados:
        nome = venda["produto"]
        qtd = venda["quantidade"]
        produtos[nome] = produtos.get(nome, 0) + qtd

    nomes = list(produtos.keys())
    quantidades = list(produtos.values())

    plt.figure(figsize=(8, 5))
    plt.bar(nomes, quantidades)
    plt.title("Vendas por Produto")
    plt.xlabel("Produto")
    plt.ylabel("Quantidade Vendida")
    plt.tight_layout()
    plt.show()
