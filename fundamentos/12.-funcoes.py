def welcome():
    print('Bem-vinde!')


def calculate():
    num = int(input("Digite o quantas avalições desejar fazer:\n"))
    total = 0 
    for i in range(num):
        note = float(input('Digite a nota para o filme:\n'))
    total += note

    if num > 0:
        avg = total / note
    else:
        avg = 0
    return avg

print(f'A media é {calculate():.2f}')

def create_movie():
    name = input("Digite o nome do Filme:\n " )
    yearLunch = int(input("Digite o lançamento do Filme:\n " ))
    noteMovie = float(input("Digite a nota do Filme:\n " ))

create_movie()


def full_name(first_name, last_name):
    print(f'Nome é {first_name}  {last_name}')

full_name('Ruan', 'Alves')

def adress(country="Brazil"):
    print(f'{country}')

adress()
adress('Portugal')