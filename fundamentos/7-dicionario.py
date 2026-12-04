filmException ={
    'nome':'Avatar',
    'yearRealese':'2012',
    'imdRating':'10',
    'genre': ['action', 'romance', 'funny']
}

print(filmException.get('nome'))
print(filmException['genre'])
print(filmException.keys())
print(filmException.values())

filmException[diretor] = 'Ruan'

filmException.update({'name: Avatar 2'})