import random
vit = 0
derrot = 0

print(" VAMOS JOGAR PAR OU IMPAR ")

while True:
    if derrot > 0:
      break
    while True:
         escolha = int(input("escolha par[1] e impar[2]: "))
         jog = int(input("digite um numero(1 a 10): "))
         bot = random.randint(1, 10)
         tot = (jog + bot)
         if tot %2 == 0:
          val = "PAR"
         else:
          val = "IMPAR"
         print(f" o jogador jogou {jog} e o bot {bot} deu {val}")

         if escolha == 1:
           if tot %2 == 0:
            vit += 1
           else:
            print("infelizmente voce perdeu")
            derrot += 1

         if escolha == 2:
           if tot %2 != 0:
            vit += 1
           else:
            derrot += 1
            print("infelizmente voce perdeu")

         if derrot > 0:
           break
print(f"o total de vitorias consecutivas foi de {vit}")

  





