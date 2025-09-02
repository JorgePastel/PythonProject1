from  datetime import  datetime

try:
    nome = input("Digite seu nome")

    ano_nascimeto = int(input("Digite seu ano de nascimento(ex:2005):"))

    ano_atual = datetime.now().year

    idade = ano_atual - ano_nascimeto
    print(f"\nOlá, {nome}! Você tem {idade} anos.")

    if idade < 18:
        faixa = "Menor de idade"
    elif idade <65:
        faixa = "Adulto"
    else:
        faixa = "Idoso"


    if idade <16:
        voto= "Não permitido"
    elif 16 <= idade < 18 or idade > 70:
        voto = "Opcional"
    else:
        voto = "Obrigatório"
    print(f"Sitação do voto:{voto}")

except ValueError:
    print("Entrada inválida. Por favor, digite um número inteiro para o ano de nascimento")