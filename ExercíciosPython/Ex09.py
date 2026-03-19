n = int(input("Digite quantos números deseja: "))
soma_pares = 0
contador_impares = 0

for i in range(n):
    num = int(input(f"Digite um número {i+1}º número: "))
    if num % 2 == 0:
        soma_pares += num
    else:
        contador_impares += 1
print("\n Resultado: ")
print(f"\n Soma dos números pares {soma_pares}")
print(f"\n Contador de ímpares {contador_impares}")

