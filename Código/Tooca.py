#---------- Entrada ----------

livros = []
Estudantes = []

senha_funcionario = "Tooca"

while True:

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

#---------- Aba funcionário ----------

  if opção == "1":

    #--- Senha ---
    senha_digitada = input("Digite a senha: ")

    if senha_digitada == senha_funcionario:
      print("\nAcesso Permitido UHUUUUUU")

      while True:
        print("\n============================")
        print("     Aba de funcionário     ")
        print("============================")

        print('\n1 = Cadastrar Livros')
        print('2 = Listar Livros')
        print('3 = Excluir Livros')
        print('4 = Retornar ao início')

        print()
        opção_funcionário = input('Escolha uma opção: ')

  # ==== Aba funcionário - Cadastro de Livro ====

        if opção_funcionário == "1":
          print("\n=====Cadastro de Livros=====")
          print()

          nome_livro = input("Nome do livro: ")
          autor_livro = input("Nome do autor: ")
          ISBN = (input("Código do livro (ISBN): "))

    #Essa aba vai ser categoria

          categorias = [
              "Literatura infantil", "Literatura juvenil", "Educação",
              "Ficção", "Terror", "Suspense/thriller", "Fantasia",
              "Romance", "História", "Filosofia", "Ficção científica",
              "Bibliografia"
          ]

          print("\n=====Categorias=====")
          print()
          print(categorias)

          categoria = int(input("\nEscolha a categoria (1 e 12): ")) #São 12 até agora

          if 1 <= categoria <= 12:

            livro = {
              "Nome": nome_livro,
              "Autor": autor_livro,
              "ISBN": ISBN,
              "Categoria": categorias[categoria - 1]
            }

            for livro_existente in livros: #Criei para não haver repetição, o for vai percorrer a lista de livros e verificar se o ISBN já existe, se existir, ele não vai adicionar o livro e vai mostrar a mensagem de que o livro já está cadastrado.
              if livro_existente["ISBN"] == ISBN:
                print("\nLivro já cadastrado no sistema")
                break

            else:
              livros.append(livro)
              print("\nLivro Cadastrado")

          else:
              print("\nCategoria Inválida")

  # ==== Aba funcionário - Listar Livros ====

        elif opção_funcionário == "2":

          if len(livros) == 0:
            print("Não há livros disponíveis no sistema")

          else:
            print()
            print("============================")
            print("=====Catálogo de livros=====")
            print("============================")

            for livro in livros:
              print("\nNome: ", livro["Nome"])
              print("Autor: ", livro["Autor"])
              print("Categoria: ", livro["Categoria"])
              print("ISBN: ", livro["ISBN"])

  # ==== Aba funcionário - Deletar Livros ====

        elif opção_funcionário == "3":

          nome_excluir = (input("\nRelate qual livro deseja excluir (ISBN): "))

          #Em resumo do que fiz aqui

          for livro in livros:
            if livro["ISBN"] == nome_excluir:
              livros.remove(livro)
              print("\nLivro Removido!")
              break

          else:
            print("\nLivro não foi encontrado")

  # ==== Aba funcionário - Retorno ao início ====

        elif opção_funcionário == "4":
          break

        else:
          print("\nOpção inválida")

    else:
      print("\nSenha Incorreta")


