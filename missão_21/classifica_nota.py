nota = float(input("Digite a nota final do aluno: " ))

if nota < 0 or nota > 10:
    print("Nota inválida.")
elif nota >= 8:
    print("Ótimo")
elif nota >= 6:
    print("Bom.")
elif nota >= 4:
    print("Regular")
else:
    print("Insuficiente")