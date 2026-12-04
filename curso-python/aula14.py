# Formatação de strings com o método format()

# Exemplo 1: Substituição de valores em uma string
nome = "João"
idade = 30
mensagem = "Meu nome é {} e eu tenho {} anos.".format(nome, idade)
print(mensagem)

# Exemplo 2: Substituição de valores com índices
texto = "Meu nome é {0} e eu tenho {1} anos.".format(nome, idade)
print(texto)    

# Exemplo 3: Substituição de valores com nomes
mensagem2 = "Eu tenho {idade} anos e meu nome é {nome}.".format(nome=nome, idade=idade)
print(mensagem2)

# Exemplo 4: Formatação de números
preco = 49.99
mensagem3 = "O preço do produto é R$ {:.2f}.".format(preco)
print(mensagem3)