#---------- Aba Estudante ----------


  elif opção == "2":
    print('\n1 = Entrar na Conta')
    print('2 = Criar uma conta')
    print('3 = Voltar para o Início')

    print()
    opção_login = input("Escolha uma opção: ")


    #--- Entrar na Conta ---

    if opção_login == "1":

      print()
      nome_usuário = input("Nome do Usuário: ")
      senha_usuário = input("Senha do Usuário: ")

      for estudante in Estudantes:
            if estudante["Nome"] == nome_usuário and estudante["Senha"] == senha_usuário:
              print("Login efetivado com sucesso UWUUUUU")

              while True:
                  print("\n============================")
                  print("     Aba de Estudante    ")
                  print("============================")

                  print('\n1 = Visualizar Livros')
                  print('2 = Pesquisar Livros')
                  print('3 = Solicitar empréstimo')
                  print('4 = Consultar os empréstimos (inventário)')
                  print('5 = Voltar ao menu principal')

                  print()
                  opção_estudante = input('Escolha uma opção: ')


                  # ==== Aba Aluno - Ver Livros ====

                  if opção_estudante == "1":
                    if len(livros) == 0:
                      print("\nNenhum livro disponível no sistema TURURU")

                    else:
                      print("\n============================")
                      print("=====Catálogo de livros=====")
                      print("============================")

                      for livro in livros:
                        print()
                        print("Nome: ", livro["Nome"])
                        print("Autor: ", livro["Autor"])
                        print("Categoria: ", livro["Categoria"])
                        print("ISBN: ", livro["ISBN"])


                  # ==== Aba Aluno - Pesquisar ====

                  elif opção_estudante == "2":

                      pesquisa = input("\nDigite o nome do livro desejado: ")

                      for livro in livros:

                        if pesquisa.lower() == livro["Nome"].lower(): #Usei o lower porque meio que funciona se estiver minusculo ou maiusculo a pesquisa!

                          print()
                          print("\nLivro encontrado")
                          print("Nome: ", livro["Nome"])
                          print("Autor: ", livro["Autor"])
                          print("Categoria: ", livro["Categoria"])
                          print("ISBN: ", livro["ISBN"])
                          break

                      else:
                        print("Livro não encontrado tururu")


                  # ==== Aba Aluno - Cadastrar o livro ====

                  elif opção_estudante == "3":
                    nome_livrinho = (input("\nDigite o nome do Livro desejado: "))

                    for livro in livros:

                      if nome_livrinho.lower() == livro["Nome"].lower(): #Usei o lower porque meio que funciona se estiver minusculo ou maiusculo a pesquisa!
                        print("\nLivro encontrado")
                        print("\nTítulo: ", livro["Nome"])

                        confirmar = input("\nDeseja colocar esse livro ao seu inventário (Sim / Não): ")

                        if confirmar.lower() == "sim": #Pensei em adicionar livro se não for repetido!, vou ver se consigo / Revisão futura, muito melhor usar o lower!

                          if livro not in estudante["Inventário"]:
                            estudante["Inventário"].append(livro)
                            print("\nLivro adicionado ao seu inventário")

                          else:
                            print("\nVocê já possui esse livro no inventário")

                        elif confirmar.lower() == "não" or confirmar.lower() == "nao":
                          print("\nLivro não foi adicionado ao inventário")

                        else:
                          print("\nOpção inválida")

                        break

                    else:
                      print("\nLivro Inválido, não foi encontrado no sistema")


                  # ==== Aba Aluno - Ver seu inventário ====

                  elif opção_estudante == "4":
                    if len(estudante["Inventário"]) == 0:
                      print("Não há nenhum livro disponível em seu inventário ", nome_usuário, ".")

                    else:
                       print("\n===== Meu Inventário =====")

                       for livro in estudante["Inventário"]:

                        print("\nNome:", livro["Nome"])
                        print("Autor:", livro["Autor"])
                        print("ISBN:", livro["ISBN"])
                        print("----------------------------")


                  # ==== Aba Aluno - Voltar pro início ====

                  elif opção_estudante == "5":
                   break

                  else:
                    print("\nOpção Inválida")


              break

      else:
        print("\nLogin ou senha inválidos, ou não criados")


    #--- Criar Conta ---

    elif opção_login == "2":
          nome_usuário = input("\nNome do Usuário: ")
          senha_usuário = input("Senha do Usuário: ")

          Estudante = {
              "Nome": nome_usuário,
              "Senha": senha_usuário,
              "Inventário": []
          }

          for Estudante_Existente in Estudantes:
              if Estudante_Existente["Nome"].lower() == nome_usuário.lower(): #Usei o lower porque meio que funciona se estiver minusculo ou maiusculo a pesquisa, BORAA!
                print("\nUsúario já cadastrado no sistema")
                break

          else:
            Estudantes.append(Estudante)
            print("\nUsuário Cadastrado")


    #--- Voltar ao início ---

    elif opção_login == "3":
      print("\nRetornando ao menu principal")

    else:
      print("\nOpção inválida")

#--- Fim da Conta ---


#---------- Aba Sair ----------

  elif opção == "3":
    print("\nAgradecemos pela preferência com o Tooca")
    print("Até Mais")
    break

  else:
    print("\nOpção inválida")
