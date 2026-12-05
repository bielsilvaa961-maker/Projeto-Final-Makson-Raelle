#Autor: Raelle

def mostrar_alertas(lista):
    print("\=====ALERTAS DE ESTOQUE=====")
    
    if len(lista) == 0:
        print("Não existem produtos cadastrados.")
    else:
        encontrou = False
        for produto in lista:
            if produto[3] <= produto[4]:
                encontrou = True
                print("Produto:", produto[1])
                print("Quantidade disponível:", produto[3])
                print("Estoque mínimo:", produto[4])
                print("ATENÇÃO: ESTOQUE BAIXO!")
            if not encontrou:
                print("Todos os produtos estão com estoque acima do mínimo.")
                
def sugerir_reposicao(lista):
    print("\n=====SUGESTÕES DE REPOSIÇÃO=====")
    if len(lista) == 0:
        print("Não existem produtos cadastrados.")
    else:
        encontrou = False
        for produto in lista:
            if produto[3] < produto[5]: reposicao = produto[5] - produto[3]
            print("Produto:", produto[1])
            print("Quantidade disponível:", produto[3])
            print("Quantidade ideal:", produto[5])
            print("Quantidade do produto para reposição:", reposicao)
            encontrou = True
            if not encontrou:
                print("Todos os produtos estão em estoque ideal ou acima do ideal.")
                print("Logo, não há necessidades de reposição.")

