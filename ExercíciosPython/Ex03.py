A = int(input("Digite um número: "))
B = int(input("Digite um número: "))
C = int(input("Digite um número: "))

if A<=B and A<=C: 
    menor = A
    if B<=C:
         meio = B
         maior = C
    else:
        meio = C
        maior = B
elif B<=A and B<=C:
    menor = B
    if A<=C:
        meio = A
        maior = C
    else: 
        meio = C
        maior = A
else: 
    menor = C
    if A <=B:
        meio = A
        maior = B
    else:
        meio = B
        maior = A
print(menor, meio, maior)

