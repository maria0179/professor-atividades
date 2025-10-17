soma = 0

for i in range(1, 6):
    numero = float(input(f"Digite o {i}º número: "))
    soma += numero

media = soma / 5

print(f"\nA soma dos números é: {soma}")
print(f"A média dos números é: {media}")

