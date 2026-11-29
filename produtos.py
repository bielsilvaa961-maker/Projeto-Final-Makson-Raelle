# Autor: Makson
# Vou criar função para procurar o produto
def buscar_produto(lista, codigo):
    for i in lista:
        if i[0] == codigo:
            return i
    return None

# Vou criar uma função para validar o produto
def validar_produto(lista, produto):
    encontrado = buscar_produto(lista, produto[0])
    if encontrado != None:
        return False
    if produto[0].strip() == "":
        return False
    if produto[1].strip() == "" or produto[2].strip() == "":
        return False
    if produto[3] < 0 or produto[4] < 0 or produto[6] < 0:
        return False
    if produto[5] < produto[4]:
        return False
    return True