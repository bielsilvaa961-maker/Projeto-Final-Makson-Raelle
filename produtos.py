# Autor: Makson
# Vou criar função para procurar o produto
#   novo_produto = [codigo, nome, categoria, quantidade, estoque_minimo, quantidade_ideal, preco]
from rich.console import Console
console = Console()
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

# Vou iniciar a função de cadastar o produto
def cadastrar_produto(lista):
    console.rule("[bold cyan]CADASTRO DE PRODUTO[/bold cyan]")
    codigo = input("Código: ").strip()
    nome = input("Nome: ").strip()
    categoria = input("Categoria: ").strip()

    quantidade_texto = input("Quantidade: ").strip()
    while not quantidade_texto.isdigit():
        console.print("[yellow]Digite apenas números inteiros positivos![/yellow]")
        quantidade_texto = input("Informe novamente a quantidade: ").strip()
    quantidade = int(quantidade_texto)

    estoque_minimo_texto = input("Estoque mínimo: ").strip()
    while not estoque_minimo_texto.isdigit():
        console.print("[yellow]Digite apenas números inteiros![/yellow]")
        estoque_minimo_texto = input("Informe novamente o estoque mínimo: ").strip()
    estoque_minimo = int(estoque_minimo_texto)

    quantidade_ideal_texto = input("Quantidade ideal: ").strip()
    while not quantidade_ideal_texto.isdigit():
        console.print("[yellow]Digite apenas números inteiros![/yellow]")
        quantidade_ideal_texto = input("Informe novamente a quantidade ideal: ").strip()
    quantidade_ideal = int(quantidade_ideal_texto)

    preco = float(input("Preço (use ponto, exemplo: 12.50): "))
    novo_produto = [codigo, nome, categoria, quantidade, estoque_minimo, quantidade_ideal, preco]

    # Executar a função validar_produto para retornar um resultado, complementando o cadastro
    if validar_produto(lista, novo_produto):
        lista.append(novo_produto)
        print("Produto cadastrado com sucesso!")
    else:
        print("Erro: dados inválidos ou código já existente.")

# Criar função para consultar todos os produtos cadastrados
def consultar_produtos(lista):
    if len(lista) == 0:
        print("Não existem produtos cadastrados.")
    else:
        for produto in lista:
            print("Código:", produto[0])
            print("Nome:", produto[1])
            print("Categoria:", produto[2])
            print("Quantidade:", produto[3])
            print("Estoque mínimo:", produto[4])
            print("Quantidade ideal:", produto[5])
            print("Preço", produto[6])

# Criar a função para alterar o produto
def alterar_produto(lista):
    print("\n===== ALTERAR PRODUTO =====")
    codigo = input("Informe o código do produto: ")
    encontrado = buscar_produto(lista, codigo)
    if encontrado == None:
        print("Produto não encontrado.")
    else:
        print("Produto encontrado:", encontrado[1])
        novo_nome = input("Novo nome: ")
        nova_categoria = input("Nova categoria: ")
        novo_minimo = int(input("Novo estoque mínimo: "))
        nova_ideal = int(input("Nova quantidade ideal: "))
        novo_preco = float(input("Novo preço: "))

        if novo_nome.strip() == "" or nova_categoria.strip() == "":
            print("Nome e categoria são obrigatórios.")
        elif novo_minimo < 0 or nova_ideal < novo_minimo or novo_preco < 0:
           print("Erro: valores inválidos.") 
        else:
            encontrado[1] = novo_nome
            encontrado[2] = nova_categoria
            encontrado[4] = novo_minimo
            encontrado[5] = nova_ideal
            encontrado[6] = novo_preco
            print("\nProduto alterado com sucesso!")

def exluir_produto(lista):
    print("\n===== REMOVER PRODUTO =====")
    codigo = input("Informe o código do produto que deseja excluir: ")
    encontrado = buscar_produto(lista, codigo)
    if encontrado == None:
        print("Produto não encontrado.")
    else:
        confirmacao = input("Deseja realmente excluir? (s/n): ")
        if confirmacao == "s":
            lista.remove(encontrado)
            print("Produto excluído com sucesso!")
        else:
            print("Exclusão cancelada.")

def registrar_entrada(lista):
    print("\n===== REGISTRAR ENTRADA =====")
    codigo = input("Informe o código do produto: ")
    encontrado = buscar_produto(lista, codigo)
    if encontrado == None:
        print("Produto não encontrado.")
    else:
        quantidade = int(input("Quantidade recebida: "))
        if quantidade <= 0:
            print("Quantidade inválida.")
        else:
            encontrado[3] += quantidade
            print("Entrada registrada com sucesso!")
            return [codigo, encontrado[1], "Entrada", quantidade]

def registrar_saida(lista):
    print("\n===== REGISTRAR SAÍDA =====")
    codigo = input("Informe o código do produto: ")
    encontrado = buscar_produto(lista, codigo)
    if encontrado == None:
        print("Produto não encontrado.")
    else:
        print("Quantidade disponível:", encontrado[3])
        quantidade = int(input("Quantidade que sairá: "))
        if quantidade <= 0 or quantidade > encontrado[3]:
            print("Quantidade inválida.")
        else:
            encontrado[3] -= quantidade
            print("Saída registrada com sucesso!")
            return [codigo, encontrado[1], "Saída", quantidade]