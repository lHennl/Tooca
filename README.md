<p align = "center">
  Português | <a href="README.en.md">Inglês</a>
</p>

<!-- Essa parte será o sumário (Sumário) -->
<!-- Ainda to ajeitando, então, se der erro vou ver viu) -->

## Sumário
- [Sobre](#sobre)
- [Objetivo](#objetivo)
- [Funcionalidades](#funcionalidades)
- [Tecnologias e Conteúdos Utilizados](#tecnologias-e-conteúdos-utilizados)
- [Funcionamento do Sistema](#funcionamento-do-sistema)
- [Como executar](#como-executar)
- [Materiais do Projeto](#materiais-do-projeto)
- [Estrutura do Repositório](#estrutura-do-repositório)
- [Prints do Sistema](#prints-do-sistema)
- [Testes Realizados](#testes-realizados)
- [Informações](#informações)
- [Integrantes da Equipe](integrantes_da_equipe)

<!-- Essa parte seria a descrição do projeto (Sobre) -->

## Sobre
**Tooca** trata-se de um sistema desenvolvido para simular o funcionamento de uma biblioteca, permitindo que funcionários e estudantes realizem operações de maneira simples e organizada. `Tooca`

O projeto surgiu da proposta de desenvolver uma solução utilizando os conhecimentos de programação estudados em sala de aula, aplicando lógica de programação e estruturas fundamentais da linguagem Python.


> [!NOTE]
> **É importante destacar que o projeto está em desenvolvimento contínuo, ou seja, pode haver erros e itens ainda não adicionados**

<!-- Essa parte seria o Objetivo do projeto (objetivo) -->

## Objetivo
Desenvolver um sistema funcional de biblioteca que permita organizar o catálogo de livros, gerenciar estudantes e registrar solicitações de empréstimos, facilitando o controle das atividades realizadas.

<!-- Essa parte seria as Funcionalidades do projeto (Funcionalidades) -->
<!-- Tô fazendo isso só para dividir -->

## Funcionalidades
Em retorno, o **Tooca** possui funcionalidades voltadas à organização e ao gerenciamento da biblioteca, oferecendo diferentes opções de acesso para funcionários e estudantes. Cada perfil conta com recursos específicos para facilitar a administração do acervo e a consulta aos livros disponíveis, por isso vai muito além das escolhas bases recitada em [Sobre](#sobre), sendo elas:

### Funcionário
- Acesso ao sistema por senha.
- Cadastro de livros.
- Consulta ao catálogo.
- Remoção de livros pelo ISBN.
- Gerenciamento do acervo da biblioteca.

### Estudante
- Cadastro de estudantes.
- Login na conta.
- Visualização do catálogo de livros.
- Pesquisa de livros.
- Solicitação de empréstimos.
- Consulta ao inventário.

### Organização
- Armazenamento de livros.
- Registro de estudantes.
- Controle do inventário.
- Validação de entradas.
- Navegação por menus interativos.

> [!IMPORTANT]
> **O sistema possui opções específicas para funcionários e estudantes, permitindo diferentes operações de acordo com o tipo de acesso**

<!-- Essa parte seria as Tecnologias e Conteúdos Utilizados no projeto (Tecnologias e Conteúdos Utilizados) -->

## Tecnologias e Conteúdos Utilizados
O projeto foi desenvolvido utilizando:

- **Python:** linguagem utilizada na construção do sistema.
- **input() e print():** entrada e exibição de informações.
- **if, elif e else:** estruturas condicionais.
- **while e for:** estruturas de repetição.
- **Listas e dicionários:** armazenamento e organização dos dados.
- **append() e remove():** manipulação de informações.
- **Variáveis:** armazenamento de dados durante a execução.
- **Fluxograma:** representação das etapas e decisões do sistema

<!-- Essa parte seria sobre como funciona o projeto / sistema (Funcionamento do Sistema) -->

## Funcionamento do Sistema
O sistema apresenta um menu principal com opções de acesso para funcionários, estudantes ou encerramento do programa.
Cada usuário possui opções específicas de acordo com seu tipo de acesso. O programa recebe as informações, realiza as verificações necessárias e apresenta os resultados na tela.
O funcionamento é baseado em menus interativos, estruturas condicionais e laços de repetição

<!-- É o como executar, já é claro (Como executar) -->

## Como executar

### Requesitos
- Visual Studio Code, Python 3, Collab ou outro ambiente de desenvolvimento de python acessível aberto.

### Passo a Passo

1. Clone ou baixe o repositório para seu computador.

2. Abra a pasta do projeto no Visual Studio Code.

3. Execute o seguinte comando no terminal:

   ```bash
   python "Código/Tooca.py"
   ```

4. Siga as opções apresentadas no menu principal.

>[!TIP]
>**Certifique-se de ter o Python 3 instalado antes de executar o programa. Utilize o terminal do VS Code para iniciar o sistema**

<!-- Materiais do Projeto Maroto (Materiais do Projeto) -->

## Materiais do Projeto

### Fluxograma
- [Acessar Fluxograma do Sistema](https://miro.com/app/board/uXjVEHZmm38=/?share_link_id=452091068584)

> O fluxograma também está disponível na pasta `Fluxograma/` do repositório Tooca.

### Apresentação do projeto
- [Acessar Slides do Projeto](https://view.genially.com/6b018a7ac2b3153db9b42601)

> A apresentação também está disponível na pasta `Slides/` do repositório Tooca.

<!-- Toda a parte do repositório, onde fica os arquivos, pastas, entre outros, é uma árvore, para saber! (Estrutura do Repositório) -->

## Estrutura do Repositório
```text
Tooca/
│
├── Código/
│   ├── Tooca Início do sistema.py
│   └── Tooca.py
│
├── Fluxograma/
│   └── fluxograma.md
│
├── Prints do Sistema/
│   ├── 1- Menu principal.png
│   ├── 2- Acesso Funcionário.png
│   ├── 3- Cadastro de Livros.png
│   ├── 3.1- Cadastro de Livros.png
│   ├── 4- Listar Livros.png
│   ├── 5- Cadastro Estudante.png
│   ├── 6- Emprestimo.png
│   └── 7- Encerramento.png
│
├── Slides/
│   └── apresentacao.md
│
├── README.en.md
└── README.md
```

<!-- Prints do Sistema (Prints do Sistema) -->

## Prints do Sistema
> As prints do sistema também estão disponíveis na pasta `Prints do Sistema/` do repositório Tooca.

<!-- Testes Realizados (Testes Realizados) -->

## Testes Realizados
- Cadastro de livro com informações válidas.
- Tentativa de acesso com senha incorreta.
- Pesquisa de livro inexistente.
- Seleção de opção inválida no menu.
- Verificação do cadastro de estudantes.


<!-- Aqui são as informações acadêmicas sobre o projeto, ou seja, a disciplina, professora, projeto, etc... (Informações) -->

## Informações
- **Disciplina:** Coding
- **Docente:** Vitória Freire
- **Projeto:** Tooca - Sistema de Gerenciamento de Biblioteca

<!-- Por fim aqui é a aba de nomes do integrantes do projeto, a equipe!... (Integrantes da Equipe) -->

## Integrantes da Equipe
- Carlos Henrique Barros de Mello
- Marinaldo Olivares dos Santos Filho
- João Victor Santos Torres de Lima
- Luiz Rayner Santos do Nascimento
- Ryan Vilela de Omena

**Tooca - Organização, acesso e incentivo à leitura.**
