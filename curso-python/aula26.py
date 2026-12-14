# Formatação de strings com f-strings em Python

variavel = 'ABC'
print(f'{variavel}') 
print(f'{variavel: >10}')  # Alinha à direita com largura de 10
print(f'{variavel: <10}.')  # Alinha à esquerda com largura de 10
print(f'{variavel: ^10}.')  # Centraliza com largura de 10   

print(f'O hexidacimal de 1500 é {1500:08X}')  # Hexadecimal com largura de 8
