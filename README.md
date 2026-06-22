# Sistema de Controle de Biblioteca

Trabalho Final da disciplina de Algoritmos e Programação.

## Descrição

Este projeto consiste em um sistema de controle de biblioteca desenvolvido em Python. O programa permite cadastrar, consultar, alterar e gerenciar livros por meio de um menu interativo executado no terminal.

Cada livro possui as seguintes informações:

- Título
- Autor
- Ano de publicação
- Código único
- Status (disponível ou emprestado)

---

## Funcionalidades

O sistema oferece as seguintes operações:

- Cadastrar livro
- Consultar livro por código
- Consultar livros por autor
- Alterar dados de um livro
- Remover livro
- Listar todos os livros cadastrados
- Realizar empréstimo
- Realizar devolução
- Encerrar o programa

---

### biblioteca.py

Contém:

- Classe `Livro`
- Busca de livros por código
- Cadastro de livros
- Consulta por código ou autor
- Alteração de dados
- Remoção de livros
- Empréstimo e devolução

### menu.py

Responsável pelo menu principal e pela interação com o usuário.

---

## Exemplo de Menu

```text
1 - Cadastrar livro
2 - Consultar livro
3 - Alterar dados
4 - Remover livro
5 - Listar todos
6 - Realizar empréstimo
7 - Realizar devolução
8 - Sair
```

---

## Conceitos Utilizados

- Funções
- Classes
- Listas
- Estruturas de decisão (`if`)
- Estruturas de repetição (`for` e `while`)
- Manipulação de objetos
- Organização modular do código

---

## Observações

Este projeto foi desenvolvido para fins acadêmicos como trabalho final da disciplina de Algoritmos e Programação.

Foi utilizada uma LLM (ChatGPT) como ferramenta de apoio para esclarecimento de dúvidas, revisão do código e sugestões de melhorias na implementação. 
Todas as funcionalidades foram revisadas, compreendidas e testadas pelo autor.
