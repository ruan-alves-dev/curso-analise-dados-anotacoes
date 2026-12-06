movieList = ['Titanic', 'Avatar','Duna','Lagoa Azul']

for movie in movieList:
    print(movie)

for movie in movieList:
    if movie == 'Duna':
        break
    print(movie)

for movie in movieList:
    if movie == 'Duna':
        continue
    print(movie)

for movie in movieList:
    if movie == 'Duna':
        continue
    print(movie)    

movieName = input('Digite uma novo nome:\n')
movieNote=  int(input('Quantas avaliações:\n'))

total = 0
for i in range(movieNote):
    note = float(input('Digite ai: '))
    total += note

if movieNote > 0:
    avarege = total / note
else:
    avarege = 0

print(F'Nome:{movieName} Média: {avarege:.2f}')