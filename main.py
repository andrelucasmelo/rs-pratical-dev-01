import json


def main():
    carregar_dados()
    
    while(True):
        entrada = show_menu_principal()

        if entrada == "1":
            listar_contatos(False)
        if entrada == "2":
            listar_contatos(True)
        if entrada == "3":
            adicionar_contato()
        if entrada == "0":
                break
        pass

    print("Agenda encerrada")


def show_menu_principal() -> int:
    print("##### MENU #####")
    print()
    print("1 - Listar contatos")
    print("2 - Listar contatos favoritos")
    print("3 - Adicionar contato")
    print("4 - Editar contato")
    print("5 - Apagar contato")
    print()
    print("0 - Sair")
    opcao = input("Escolha uma opção: ")

    return opcao

def listar_contatos(favorito):
    print("Listando contatos: \n")
    i = 0
    for line in contatos:
        if favorito:
            if not line['favorito']:
                pass
        imprimir_contato(line, i)
    i+=1

    input("\n\n FIM - Pressione qualquer tecla para continuar")

def imprimir_contato(contato, i):
    print(f"Nome: {contato['nome']} \nTel:{contato['telefone']} \n" \
          f"Email:{contato['email']} \nFavorito⭐:{imprimir_favorito(contato['favorito'])}\n" \
            f"Indice: {i}")

def imprimir_favorito(status):
    if status:
        return "[X]"
    else:
        return "[ ]"
    
def adicionar_contato():
    print("Adicionando um novo contato: \n\n")

    nome = input("Adicione o nome do novo contato: ")
    telefone = input("Adicione o telefone do novo contato: ")
    email = input("Adicione o email do novo contato: ")
    favorito = favoritar_contato()

    contatos.append(formatar_dados(nome, telefone, email, favorito))
    gravar_dados()


def favoritar_contato():
    while(True):
        entrada = input("Deseja favoritar o contato ? (Escolha \"Sim\" ou \"Não\".): ")
        if entrada == "Sim" or entrada == "sim":
            favorito = True
            break
        elif entrada == "Não" or entrada == "Não" or entrada == "Nao" or entrada == "nao":
            favorito = False
            break
        else:
            print("Opção invalida: Tente Novamente")
            pass
    return favorito

def formatar_dados(nome, telefone, email, favorito):
    return {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": favorito
    }    

def carregar_dados():
    with open('agenda.txt', "r") as agenda:
        for line in agenda:
            data = json.loads(line)
            contatos.append(data)
        agenda.close()
    
def gravar_dados():
    with open('agenda.txt', 'w') as agenda:
        for line in contatos:
            agenda.write(json.dumps(line))
        agenda.close()

if __name__ == '__main__':
    contatos = []
    main()