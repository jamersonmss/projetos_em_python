# Interpolação de string com % em Python

# Exemplo 1: Interpolação de string com %s
# x e X - Hexadecimal (ABCDEF0123456789)

nome = 'João'
preco = 100.50
variavel = '%s, o preço total foi de R$%.2f' % (nome, preco)
print(variavel)

print('O hexidacimal de %d é %08X' % (15, 15))