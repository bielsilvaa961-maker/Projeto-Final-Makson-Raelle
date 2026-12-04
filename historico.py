# Autor: Raelle 
from rich.console import Console
import csv 
console = Console()
def salvar_movimentacao(movimentacao):
    with open("movimentacoes.csv","a",newline="",encoding="utf-8") as arq:
        salvador = csv.writer(arq)
        if arq.tell() == 0:
            salvador.writerow(["codigo","nome","tipo","quatidade"])
            salvador.writerow(movimentacao)
            
def consultar_movimentacoes():
    console.rule("[cyan bold]HISTÓRICO DE MOVIMENTAÇÕES[/cyan bold]")
    with open("movimentacoes.csv","r", newline="", encoding="utf-8") as arq:
        leitor = csv.reader(arq)
        cabecalho = True
        for linha in leitor:
            if cabecalho:
                cabecalho = False
            else:
                console.print(f"[cyan]Código:[/cyan] {linha[0]}")
                console.print(f"[cyan]Nome:[/cyan] {linha[1]}")
                console.print(f"[cyan]Tipo de movimentação:[/cyan] {linha[2]}")
                console.print(f"[cyan]Quantidade:[/cyan] {linha[3]}")
                console.print()