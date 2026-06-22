from biblioteca import *

def menu ():
    biblioteca = []
    
    while True:
        print("1 - Cadastrar livro")
        print("2 - Consultar livro")
        print("3 - Alterar dados")
        print("4 - Remover livro")
        print("5 - Listar todos")
        print("6 - Realizar empréstimo")
        print("7 - Realizar devolução")
        print("8 - Sair")

        opcao = int(input("Escolha uma opção: "))
        opcao_valida = False
        if opcao == 1:
            cadastrar(biblioteca)
            opcao_valida = True
        if opcao == 2:
            consulta_livro(biblioteca)
            opcao_valida = True
        if opcao == 3:
            alterar_dados(biblioteca)
            opcao_valida = True
        if opcao == 4:
            remover_livro(biblioteca)
            opcao_valida = True
        if opcao == 5:
            listar_livros(biblioteca)
            opcao_valida = True
        if opcao == 6:
            emprestimo_livro(biblioteca)
            opcao_valida = True
        if opcao == 7:
            devolucao_livro(biblioteca)
            opcao_valida = True
        if opcao == 8:
            print("Programa encerrado.")
            opcao_valida = True
            break
        if opcao_valida == False:
            print("Opção inválida.")
menu()