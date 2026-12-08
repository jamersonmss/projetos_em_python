# Operador lógico "or"
# 0 0.0 '' False
 
# entrada = input('[E]ntrar ou [S]air: ')
# senha_digita = input('Digite a senha: ')

# senha_permitida = '123456'

# if (entrada == 'E' or entrada == 'e') and senha_digita == senha_permitida:
#     print('Você entrou no sistema.')
# else:
#     print('Você saiu do sistema.')


senha = input('Digite a senha: ') or 'Sem senha'  # Retorna o primeiro valor verdadeiro encontrado  
print(senha)  # Retorna o primeiro valor verdadeiro encontrado