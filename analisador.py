import csv
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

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

def calcular_total_vendas():
    dados = carregar_dados()
    total = 0

    for venda in dados:
        total += venda["quantidade"] * venda["valor"]

    return total


def calcular_produto_mais_vendido():
    dados = carregar_dados()
    produtos = {}

    for venda in dados:
        nome = venda["produto"]
        qtd = venda["quantidade"]
        produtos[nome] = produtos.get(nome, 0) + qtd

    mais_vendido = max(produtos, key=produtos.get)
    return mais_vendido, produtos[mais_vendido]


def calcular_cliente_que_mais_comprou():
    dados = carregar_dados()
    clientes = {}

    for venda in dados:
        nome = venda["cliente"]
        total_cliente = venda["quantidade"] * venda["valor"]
        clientes[nome] = clientes.get(nome, 0) + total_cliente

    melhor_cliente = max(clientes, key=clientes.get)
    return melhor_cliente, clientes[melhor_cliente]


def calcular_media_faturamento():
    dados = carregar_dados()
    total = 0

    for venda in dados:
        total += venda["quantidade"] * venda["valor"]

    return total / len(dados)

def total_vendas():
    total = calcular_total_vendas()
    print(f"Total de vendas: R$ {total:.2f}")


def produto_mais_vendido():
    nome, quantidade = calcular_produto_mais_vendido()
    print(f"Produto mais vendido: {nome} ({quantidade} unidades)")


def cliente_que_mais_comprou():
    nome, valor = calcular_cliente_que_mais_comprou()
    print(f"Cliente que mais comprou: {nome} (R$ {valor:.2f})")


def media_faturamento_por_venda():
    media = calcular_media_faturamento()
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

    plt.savefig("grafico_vendas.png")
    print("Gráfico salvo como grafico_vendas.png")
    plt.close()

def exportar_relatorio_pdf():
    total = calcular_total_vendas()
    produto, qtd = calcular_produto_mais_vendido()
    cliente, valor_cliente = calcular_cliente_que_mais_comprou()
    media = calcular_media_faturamento()

    arquivo_pdf = "relatorio_vendas.pdf"
    c = canvas.Canvas(arquivo_pdf, pagesize=A4)
    largura, altura = A4

    y = altura - 60

    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, y, "Relatório de Vendas")
    y -= 40

    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Total de vendas: R$ {total:.2f}")
    y -= 25

    c.drawString(50, y, f"Produto mais vendido: {produto} ({qtd} unidades)")
    y -= 25

    c.drawString(50, y, f"Cliente que mais comprou: {cliente} (R$ {valor_cliente:.2f})")
    y -= 25

    c.drawString(50, y, f"Média de faturamento por venda: R$ {media:.2f}")
    y -= 40

    c.setFont("Helvetica-Oblique", 10)
    c.drawString(50, y, "Relatório gerado automaticamente pelo sistema em Python.")

    c.save()
    print("PDF gerado com sucesso: relatorio_vendas.pdf")
