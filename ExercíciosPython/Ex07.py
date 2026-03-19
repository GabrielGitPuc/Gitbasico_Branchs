codigo = int(input("Digite um código de 1 a 15: "))
match codigo:
    case 1:
        print("\n\t Alimento não-perecível")
    case 2|3|4:
        print("\n\t Alimento perecível")    
    case 5|6:
        print("\n\t Vestuário")
    case 7:
        print("\n\t Higiene Pessoal")
    case 8|9|10|11|12|13|14|15: 
        print("\n\t Limpeza e Utensílios Domésticos")
    case _:
        print("\n\t Código Inválido")

    