print("Exemplo de importação de modulo padrão:")
# import math # importa o modulo todo
from math import sqrt # importa algo especifico do modulo

raiz_quadrada = sqrt(25)
print(f"Raiz quadrada de 25 é {raiz_quadrada}")

print("\nExmplo de criação e utilização de um modulo personalizado")
#import meumodulo
# ou 
from meumodulo import saudacao, dobro

mensagem = saudacao("Gabriel")
resultado_dobro = dobro(5)
print(mensagem)
print(f"Resulta do dobro de 5 é {resultado_dobro}")
