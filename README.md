# rs-practical-dev-01

Ola, este é um exercicio de desenvolvimento para relembrar o uso de funções basicas em Python.

# Objetivos:

- Criar uma agenda funcional com Nome, Telefone, Email e marcação de contato Favorito.
- Função para listar todos os contatos.
- Função para listar apenas contato Favoritos.
- Função para Adicionar novo contato.
- Função para Editar um contato existente.
- Função para Remover um contato existente.

# Implementações:

Para garantir a persistencia das informações, foi implementada uma forma rudimentar de manter os dados, através da gravação de um arquivo TXT no formato JSON. 

Ao iniciar o programa, a função de carga de dados lê o arquivo linha a linha, parseia o texto para JSON e popula uma lista que mantem a agenda na memória.

Em todas as alterações, os dados são modificados na memoria e logo em seguida no arquivo em disco.

Ao finaliza, a lista persistida em memoria é parseada em texto e gravada no arquivo.


