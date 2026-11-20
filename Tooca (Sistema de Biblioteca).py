# Sistema de Biblioteca

# ---------- Entrada ----------

livros = []

while True:
#Em resumo, tava dando um erro MEDIOCRE, toda vez que faziamos algo o sistema não retornava, então fui pesquisar e precisava do while true para ter esse retorno
#Pelo que vi, ele serve como loop infinito, então se quiser parar tem que dar um break em algo, acho que seria bom na aba de sair do sistema mesmo.

  print("============================")
  print("            Tooca           ")
  print("============================")
  print("    Sistema de Biblioteca   ")
  print("============================")

  print("\nBem vindo ao Tooca, o sistema de biblioteca virtual")
  print("\nEscolha uma das opções abaixo")

  print('\n1 = Funcionário')
  print('2 = Estudante')
  print('3 = Sair')

  print()
  opção = input('Escolha uma opção: ')

  # ---------- Aba funcionário ----------

  #Queria colocar que pra entrar colocasse uma senha específica (IDEIA POVO)

  if opção == "1":
    print("\n============================")
    print("     Aba de funcionário     ")
    print("============================")

    print('\n1 = Cadastrar Livros')
    print('2 = Listar Livros')
    print('3 = Excluir Livros')
    print('4 = Sair do sistema')

    print()
    opção_funcionário = input('Escolha uma opção: ')

     # ==== Aba funcionário - Cadastro de Livro ====

    if opção_funcionário == "1":
      nome_livro = input("Nome do livro: ")
      autor_livro = input("Nome do autor: ")

      categorias = [
          "Literatura infantil", "Literatura juvenil", "Educação",
          "Ficção", "Terror", "Suspense/thriller", "Fantasia",
          "Romance", "História", "Filosofia", "Ficção científica",
          "Bibliografia"
      ]

      print(categorias)

      categoria = int(input("\nEscolha a categoria (1 e 12): ")) #São 12 até agora]

      if 1 <= categoria <= 12:
          print("\nCategoria:", categorias[categoria - 1])

      else:
          print("Categoria Inválida")

#Essa aba vai ser categoria

      livro = {
          "Nome": nome_livro,
          "Autor": autor_livro,
          "Categoria": categorias[categoria - 1]
      }

      livros.append(livro)
      print("Livro Cadastrado")

    # ==== Aba funcionário - Listar Livros ====

    elif opção_funcionário == "2":
      print(livros)

    # ==== Aba funcionário - Deletar Livros ====

    elif opção_funcionário == "3":
      print("\nRelate qual livro deseja excluir")

      livros.append(livro)

    # ==== Aba funcionário - Saída do sistema ====

    elif opção_funcionário == "4":
      print("\nAté a próxima!")
      print("Encerrando o sistema...")
      break

    else:
      print("\nOpç]ão inválida")

      #Tava tentando fazer retornar a aba escolhida, mas volta pro início, tentar ver isso


  # ---------- Aba Estudante ----------

  elif opção == "2":
    print("\n============================")
    print("      Aba de Estudante      ")
    print("============================")

    print('\n1 = Visualizar Livros')
    print('2 = Pesquisar Livros')
    print('3 = Solicitar emprestímos')
    print('4 = Consultar emprestímos (Inventário)')

    print()
    opção_funcionário = input('Escolha uma opção: ')














  # ---------- Aba Sair ----------

  elif opção_funcionário == "3":
    print("\nAté a próxima!")
    print("Encerrando o sistema...")
    break

  # ---------- Opção Errada / Que não existe ----------

  else:
      print("\nOpção inválida")
