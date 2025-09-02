nome = input("Digite o nome do atleta:")

try:

    idade = int(input("Digite a idade d atleta"))

    if idade < 0:
        print("Idade inválidade. Por favor, insira um número positivo.")

    else:
        if idade < 5:
            categoria = "não pode competir"
        elif idade <=7:
            categoria = "Infatil A"
        elif idade <=10:
            categoria= "Infatil B"
        elif idade <=13:
            categoria = "Juvenil A"
        elif idade <=17:
            categoria = "Juvenil B"
        else:
            categoria ="Adulto"

        print(f"\nAtleta {nome}, {idade} anos, está na categoria {categoria}.")

except ValueError:
    print("Entrada inválida. Certifique-se de digitar apenas números para a idade ")