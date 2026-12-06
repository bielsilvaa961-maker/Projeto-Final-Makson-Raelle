#Autor: Raelle

#Salvar Produtos
import csv
def salvar_produtos(lista):
    with open("produtos.csv", "w", newline= "", encoding="utf-8") as arq:
        salvador = csv.writer(arq)
        salvador.writerow(["codigo","nome","categoria","quantidade","estoque_minimo","quantidade_ideal","preco"])
        for produto in lista:
            salvador.writerow(produto)
        
#Carregar Produtos
def carregar_produtos():
    produtos = []
    with open("produtos.csv", "r", newline= "", encoding="utf-8") as arq:
        leitor = csv.reader(arq)
        cabecalho = True
        for linha in leitor:
            if cabecalho:
                cabecalho = False
            else:
                quantidade = int(linha[3])
                estoque_minimo = int(linha[4])
                quantidade_ideal = int(linha[5])
                preco = float(linha[6])
                produto = [
                    linha[0],
                    linha[1],
                    linha[2],
                    quantidade,
                    estoque_minimo,
                    quantidade_ideal,
                    preco
                ]
                produtos.append(produto)
        return produtos
                      