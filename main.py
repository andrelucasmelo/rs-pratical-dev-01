def main():
    
    contatos = []

    carregar_dados()
    
    while(True):
        input = show_menu_principal()

        match input:
            case 1:
                listar_contatos(False)
            case 2:
                listar_contatos(True)

def show_menu_principal():
    print("##### MENU #####")
    print()
    print("1 - Listar contatos")
    print("2 - Listar contatos favoritos")
    print("3 - Adicionar contato")
    print("4 - Editar contato")
    print("5 - Apagar contato")
    print()
    opcao = input("Escolha uma opção: ")

    return opcao

def listar_contatos(favorito):
    print("Listando contatos: \n\n")
    for line in contatos:
        if favorito:
            if not line['favorito']:
                pass
        imprimir_contato(line)

    print("\n\n Fim da Lista")

def imprimir_contato(contato):
    print(f"Nome: {contato['nome']} Tel:{contato['telefone']} " \
          "Email:{contato['email']} ⭐:{imprimir_favorito(contato['favorito'])}")

def imprimir_favorito(status):
    if status:
        return "[X]"
    else:
        return "[ ]"

def carregar_dados():
    global contatos
    
    with open('agenda.txt', "r") as agenda:
        for line in agenda:
            contatos.append(line)
    
def gravar_dados():
    with open('agenda.txt', 'w') as agenda:
        for line in contatos:
            agenda.write(line)

if __name__ == '__main__':
    main()