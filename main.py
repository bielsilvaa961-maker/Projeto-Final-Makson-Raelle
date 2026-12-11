from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from produtos import *
from arquivos import carregar_produtos, salvar_produtos
from historico import salvar_movimentacao, consultar_movimentacoes
from relatorios import mostrar_alertas, sugerir_reposicao, mostrar_relatorio
console = Console()
def menu_principal():
    console.print(
    Panel.fit(
        "[bold cyan]ESTOQUE INTELIGENTE[/bold cyan]\n"
        "[dim]Gerenciamento de produtos e mercadorias[/dim]",
        border_style="cyan"))
    console.print("[cyan]1[/cyan] - Cadastrar produto")
    console.print("[cyan]2[/cyan] - Consultar produtos")
    console.print("[cyan]3[/cyan] - Alterar produto")
    console.print("[cyan]4[/cyan] - Excluir produto")
    console.print("[cyan]5[/cyan] - Registrar entrada")
    console.print("[cyan]6[/cyan] - Registrar saída")
    console.print("[cyan]7[/cyan] - Consultar estoque")
    console.print("[cyan]8[/cyan] - Produtos com estoque baixo")
    console.print("[cyan]9[/cyan] - Sugestões de reposição")
    console.print("[cyan]10[/cyan] - Histórico de movimentações")
    console.print("[cyan]11[/cyan] - Relatório geral")
    console.print("[cyan]12[/cyan] - Sair")
    escolha = console.input("[bold cyan]Analise essas opcões e faça uma escolha: [/bold cyan]").strip()
    return escolha

def executar_sistema():
    produtos = carregar_produtos()
    while True:
        escolha = menu_principal()
        if escolha == "1":
            cadastrar_produto(produtos)
            salvar_produtos(produtos)
        elif escolha == "2":
            console.print("[green]Consulta selecionada![/green]")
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
            codigo = input("Informe o código do produto:").strip().upper()
            encontrado = buscar_produto(produtos, codigo)
            if encontrado == None:
                console.print("[red]Produto não encontrado.[/red]")
            else:
                tabela = Table(title="ESTOQUE DO PRODUTO", header_style="bold cyan", show_lines=True)
                tabela.add_column("Produto", justify="center")
                tabela.add_column("Quantidade Disponível", justify="center")
                tabela.add_column("Estoque Mínimo", justify="center")
                tabela.add_column("Quantidade Ideal", justify="center")
                tabela.add_row(
                    encontrado[1],
                    str(encontrado[3]),
                    str(encontrado[4]),
                    str(encontrado[5])
                    )  
                console.print(tabela)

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
            console.print("[yellow]Encerrando o Estoque Inteligente...[/yellow]")
            break
        else:
            console.print("[red]Escolha inválida. Tente novamente![/red]")
if __name__ == "__main__":
    executar_sistema()            