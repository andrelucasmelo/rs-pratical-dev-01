def main():
    
    while(True):
        input = show_menu_principal()

def show_menu_principal():
    print("##### MENU #####")
    print()
    print("1 - Listar contatos")
    print("2 - Listar contatos favoritos")
    print("3 - Editar contato")
    print("4 - Apagar contato")
    print()
    opcao = input("Escolha uma opção: ")

    return opcao
if __name__ == '__main__':
    main()