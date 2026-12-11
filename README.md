
# 🍔 ByteBurger

Projeto Integrador — Técnico em Desenvolvimento de Sistemas.

## Sobre o projeto

O ByteBurger é um sistema web desenvolvido para digitalizar
o cadastro e a consulta dos produtos do cardápio de uma
lanchonete.

O projeto tem como objetivo substituir processos manuais,
facilitando o armazenamento e a organização das informações
dos produtos.

## Cadastro de produtos

- Criação de um banco de dados relacional.
- Relacionamento entre produtos e categorias.
- Formulário web para cadastro de produtos.
- Validação dos campos obrigatórios.
- Validação dos valores informados.
- Integração entre a aplicação web e o MySQL.
- Confirmação visual do cadastro.
- Controle de disponibilidade no cardápio.


## Tecnologias utilizadas

- HTML5
- CSS3
- Python
- Flask
- MySQL
- MySQL Connector
- Jinja2

## Estrutura do projeto

    ByteBurger/
    ├── static/
    │   ├── logo.png
    │   └── style.css
    ├── templates/
    │   └── index.html
    ├── app.py
    ├── banco.sql
    ├── dados_teste.sql
    ├── consultas.sql
    ├── requirements.txt
    ├── README.md
    └── .gitignore

## Pré-requisitos

- Python instalado.
- MySQL Server instalado e em execução.
- MySQL Workbench ou outro cliente MySQL.
- Visual Studio Code ou outro editor de código.

## Configuração do banco de dados

1. Abra o MySQL Workbench.
2. Conecte-se ao servidor MySQL local.
3. Execute o arquivo banco.sql.
4. Opcionalmente, execute dados_teste.sql uma única vez
   para cadastrar os produtos de demonstração.

O banco utilizado pela aplicação é byteburger.

A configuração padrão utiliza o usuário root,
o endereço 127.0.0.1 e a porta 3306.

## Executando no macOS

Abra a pasta do projeto no VS Code.

Crie o ambiente virtual:

    python3 -m venv .venv

Ative o ambiente virtual:

    source .venv/bin/activate

Instale as dependências:

    python3 -m pip install -r requirements.txt

Configure a senha do seu MySQL no terminal Zsh:

    read -s "MYSQL_PASSWORD?Digite a senha do MySQL: "
    export MYSQL_PASSWORD

Execute a aplicação:

    python3 app.py

## Executando no Windows

Abra a pasta do projeto no VS Code.

Crie o ambiente virtual:

    python -m venv .venv

Instale as dependências pelo PowerShell:

    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

Configure a senha do seu MySQL:

    $env:MYSQL_PASSWORD = Read-Host "Digite a senha do MySQL"

Execute a aplicação:

    .\.venv\Scripts\python.exe app.py

## Acessando o sistema

Após iniciar a aplicação, acesse no navegador:

http://127.0.0.1:5000

Mantenha o terminal aberto enquanto estiver utilizando
o sistema.

Para encerrar a aplicação, pressione Ctrl + C.

## Segurança

A senha do MySQL é configurada por meio de uma variável
de ambiente e não é armazenada no código-fonte.

Cada usuário deve utilizar a senha do seu próprio
servidor MySQL.

Esta aplicação foi desenvolvida para fins acadêmicos
e execução em ambiente local.