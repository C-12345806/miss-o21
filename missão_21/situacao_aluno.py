nota = float(input("Digite a nota final do aluno: "))

if nota >= 6:
    print("Situação: Aprovado")
elif nota >= 4:
    print("Sitação: Recuperação")
else:
    print("Situação: Reprovado")