cont = 0
num = 0
tot = 0

while True:
    num = int(input("digite um numero(digite 999 para tudo): "))
    if num == 999:
        break
    tot +=  num
    cont += 1
print(f" foram {cont} numeros digitados e a soma foi {tot}")