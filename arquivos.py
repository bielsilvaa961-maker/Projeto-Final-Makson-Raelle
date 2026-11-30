#Autor: Raelle
import csv
def salvar_produtos(lista):
    with open("produtos.csv", "w", newline= "", encoding="utf-8") as arq:
        salvador = csv.writer(arq)
        salvador.writerow(["codigo","nome","categoria","quantidade","estoque_minimo","quantidade_ideal","preco"])
    for produto in lista:
        salvador.writerow(produto)        