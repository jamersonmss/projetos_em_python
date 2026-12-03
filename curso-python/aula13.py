# Introdução às f-strings

nome = 'Jamerson'
altura = 1.67
peso = 80
imc = peso / (altura ** 2)  

linha_1 = f'{nome} tem {altura} metros de altura,'
linha_2 = f'pesa {peso} quilos e seu IMC é de {imc:.2f}'

print(linha_1)
print(linha_2)