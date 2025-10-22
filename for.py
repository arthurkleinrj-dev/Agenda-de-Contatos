# Estrura que permite reptir uma linha de codigo enquanto for verdadeira (for, while)
print("for utilizando lista")
lista = [1, 2, 3, 4, 5]
for elemento in lista:
    print(elemento)

print("")

print("for utilizando tupla")
tupla = (1, 2, 3, 4, 5)
for elemento in tupla:
    print(elemento)

print("")
pessoa = {"nome": "João", "idade" : 30, "cidade": "São Paulo"}
print("for utilizando dicionario - chaves")
for chave in pessoa.keys():
    print(chave)
print("")
print("for utilizando dicionario - valores")
for valor in pessoa.values():
    print(valor)

print("for utilizando dicionario - itens")
for chave, valor in pessoa.items() :
    #print(chave, ":", valor)
    #ou
    print(f"{chave} : {valor}")

# range(): intervalo numérico
# [0,1,2,3,4,5,6,7,8,9]
# sempre ira mostra o numero final -1 por exemplo ser dor 10 ira mostra até o número 9
print("\nUtilizando a função range()")
print(list(range(0,10)))
for numero in range(5): #ou range(0,5)
    print("Numero:", numero)

print("\nUtilizando a função range() com len()")
lista = [1, 2, 3, 4, 5]
print(lista)
for indice in range(0, len(lista)) :# = range(0,5)
    #print("Indice:", indice)
    #print("Elemento:", lista[indice])
    if indice == 3:
        lista[indice] = 5
    else:
        lista[indice] = 0
print(lista)

# enumerate()
lista_enumerate = ["a", "b", "c"]
for indice, valor in enumerate(lista_enumerate):
    print(f"{indice}: {valor}")
    if indice == 1:
        print("Indice 1")