# nome = input("Digite o nome do filme:\n")
# ano = int(input('Digite o ano do filme;\n'))
# nota = float(input('Digite a nota:\n'))

# if nota > 5 and ano > 2015:
#     print(f'{nome} bão dms!')
# else:
#     print(f'{nome} ainda não é bão!')

num1 = float(input('DIGITE O PRIMEIRO NÚMERO: '))
num2 = float(input('DIGITE O PRIMEIRO NÚMERO:'))
operation = input('DIGITE A OPERÇÃO A SER REALIZADA: ')

if operation == '+':
    result = num1 + num2
elif operation == '-':
    result = num1 - num2
elif operation == '*':
    result = num1 * num2
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
    else:
            print('Erro divisão por 0')
            result = 0
else:
    print('Operação Inválida')
print(f'Resultado da operação é: {result:.2}')