def calcular_reajuste(salario_atual):
    aumento = salario_atual * 0.15
    novo_salario = salario_atual + aumento
    return aumento, novo_salario

salario = float(input("Digite o salário atual: R$ "))
valor_aumento, salario_final = calcular_reajuste(salario)

print(f"\nAumento (15%): R$ {valor_aumento:.2f}")
print(f"Novo salário: R$ {salario_final:.2f}")

