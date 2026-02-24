print("=== SISTEMA DE PAGAMENTO ===")

# Lendo o valor da compra
valor = float(input("Digite o valor da compra: R$ "))

# Menu de opções
print("\nEscolha a forma de pagamento:")
print("1 - Pix (5% de desconto)")
print("2 - Crédito (sem desconto)")
print("3 - Débito (3% de desconto)")

opcao = int(input("Digite a opção desejada: "))

# Processamento
if opcao == 1:
    desconto = valor * 0.05
    valor_final = valor - desconto
    print(f"\nPagamento via Pix.")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Valor final: R$ {valor_final:.2f}")

elif opcao == 2:
    valor_final = valor
    print("\nPagamento via Crédito.")
    print(f"Valor final: R$ {valor_final:.2f}")

elif opcao == 3:
    desconto = valor * 0.03
    valor_final = valor - desconto
    print(f"\nPagamento via Débito.")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Valor final: R$ {valor_final:.2f}")

else:
    print("\nForma de pagamento inválida.")