# Autor: Makson
# Vou criar função para procurar o produto
def buscas_produto(lista, codigo):
    for i in lista:
        if i[0] == codigo:
            return i
    return None