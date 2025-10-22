# while é utilizado para repetir uma linha enquanto for verdadeira

print("Exemplo while")
contador = 0

#while contador < 5 :
    #print("Contagem: ", contador)
    #contador += 1  # igual a contador = contador + 1

while True :
    print("Contagem: ", contador)
    contador += 1  # igual a contador = contador + 1
    if contador == 4:
        break

print("Programa finalizado")
