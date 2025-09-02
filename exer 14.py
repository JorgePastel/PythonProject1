
try:
    operando1 = float(input("ENTRE COM O PRIMEIRO VALOR PARA CALCULO\n"))
    operando2 = float(input("ENTRE COM O SEGUNDO VALOR PARA CALCULO\n"))
    operador = input("ENTRE COM A OPERACAO DESEJA ('+' '-' '*' '/')\n")

    if operador =='+':
        resultado = operando1 + operando2
        print(f"\nO RESULTADO DA OPERACAO DESEJA E {resultado:.2f}")

    elif operador  == '-':
     resultado = operando1 - operando2
     print(f"\nO RESULTADO DA OPERACAO DESEJADA E {resultado:.2f}")

    elif operador == '*':
        resultado = operando1 * operando2
        print(f"\nO RESULTADO DA OPERACAO DESEJADA E {resultado:.2f}")

    elif operador =='/':
        if operando2 == 0:
            print("\nIMPOSSIVEL DIVISAO POR ZERO")
        else:
            resultado = operando1 / operando2
            print(f"\nO RESULTADO DA OPERACAO DESEJA E {resultado:.2f}")
    else:
        print("\nOPERADOR INVADO. USE '+', '-', '*' OU '/'.")

except ValueError:\
    print("\nVALOR INVALIDO! CERTIFIQUE-SE DE DIGITAR NÚMERO VÁLIDOS.")

except Exception as e:\
    print(f"\nOCORREU UM ERRO INESPERADO: {e}")
