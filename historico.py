# Autor: Raelle 

import csv 

def salvar_movimentacao(movimentacao):
    with open("movimentacoes.csv","a",newline="",encoding="utf-8") as arq:
        salvador = csv.writer(arq)
        if arq.tell() == 0:
            salvador.writerow(["codigo","nome","tipo","quatidade"])
            salvador.writerow(movimentacao)