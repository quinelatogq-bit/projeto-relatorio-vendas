from analisador import (
    total_vendas,
    produto_mais_vendido,
    cliente_que_mais_comprou,
    media_faturamento_por_venda,
    resumo_geral,
    grafico_vendas_por_produto,
    exportar_relatorio_pdf
)

def menu():
    while True:
        print("\n=== RELATÓRIO DE VENDAS ===")
        print("1 - Ver total de vendas")
        print("2 - Produto mais vendido")
        print("3 - Cliente que mais comprou")
        print("4 - Média de faturamento por venda")
        print("5 - Ver resumo geral")
        print("6 - Ver gráfico de vendas por produto")
        print("7 - Exportar relatório em PDF")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            total_vendas()

        elif op == "2":
            produto_mais_vendido()

        elif op == "3":
            cliente_que_mais_comprou()

        elif op == "4":
            media_faturamento_por_venda()

        elif op == "5":
            resumo_geral()

        elif op == "6":
            grafico_vendas_por_produto()

        elif op == "7":
            exportar_relatorio_pdf()

        elif op == "0":
            print("Encerrando...")
            break

        else:
            print("Opção inválida.")

menu()
