name = input("Digite o nome do Filme:\n " )
yearLunch = int(input("Digite o lançamento do Filme:\n " ))
noteMovie = float(input("Digite a nota do Filme:\n " ))

print('Dados do FIlmes')
print('=============')
print('Nome do filme:', name)
print('Ano do filme:', yearLunch)
print('Nota do filme',noteMovie) 


print(f'Nome do filme: {name}\n'
      f'Ano de lançamento: {yearLunch}\n'
      f'Nota do filme: {noteMovie}')

print(type(name))
print(type(yearLunch))
print(type(noteMovie))