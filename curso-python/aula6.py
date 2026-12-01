# Conversão de tipos, coerção e casting

print(int('1'), type(int('1')))
print(int('1') + 1)  # Converte a string '1' para inteiro e soma com 1
print(float('1.0') + 1)  # Converte a string '1.0' para float e soma com 1
print(str(1) + '1')  # Converte o inteiro 1 para string e concatena com '1'
print(bool(1), bool(0))  # Converte o inteiro 1 para True e 0 para False
print(bool(''), bool(' '))  # Converte a string vazia para False e a string com espaço para True
