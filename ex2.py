print(" [a]converta b minúsculo para maiúscula ")
print(" [b]converta a minúscula para maiúsciula  ")
print(" [c]escolha para cancelar ")
print("-----------------------------------------")

a_ou_b = input("ecolha uma das opções acima ")

match a_ou_b: 
    case "a": 
        print("você converteu a para A")
    case  "b": 
        print("você converteu a para A")
    case "c" : 
        print("número inválido !!!!")

