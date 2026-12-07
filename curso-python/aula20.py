# Exercício de programação com if e comparações - Aula 20

primeiro_valor = int(input('Digite o primeiro valor: '))
segundo_valor = int(input('Digite o segundo valor: '))

if primeiro_valor > segundo_valor:
    print(
        f'{primeiro_valor=} é maior que o {segundo_valor=}.')
elif primeiro_valor < segundo_valor:
    print(
        f'{segundo_valor=} é maior que o {primeiro_valor=}.')
else:
    print(
        f'Os dois valores são iguais: {primeiro_valor} = {segundo_valor}.')   

