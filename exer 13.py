import math

a = float(input("Digite valores para a:\n"))
b = float(input("Digite valores para b:\n"))
c = float(input("Digite valores para c:\n"))

if a > 0:

    delta = (b ** 2) - (4 * a * c)

    if delta >=0:
        x1 = (-b + math.sqrt(delta)) / (2 * a )
        x2 = (-b - math.sqrt(delta)) / (2 * a)

        print(f"X1 = {x1:.2f}")
        print(f"X2 = {x2:.2f}")

    else:
        print("Não existem raízes reais")

else:
    print("Os valores informados não correspondem a uma equação de segundo grau!")