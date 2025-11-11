viagem = 200
alojamento = 700
alimentação = 100
museus = 500
print(" [1] Viagem a Paris ")
print("[2] Viagem a Paris/Alojamento  ")
print("[3] Viagem a Paris/Alojamento/Alimentação ")
print("[4] Viagem a Paris/Alojamento/Museus ")
print("[5] cancelar")

viagem = int(input("escolha uma das opções acima :"))


match viagem: 
    case 1 : 
        total = viagem
    case 2: 
        total =viagem + alojamento
    case 3 :
        total = viagem + alojamento + alimentação
    case 4 : 
        total = viagem + alojamento + alimentação + museus
    case 5 :
        print("opção inválida !")

print("Na sua viagem vai gastar" , total)
   


