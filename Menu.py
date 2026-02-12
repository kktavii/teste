print("===== MENU =====")
print("1 - Adicionar número")
print("2 - Remover número")
print("3 - Ver lista")
print("4 - Estatísticas")
print("5 - Ordenar lista")
print("6 - Sair")

lista = []

while True: 

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        try: 
            numero = int(input("Digite um número para adicionar: "))
            lista.append(numero)
            print(f"Número {numero} adicionado à lista.")
        except:
            print("Valor invalido, só digite numeros!")
    elif opcao == "2":
        try: 
            numeroRemover = int(input("Digite um numero para remover: "))
            lista.remove(numeroRemover)
            print ("Numero removido")
        except:
            print ("Valor invalido, só digite numeros!")

    elif opcao == "3":
        if len(lista) == 0:
            print("Não há nenhum número na lista")
        else:
            print("Esses são os numeros na lista") 
            print (lista)

    elif opcao == "4":        
        Soma = (sum(lista))
        Maximo = (max(lista))
        Minimo = (min(lista))
        print (f"Soma = {Soma}")
        print (f"Minimo = {Minimo}")
        print (f"Maximo = {Maximo}")

    elif opcao == "5":
        if len() == 0:
            print("Nenhum numero registrado ainda!")        
        else:
            lista.sort()
            print("Lista ordenada")
            print(lista)
    elif opcao == "6":
        print("encerrando programa...")
        break
        print("Programa encerrado")




