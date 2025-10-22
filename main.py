import json
import os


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
        if entrada == "4":
            editar_contato()
        if entrada == "5":
            apagar_contato()
        if entrada == "0":
                break
        else:
            input("\nOpção invalida. Pressione uma tela para continuar: ")
            pass

    print("Agenda encerrada")


def show_menu_principal() -> int:
    limpar_terminal()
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
    limpar_terminal()

    print("Listando contatos: \n")
    i = 0
    for line in contatos:
        if favorito:
            if line['favorito'] == False:
                continue
        imprimir_contato(line, i)
        i+=1

    input("\n\nFIM - Pressione qualquer tecla para continuar")

def imprimir_contato(contato, i):
    print(f"Nome: {contato['nome']} \nTel:{contato['telefone']} \n" \
          f"Email:{contato['email']} \nFavorito⭐:{imprimir_favorito(contato['favorito'])}\n" \
            f"Indice: {i}\n")

def imprimir_favorito(status):
    if status:
        return "[X]"
    else:
        return "[ ]"
    
def adicionar_contato():
    limpar_terminal()
    print("Adicionando um novo contato: \n\n")

    nome, telefone, email, favorito = inserir_dados_contato()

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

def inserir_dados_contato():
    nome = input("Adicione o nome do novo contato: ")
    telefone = input("Adicione o telefone do novo contato: ")
    email = input("Adicione o email do novo contato: ")
    favorito = favoritar_contato()

    return nome, telefone, email, favorito

def formatar_dados(nome, telefone, email, favorito):
    return {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": favorito
    }    


def editar_contato():
    limpar_terminal()
    indice = int(input("Digite o número de indice do contato para editar: "))
    
    print("\nEditando Contato: \n")

    imprimir_contato(contatos[indice], indice)

    while(True):
        print("\n###### Edição de dados: ######\n")
        nome, telefone, email, favorito = inserir_dados_contato()

        print("Verifique se os dados estão corretos: \n")

        editing_data = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": favorito
    }
        imprimir_contato(editing_data, 0)

        entrada = input("\nDeseja gravar os dados? (Sim ou Não): ")
        if entrada == "Sim" or entrada == "sim":
            contatos[indice] = formatar_dados(nome, telefone, email, favorito)
            break
        pass

def apagar_contato():
    limpar_terminal()
    indice = int(input("Digite o número de indice do contato para apagar: "))

    print("\nDados do Contato a Remover: \n")

    imprimir_contato(contatos[indice], indice)

    entrada = input("\nDeseja remover este contato? (Sim ou Não): ")
    
    if entrada == "Sim" or entrada == "sim":
        contatos.pop(indice)
        gravar_dados()
        pass
    else:
        input("\nDados mantidos. Pressione uma tecla para continuar. ")
        pass
    

def carregar_dados():
    with open('agenda.txt', "r") as agenda:
        for line in agenda:
            data = json.loads(line)
            contatos.append(data)
        agenda.close()
    
def gravar_dados():
    with open('agenda.txt', 'w') as agenda:
        for line in contatos:
            agenda.write(json.dumps(line)+"\n")
        agenda.close()

def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

if __name__ == '__main__':
    contatos = []
    main()