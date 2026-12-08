# Operador lógico "and" (e)
# Retorna True se ambos os operandos forem True, caso contrário retorna False

entrada = input('[E]ntrar ou [S]air: ')
senha_digita = input('Digite a senha: ')

senha_permitida = '123456'

# if condição
# if executado quando a expressão for verdadeira

if entrada == 'E' and senha_digita == senha_permitida:
     print('Você entrou no sistema.')
else:
     print('Você saiu do sistema.')


# Avaliação de curto-circuito
# print(True and False and True)
# print(True and 0 and True)


 