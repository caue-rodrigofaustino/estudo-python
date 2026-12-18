while True:
    tab = int(input("DIGITE O NUMERO DA TABUADA QUE DESEJA VER: "))
    if tab < 0:
        break
    num = 1
    while True:
        print(f"{tab} x {num} = {tab * num}")
        if num == 10:
            break
        num += 1
print("agradecemos pelo uso, ate mais!!")