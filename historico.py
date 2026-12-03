# Autor: Raelle 

import csv 

def salvar_movimentacao(movimentacao):
    with open("movimentacoes.csv","a",newline="",encoding="utf-8") as arq:
        salvador = csv.writer(arq)
        if arq.tell() == 0:
            salvador.writerow(["codigo","nome","tipo","quatidade"])
            salvador.writerow(movimentacao)
            
def consultar_movimentacoes():
    print("\n===== HISTÓRICO DE MOVIMENTAÇÕES =====")
    with open("movimentacoes.csv","r", newline="", encoding="utf-8") as arq:
        leitor = csv.reader(arq)
        cabecalho = True
        for linha in leitor:
            if cabecalho:
                cabecalho = False
            else:
                print(f"Código:{linha[0]}")
                print(f"Nome: {linha[1]}")
                print(f"Tipo de movimentação: {linha[2]}")
                print(f"Quantidade: {linha[3]}")
                