from produtos import *
from arquivos import carregar_produtos, salvar_produtos
from historico import salvar_movimentacao, consultar_movimentacoes
from relatorios import mostrar_alertas, sugerir_reposicao, mostrar_relatorio
console = Console()
def menu_principal():
    print("\n===== ESTOQUE INTELIGENTE =====")
    print("1 - Cadastrar produto")
    print("2 - Consultar produtos")
    print("3 - Alterar produto")
    print("4 - Excluir produto")
    print("5 - Registrar entrada")
    print("6 - Registrar saída")
    print("7 - Connsultar estoque")
    print("8 - Produtos com estoque baixo")
    print("9 - Sugestões de reposição")
    print("10 - Histórico de movimentações")
    print("11 - Relatório geral")
    print("12 - Sair")
    escolha = input("Analise essas opcões e faça uma escolha: ").strip()
    return escolha

def executar_sistema():
    produtos = carregar_produtos()
    while True:
        escolha = menu_principal()
        if escolha == "1":
            cadastrar_produto(produtos)
            salvar_produtos(produtos)
        elif escolha == "2":
            print("Consulta selecionada!")
            print("Produtos carregados:", len(produtos))
            consultar_produtos(produtos)
        elif escolha == "3":
            alterar_produto(produtos)
            salvar_produtos(produtos)
        elif escolha == "4":
            excluir_produto(produtos)
            salvar_produtos(produtos)
        elif escolha == "5":
            movimentacao = registrar_entrada(produtos)
            if movimentacao != None:
                salvar_produtos(produtos)
            salvar_movimentacao(movimentacao)
        elif escolha == "6":
            movimentacao = registrar_saida(produtos)
            if movimentacao != None:
                salvar_produtos(produtos)
            salvar_movimentacao(movimentacao)
        elif escolha == "7":
            codigo = input("Informe o código do produto:")
            encontrado = buscar_produto(produtos, codigo)
            if encontrado == None:
                print("Produto não encontrado.")
            else:
                print("Produto:", encontrado[1])
                print("Quantidade disponível:", encontrado[3])
                print("Estoque mínimo:", encontrado[4])
                print("Quantidade ideal:", encontrado[5])
        elif escolha == "8":
            mostrar_alertas(produtos)
        elif escolha == "9":
            sugerir_reposicao(produtos)
        elif escolha == "10":
            consultar_movimentacoes()
        elif escolha == "11":
            mostrar_relatorio(produtos)
        elif escolha == "12":
            salvar_produtos(produtos)
            print("Encerrando o Estoque Inteligente...")
            break
        else:
            print("Escolha inválida. Tente novamente!")
    executar_sistema()            