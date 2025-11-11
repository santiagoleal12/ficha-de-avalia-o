print(" [1] para número 1 ")
print("[2]  para número 2 ")
print("[3] para número 3 ")
print("[4] para número 4 ")
print("[5] para número 5")


numero = int(input("escolha uma das opções acima :"))

if numero == 1:
    print("Você escolheu o número 1")
elif numero == 2:
    print("Você escolheu o número 2")
elif numero == 3:
    print("Você escolheu o número 3")
elif numero == 4:
    print("Você escolheu o número 4")
elif numero == 5:
    print("Você escolheu o número 5")
else:
    print("Opção inválida!")
    numero = 0