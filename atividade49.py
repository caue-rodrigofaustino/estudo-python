valor = int(input("digite o valor a ser sacado: R$"))
tot = valor
not50 = not20 = not10 = not1 = 0

while tot >= 50:
    valor -= 50
    tot = valor
    not50 += 1

while tot >= 20:
    valor -= 20
    tot = valor
    not20 += 1

while tot >= 10:
    valor -= 10
    tot = valor
    not10 += 1

while tot >= 1:
    valor -= 1
    tot = valor
    not1 += 1

print(f"{not50} notas de 50")
print(f"{not20} notas de 20")
print(f"{not10} notas de 10")
print(f"{not1} notas de 1")
    