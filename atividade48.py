group_total = 0
group_mil = 0
produto_barato = "b"
valor_atual = 0
cont = 0
escolh = " "

while escolh != "n":
    nome = str(input("DIGITE O NOME DO PRODUTO: "))
    valor = float(input("DIGITE O VALOR DO PRODUTO: R$"))
    if cont < 1:
        valor_atual =  valor
        produto_barato = nome

    group_total += valor
    if valor > 1000:
        group_mil += 1

    if valor < valor_atual:
        produto_barato = nome
    cont += 1

    while escolh not in "sn":
        escolh = input("DESEJA CONTINUAR?[S/N]: ")  


print(f"o valor total gasto e de {group_total}")
print(f"existe {group_mil} produtos no carrinho de compras com preço acima de mil")
print(f"o produto com menor valor é {produto_barato} custando R${produto_barato}")