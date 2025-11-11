print("[1] Soma")
print("[2] Subtração")
print("[3] Divisão")
print("[4] Multiplicação")

algoritmo = int(input("Escolha uma das opções acima : "))
n1 = int(input("primeiro número : "))
n2 = int(input("segundo número"))

match algoritmo :
    case 1 :
        operacao = n1 + n2
        print(":", operacao)
    case 2 :
        operacao = n1 - n2
        print(":", operacao)
    case 3 : 
        operacao = n1 / n2
        print(":", operacao)
    case 4 : 
        operacao = n1 * n2
        print(":", operacao)