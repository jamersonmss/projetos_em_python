# Operadores in e not in
# in: verifica se um elemento está contido em uma sequência
# not in: verifica se um elemento não está contido em uma sequência 

# nome = 'Python'
# print(nome [2]) # imprime 't'
# print(nome [-3]) # imprime 'h'

# print('hon' in nome) # imprime True
# print('z' in nome) # imprime False
# print(10 * '-') # imprime '----------'
# print('hon' not in nome) # imprime False
# print('z' not in nome) # imprime True

nome = input('Digite seu nome: ')
encontrar = input('Digite uma letra para encontrar: ')
if encontrar in nome:
    print(f'A letra {encontrar} está contida no nome {nome}.')
else:
    print(f'A letra {encontrar} não está contida no nome {nome}.')  


