# Exercícios de match
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
num = int(input("Digite um número de 1 a 4: "))

M = (n1+n2)/2

if n1 > n2:
    maior =n1
    menor = n2
else:
    maior = n2
    menor = n1

D = maior-menor

P = n1*n2

Div = n1/n2

match num:
    case 1:

        print(f"A média entre os dois números é de {M}")
    case 2:
        print(f"O resultado da diferença é de {D}")
    case 3:
        print(f"O resultado do produto é de {P}")
    case 4: 
        print(f"O resultado da divisão é de {Div}")







