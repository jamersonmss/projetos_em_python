# Operador lógico "not"
# Usado para inverter o valor lógico de uma expressão

senha = input('Digite a senha: ')

if not senha:  # Se a senha for vazia (False), entra no bloco
    print('Senha não informada.')
elif senha != '123456':  # Se a senha for diferente da permitida, entra no bloco
    print('Senha incorreta.')