NP1 = float(input("\nENTRE COM A NOTA DA PRIMEIRA PROVA\n"))
NP2 = float(input("\nENTRE COM A NOTA DA SEGUNDA PROVA\n"))

Media1 = (NP1 + NP2) / 2

if Media1 >= 7:
    print(f"\nALUNO ESTÁ APROVADO COM MÉDIA = {str(Media1)}")
else:
    print("\nALUNO NÃO ATINGIU MÉDIA PARA APROVAÇÃO DIRETA,ENTRE COM A NOTA DO EXAME")
    Exame = float(input())

    Media2 = (Media1 + Exame) / 2


    if Media2 >= 5:
        print(f"\nALUNO ESTÁ APROVADO COM MÉDIA = {str(Media2)}")
    else:
        print(f"\nALUNO ESTÁ REPROVADO COM MÉDIA = {str(Media2)}")