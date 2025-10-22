def adicionar_contato(contatos, nome_contato, numero_contato):
    contato = {"Nome": nome_contato , "Número": numero_contato,"Email": email_contato, "favorito": False}
    contatos.append(contato)
    print(f"{nome_contato} adicionado com sucesso!")
    return

def ver_contatos(contatos):
    print("\nLista de contatos")
    for indice, contato in enumerate(contatos, start=1):
        favorito = "☆" if contato["favorito"] else " "
        nome_contato = contato["Nome"]
        print(f"""{indice}.[{favorito}] {nome_contato} - {numero_contato} - {email_contato}""")
    return

def editar_contatos(contatos, indice_contato):
    if indice_contato < 1 or indice_contato > len(contatos):
        print("Contato inválido!")
        return
    
    contato = contatos[indice_contato - 1]
    print(f"\nEditando contato: {contato['Nome']}")

    novo_nome = input("Novo nome (deixe em branco para manter o atual): ")
    novo_numero = input("Novo número (deixe em branco para manter o atual): ")
    novo_email = input("Novo email (deixe em branco para manter o atual): ")

    if novo_nome:
        contato["Nome"] = novo_nome
    if novo_numero:
        contato["Número"] = novo_numero
    if novo_email:
        contato["Email"] = novo_email

    print("Contato atualizado com sucesso!\n")

def deletar_contato(contatos, indice_contato):
    if indice_contato < 1 or indice_contato > len(contatos):
        print("Contato inválido!")
        return

    contato = contatos.pop(indice_contato - 1) # .pop função que remove um item de uma lista pelo seu indice
    print(f"Contato '{contato['Nome']}' deletado com sucesso!\n")

def marcar_favorito(contatos, indice_contato):
    if indice_contato < 1 or indice_contato > len(contatos):
        print("Contato inválido!")
        return

    contato = contatos[indice_contato - 1]
    contato["favorito"] = not contato["favorito"]  # alterna True/False
    status = "marcado como favorito" if contato["favorito"] else "removido dos favoritos"
    print(f"Contato '{contato['Nome']}' {status}.\n")

def ver_contatos_favoritos(contatos):
    print("\nLista de contatos favoritos:")
    favoritos = [c for c in contatos if c["favorito"]]  # filtra apenas os favoritos

    if not favoritos:
        print("Nenhum contato marcado como favorito.")
        return

    for indice, contato in enumerate(favoritos, start=1):
        print(f"{indice}. [☆] {contato['Nome']} - {contato['Número']} - {contato['Email']}")
    print()  # linha em branco no final


contatos = []
while True:
    print("\nAgenda de contactos")
    print("1. Adicionar contactos")
    print("2. Ver contactos")
    print("3. Editar contactos")
    print("4. Deletar contactos")
    print("5. Marca como favorito")
    print("6. Ver marcados como favorito")
    print("7. Sair")

    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        nome_contato = input("Digite o nome do contato que deseja adicionar: ")
        numero_contato = input("Digite o numero do contato que deseja adicionar: ")
        email_contato = input("Digite o email do contato que deseja adicionar: ")
        adicionar_contato(contatos, nome_contato, numero_contato)
    
    elif escolha == "2":
        ver_contatos(contatos)
    
    elif escolha == "3":
        ver_contatos(contatos)
        if contatos:
            try:
                indice = int(input("\nDigite o número do contato que deseja editar: "))
                editar_contatos(contatos, indice)
            except ValueError:
                print("Por favor, digite um número válido.")
    
    elif escolha == "4":
        ver_contatos(contatos)
        if contatos:
            try:
                indice_contato = int(input("Digite o número do contato que deseja deletar: "))
                deletar_contato(contatos, indice_contato)
            except ValueError:
                print("Por favor, digite um número válido.")

    elif escolha == "5":
        ver_contatos(contatos)
        if contatos:
            try:
                indice_contato = int(input("Digite o número do contato que deseja (des)favoritar: "))
                marcar_favorito(contatos, indice_contato)
            except ValueError:
                print("Por favor, digite um número válido.")

    elif escolha == "6":
        ver_contatos_favoritos(contatos)

    elif escolha == "7":
        break

print("Operação encerrada")

