#---------- Entrada ----------

livros = []
Estudantes = []
Inventário = []

#To testando, aba das senhas
senha_funcionario = "Tooca90028922"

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
          nome_livro = input("Nome do livro: ")
          autor_livro = input("Nome do autor: ")
          ISBN = int(input("Código do livro (ISBN): ")) #Adicionei depois porque descobri depois, não sabia que se chamava ISBN, e seria mais facil pro aluno também

    #Essa aba vai ser categoria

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


          livro = {
              "Nome": nome_livro,
              "Autor": autor_livro,
              "ISBN": ISBN,
              "Categoria": categorias[categoria - 1]
          }

          livros.append(livro)
          print("\nLivro Cadastrado")

  # ==== Aba funcionário - Listar Livros ====

        elif opção_funcionário == "2":
          print(livros)

  # ==== Aba funcionário - Deletar Livros ====

        elif opção_funcionário == "3":

          nome_excluir = input("\nRelate qual livro deseja excluir")

          #Em resumo do que fiz aqui

          for livro in livros:
            if livro["Nome"] == nome_excluir:
              livros.remove(livro)
              print("\nLivro Removido UHUUUU")
              break

          else:
            print("Livro não foi encontrado")

  # ==== Aba funcionário - Retorno ao início ====

        elif opção_funcionário == "4":
          break

        else:
          print("\nOpção inválida")

    #Tava tentando fazer retornar a aba escolhida, mas volta pro início, "tentar ver isso"

    else:
      Print("\nSenha Incorreta")




#---------- Aba Estudante ----------


  elif opção == "2":
    print('\n1 = Entrar na Conta')
    print('2 = Criar uma conta')
    print('3 = Voltar para o Início')

    print()
    opção_login = input("Escolha uma opção: ")


    #--- Entrar na Conta --- AHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH

    if opção_login == "1":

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
                  print('2 = Solicitar empréstimo')
                  print('3 = Consultar os empréstimos (inventário)')
                  print('4 = Voltar ao menu principal')

                  print()
                  opção_estudante = input('Escolha uma opção: ')

                  if opção_estudante == "1":
                    if len(livros) == 0:
                      print("Nenhum livro disponível no sistema TURURU")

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


                  elif opção_estudante == "2":
                    Código = int(input("\nDigite o código do Livro desejado: "))

                    if Código == ISBN:
                      Inventário.append(livro)
                      print("Livro adicionado ao seu inventário")

                    else:
                      print("Livro Inválido, não foi encontrado no sistema")


                  elif opção_estudante == "3":
                    print(Inventário)

                  elif opção_estudante == "4":
                   break

                  else:
                    print("Opção Inválida")


              break

      else:
        print("Login ou senha inválidos, ou não criados")


    #--- Criar Conta ---

    elif opção_login == "2":
          nome_usuário = input("Nome do Usuário: ")
          senha_usuário = input("Senha do Usuário: ")

          Estudante = {
              "Nome": nome_usuário,
              "Senha": senha_usuário,
          }

          Estudantes.append(Estudante)
          print("\nUsuário Cadastrado")


    #--- Voltar ao início ---

    elif opção_login == "3":
      print("Retornando ao menu principal")
      break

    else:
      print("\nOpção inválida")

#--- Fim da Conta ---


#---------- Aba Sair ----------

  elif opção == "3":
    print("\nAgradecemos pela preferência com o Tooca")
    print("\nAté Mais")
    break

  else:
    print("\nOpção inválida")
