# Precedência de operadores
# A ordem de precedência dos operadores determina a ordem em que as operações são realizadas em uma expressão. Operadores com maior precedência são avaliados antes de operadores com menor precedência. Quando operadores têm a mesma precedência, a avaliação é feita da esquerda para a direita.

conta_1 = (1 + 1) ** (5 + 5) # 2 ** 10 = 1024
conta_2 = 1 + 1 ** 5 + 5 # 1 + (1 ** 5) + 5 = 7
conta_3 = (1 + int(0.5 + 0.5)) ** 5 + 5 # (1 + 1) ** 5 + 5 = 37
print(conta_1)
print(conta_2)
print(conta_3)