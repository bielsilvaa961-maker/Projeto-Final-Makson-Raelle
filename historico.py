# Autor: Raelle 
from rich.console import Console
from rich.table import Table
import csv 
console = Console()
def salvar_movimentacao(movimentacao):
    with open("movimentacoes.csv","a",newline="",encoding="utf-8") as arq:
        salvador = csv.writer(arq)
        if arq.tell() == 0:
            salvador.writerow(["codigo", "nome", "tipo", "quantidade"])
        salvador.writerow(movimentacao)
            
def consultar_movimentacoes():
    console.rule("[cyan bold]HISTÓRICO DE MOVIMENTAÇÕES[/cyan bold]")
    with open("movimentacoes.csv","r", newline="", encoding="utf-8") as arq:
        leitor = csv.reader(arq)
        cabecalho = next(leitor, None)
        linhas = list(leitor)
        if not linhas:
            console.print("[yellow]Ainda não existem movimentações registradas.[/yellow]")   
        else:
            tabela = Table(title="HISTÓRICO DE MOVIMENTAÇÕES", header_style="bold cyan", show_lines=True)
            tabela.add_column("Código", justify="center")
            tabela.add_column("Nome", justify="center")
            tabela.add_column("Tipo de Movimentação", justify="center")
            tabela.add_column("Quantidade", justify="center")

            for linha in linhas:
                tabela.add_row(
                    linha[0],
                    linha[1],
                    linha[2],
                    linha[3]
                )
            console.print(tabela)