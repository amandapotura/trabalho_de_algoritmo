# Foi utilizada uma LLM (ChatGPT) como apoio durante o desenvolvimento deste trabalho.
# A ferramenta auxiliou na revisão do código e na identificação de possíveis melhorias.

class Livro:
    titulo = ""
    autor = ""
    ano = 0
    codigo = ""
    status = ""


def busca_livro_cod(biblioteca, codigo):
    # Procura um livro pelo código informado
    for livro in biblioteca: 
        if livro.codigo == codigo: 
            return livro 
    return None

def cadastrar(biblioteca):

    codigo = input("Código: ")
    
    resultado = busca_livro_cod(biblioteca, codigo)
    if resultado != None:
        print ("Código já cadastrado.")
        return
    
    livro = Livro()
    livro.titulo = input("Título do livro: ")
    livro.autor = input("Autor do livro: ")
    livro.ano = int(input("Ano de publicação: "))
    livro.codigo = codigo
    livro.status = "disponível"

    biblioteca.append(livro)

def consulta_livro(biblioteca):
    # Permite consultar por código ou por autor
    procura = int(input("Qual a maneira que deseja consultar um livro? \n 1-Código \n 2-Autor \n"))
    
    if procura == 1:
        codigo = input("Digite o código que deseja encontrar: ")
        resultado = busca_livro_cod(biblioteca, codigo)

        if resultado == None: 
            print("Livro não encontrado.")
        else:
            print(f"Código: {resultado.codigo}")
            print(f"Título: {resultado.titulo}")
            print(f"Autor: {resultado.autor}")
            print(f"Ano de publicação: {resultado.ano}")
            print(f"Status: {resultado.status}")
            print("------------------")
            return
    if procura == 2:
        autor = input("Digite o autor que deseja encontrar: ").lower()
        encontrou = False

        for livro in biblioteca:
            if livro.autor.lower() == autor:
                encontrou = True
                print(f"Código: {livro.codigo}")
                print(f"Título: {livro.titulo}")
                print(f"Autor: {livro.autor}")
                print(f"Ano: {livro.ano}")
                print(f"Status: {livro.status}")
                print("------------------")

        if encontrou == False:
            print("Livro não encontrado.")

def alterar_dados (biblioteca):
    # Permite que o usuario altere algum dado de um livro
    codigo = input("Digite o código do livro que deseja alterar algum dado: ")
    resultado = busca_livro_cod(biblioteca, codigo)

    if resultado == None:
        print ("Livro não encontrado.")
    else:
        print(f"O livro que deseja alterar é {resultado.titulo}.")
        alterar = input("O que deseja alterar? \n 1- Título \n 2- Ano \n 3- Autor \n")
    
        if alterar == "1":
            titulo = input("Digite o novo título para esse livro: ")
            resultado.titulo = titulo
            
        if alterar == "2":
            ano = int(input("Digite o novo ano para esse livro: "))
            resultado.ano = ano

        if alterar == "3":
            autor = input("Digite o novo autor para esse livro: ")
            resultado.autor = autor

        if alterar != "1" and alterar != "2" and alterar != "3":
            print("Opção inválida.")

def remover_livro (biblioteca):
    # Permite remover um livro e pede confirmação
    codigo = input("Digite o código do livro que deseja remover: ")
    resultado = busca_livro_cod(biblioteca, codigo)

    if resultado == None:
        print ("Livro não encontrado.")
        return
    print(f"Livro encontrado: {resultado.titulo}.")
    confirmacao = int(input("Deseja remover esse livro? \n 1-sim \n 2-não \n"))

    if confirmacao == 1:
        biblioteca.remove(resultado)
        print("Livro removido com sucesso!")
        return
    if confirmacao == 2:
        print("Operação cancelada.")
        return

def listar_livros(biblioteca):
    if len(biblioteca) == 0:
        print("Nenhum livro cadastrado.")
        return
    for livro in biblioteca:
        print(f"{livro.titulo} - {livro.ano}")
        print("-------------------")

def emprestimo_livro (biblioteca):
    # Só permite empréstimo se o livro estiver disponível
    codigo = input("Digite o código do livro que deseja retirar: ")
    resultado = busca_livro_cod(biblioteca, codigo)
    if resultado == None:
        print ("Nenhum livro encontrado.")
        return
    else:
        if resultado.status != "disponível":
            print("Livro já emprestado.")
            return
        if resultado.status == "disponível":
            resultado.status = "emprestado"
            print("Empréstimo realizado com sucesso!")
            return
        
def devolucao_livro (biblioteca):
    codigo = input("Digite o código do livro que deseja devolver: ")
    resultado = busca_livro_cod(biblioteca, codigo)
    if resultado == None:
        print ("Nenhum livro encontrado.")
        return
    if resultado.status == "disponível":
        print("Esse livro não foi emprestado. \nNão foi possível concluir a devolução.")
        return
    else:
        resultado.status = "disponível"
        print("Livro devolvido com sucesso!")
        return
    