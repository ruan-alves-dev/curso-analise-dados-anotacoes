n = int(input('Digite a quantidade de produtos:\n'))
produtos =[]
total = 0
for i in range(n):
    nome = input('nome:\n')
    valor = float(input('valor:\n'))
    produtos.append((nome, valor))

for nome, valor in produtos:
    print(f'Nome: {nome} - Valor: {valor:.2f}')