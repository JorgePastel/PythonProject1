try:

    nome = input("Digite seu nome:")
    peso = float(input("Digite seu peso em kg:"))
    altura = float(input("Digite sua altura em metros:"))

    if peso <= 0 or altura <=0:
        print("Peso e altura dee ser valoes positivos.")
    else:
        imc = peso / (altura ** 2)

        print(f"\n{nome}, seu IMC é: {imc:.2f}")

        if imc < 18.5:
            print("Classificação: Abaixo do peso")
        elif imc <25:
            print("Classificaçãi: Peso normal")
        elif imc < 30:
            print("Classificação:Sobrepeso")
        elif imc < 35:
            print("Classificação Obesidade grau I")
        elif imc < 40:
            print("Classificação: Obeidade grau II")
        else:
            print("Classificação: Obesidade grau III")

except ValueError:
    print("Erro: Digite valores numéricos válidos para peso e altura")