group_tot = 0
group_h = 0
group_m_vinte = 0
escolh = "aleatorio"

while True:
                nom = str(input("DIGITE O PRIMEIRO NOME DA PESSOA: "))
                idad = int(input("DIGITE A IDADE DA PESSOA: "))
                sex = str(input("DIGITE O M PARA MASCULINO E F PARA FEIMININO: "))

                if idad > 18:
                    group_tot += 1
                if sex == "m":
                    group_h +=1
                if sex == "f":
                    if idad > 20:
                        group_m_vinte += 1
                while escolh != "s" and str:
                        escolh = str(input(" voce deseja continuar cadastrando? N ou S: "))
                if escolh == "n":
                    break

print(f"o numero total de pessoas com 18 anos e {group_tot}")
print(f"o numero total de homens é de {group_h}")
print(f"o numero do grupo de mulheres com menos de 20 anos é de {group_m_vinte}")