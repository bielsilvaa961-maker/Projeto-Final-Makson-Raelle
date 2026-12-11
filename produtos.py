# Autor: Makson
# Vou criar função para procurar o produto
#   novo_produto = [codigo, nome, categoria, quantidade, estoque_minimo, quantidade_ideal, preco]
from rich.console import Console
from rich.table import Table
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
    codigo = input("Código: ").strip().upper()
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

    preco = float(input("Preço (use ponto, exemplo: 12.50): ").strip())
    novo_produto = [codigo, nome, categoria, quantidade, estoque_minimo, quantidade_ideal, preco]

    # Executar a função validar_produto para retornar um resultado, complementando o cadastro
    if validar_produto(lista, novo_produto):
        lista.append(novo_produto)
        console.print("[green]Produto cadastrado com sucesso![/green]")
    else:
        console.print("[red]Erro: dados inválidos ou código já existente.[/red]")

# Criar função para consultar todos os produtos cadastrados
def consultar_produtos(lista):
    if len(lista) == 0:
        console.print("[yellow]Não existem produtos cadastrados.[/yellow]")
    else:
        console.rule("[cyan bold]PRODUTOS CADASTRADOS[/cyan bold]")
        categorias = []
        for produto in lista:
            categoria = produto[2].strip().upper()
            if categoria not in categorias:
                categorias.append(categoria)
        for categoria in categorias:
            tabela = Table(title=f"PRODUTOS - {categoria.upper()}", header_style="bold cyan", show_lines=True)
            tabela.add_column("Código")
            tabela.add_column("Nome")
            tabela.add_column("Categoria")
            tabela.add_column("Quantidade", justify="right")
            tabela.add_column("Estoque mínimo", justify="right")
            tabela.add_column("Quantidade ideal", justify="right")
            tabela.add_column("Preço", justify="right")
            for produto in lista:
                if produto[2].strip().upper() == categoria:
                        tabela.add_row(
                        str(produto[0]),
                        produto[1],
                        categoria,
                        str(produto[3]),
                        str(produto[4]),
                        str(produto[5]),
                        f"R$ {produto[6]:.2f}"
                        )
            console.print(tabela)

# Criar a função para alterar o produto
def alterar_produto(lista):
    console.rule("[bold cyan]ALTERAR PRODUTO[/bold cyan]")
    codigo = input("Informe o código do produto: ").strip().upper()
    encontrado = buscar_produto(lista, codigo)
    if encontrado == None:
        console.print("[red]Produto não encontrado.[/red]")
    else:
        print("Produto encontrado:", encontrado[1])
        novo_nome = input("Novo nome: ").strip()
        nova_categoria = input("Nova categoria: ").strip()
        novo_minimo = int(input("Novo estoque mínimo: ").strip())
        nova_ideal = int(input("Nova quantidade ideal: ").strip())
        novo_preco = float(input("Novo preço: ").strip())

        if novo_nome.strip() == "" or nova_categoria.strip() == "":
            console.print("[yellow]Nome e categoria são obrigatórios.[/yellow]")
        elif novo_minimo < 0 or nova_ideal < novo_minimo or novo_preco < 0:
           console.print("[red]Erro: valores inválidos.[/red]") 
        else:
            encontrado[1] = novo_nome
            encontrado[2] = nova_categoria
            encontrado[4] = novo_minimo
            encontrado[5] = nova_ideal
            encontrado[6] = novo_preco
            console.print("[green]\nProduto alterado com sucesso![/green]")

def excluir_produto(lista):
    console.rule("[cyan bold]REMOVER PRODUTO[/cyan bold]")
    codigo = input("Informe o código do produto que deseja excluir: ").strip().upper()
    encontrado = buscar_produto(lista, codigo)
    if encontrado == None:
        console.print("[red]Produto não encontrado.[/red]")
    else:
        console.print(f"[yellow]Produto: {encontrado[1]}[/yellow]")
        confirmacao = input("Deseja realmente excluir? (s/n): ").strip().lower()
        if confirmacao == "s":
            lista.remove(encontrado)
            console.print("[green]Produto excluído com sucesso![/green]")
        else:
            console.print("[blue]Exclusão cancelada.[/blue]")

def registrar_entrada(lista):
    console.rule("[cyan bold]RESGISTRAR ENTRADA[/cyan bold]")
    codigo = input("Informe o código do produto: ").strip().upper()
    encontrado = buscar_produto(lista, codigo)
    if encontrado == None:
        console.print("[red]Produto não encontrado.[/red]")
    else:
        console.print(f"[yellow]Produto encontrado: {encontrado[1]}[/yellow]")
        quantidade = int(input("Quantidade recebida: ").strip())
        if quantidade <= 0:
            console.print("[red]Quantidade inválida.[/red]")
        else:
            encontrado[3] += quantidade
            console.print("[green]Entrada registrada com sucesso![/green]")
            return [codigo, encontrado[1], "Entrada", quantidade]

def registrar_saida(lista):
    console.rule("[cyan bold]RESGISTRAR SAÍDA[/cyan bold]")
    codigo = input("Informe o código do produto: ").strip().upper()
    encontrado = buscar_produto(lista, codigo)
    if encontrado == None:
        console.print("[red]Produto não encontrado.[/red]")
    else:
        console.print(f"[yellow]Produto encontrado: {encontrado[1]}[/yellow]")
        print("Quantidade disponível:", encontrado[3])
        quantidade = int(input("Quantidade que sairá: ").strip())
        if quantidade <= 0 or quantidade > encontrado[3]:
            console.print("[red]Quantidade inválida.[/red]")
        else:
            encontrado[3] -= quantidade
            console.print("[green]Saída registrada com sucesso![/green]")
            return [codigo, encontrado[1], "Saída", quantidade]