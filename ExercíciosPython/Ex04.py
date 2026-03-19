P = int(input("Digite um número entre 1 a 3: "))
S = float(input("Digite seu salário:" ))
if P == 1: 
    N_Sal = (S * 0.10) + S
    print(f"Seu novo salário é de R${N_Sal}")
    if P == 3:
        N_Sal = (S * 0.20) + S
        print(f"Seu novo salário é de R${N_Sal}")
else:
    N_Sal = (S * 0.15) + S
    print(f"Seu novo salário é de R${N_Sal}")
