A = int(input("Digite um número: "))
B = int(input("Digite um número: "))
C = int(input("Digite um número: "))

if A>B:
    A, B = B, A
    if B>C:
        B, C = C, B
        if A>B:
            A,B = B,A
print(A, B, C)
