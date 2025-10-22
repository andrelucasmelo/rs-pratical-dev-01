def main():
    
    contatos = []
    
    while(True):
        input = show_menu_principal()

        match input:
            case 1:
                pass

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

def listar_contatos():
    pass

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