#Autor: Raelle

from rich.console import Console
from rich.table import Table
console = Console()

def mostrar_alertas(lista):
    console.rule("[bold cyan]ALERTAS DE ESTOQUE[/bold cyan]")
    
    if len(lista) == 0:
        console.print("[red]Não existem produtos cadastrados.[/red]")
    else:
        tabela = Table(title="ALERTAS DE ESTOQUE", header_style="bold cyan", show_lines=True)
        tabela.add_column("Produto", justify="center")
        tabela.add_column("Quantidade Disponível", justify="center")
        tabela.add_column("Estoque Mínimo", justify="center")
        tabela.add_column("Situação Atual", justify="center")
        encontrou = False
        for produto in lista:
            if produto[3] <= produto[4]:
                tabela.add_row(
                   produto[1],
                    str(produto[3]),
                    str(produto[4]),
                    "[red]ESTOQUE BAIXO[/red]" 
                )
                encontrou = True
            if encontrou:
                console.print(tabela)
            if not encontrou:
                console.print("[green]Todos os produtos estão com estoque acima do mínimo.[/green]")
                
def sugerir_reposicao(lista):
    print("\n=====SUGESTÕES DE REPOSIÇÃO=====")
    if len(lista) == 0:
        print("Não existem produtos cadastrados.")
    else:
        encontrou = False
        for produto in lista:
            if produto[3] < produto[5]: reposicao = produto[5] - produto[3]
            print("Produto:", produto[1])
            print("Quantidade disponível:", produto[3])
            print("Quantidade ideal:", produto[5])
            print("Quantidade do produto para reposição:", reposicao)
            encontrou = True
            if not encontrou:
                print("Todos os produtos estão em estoque ideal ou acima do ideal.")
                print("Logo, não há necessidades de reposição.")

def mostrar_relatorio(lista):
    console.rule("[bold cyan]RELATÓRIO GERAL DO ESTOQUE[/bold cyan]")
    if len(lista) == 0:
        console.print("[red]Não existem produtos cadastrados.[/red]")
    else:
        total_unidades = 0
        produtos_baixos = 0
        valor_total = 0
        for produto in lista:
            total_unidades += produto[3]
            valor_total += produto[3] * produto[6]
            if produto[3] <= produto[4]:
                produtos_baixos += 1
            tabela = Table(title="RESUMO GERAL DO ESTOQUE", header_style="bold cyan", show_lines=True)
            tabela.add_column("Informação", justify="center")
            tabela.add_row("Produtos cadastrados", str(len(lista)))
            tabela.add_row("Total de unidades", str(total_unidades))
            tabela.add_row("Produtos com estoque baixo", str(produtos_baixos))
            tabela.add_row("Valor estimado do estoque", f"R$ {valor_total:.2f}")