movieName = 'top Gun'
movieName2 = 'top Gun'

# Case Sensitive

movieDescription = """
    O filme é muito bom,
    explora coisas top
    
"""

line = "="
print(line*50)
print(movieDescription)

print('top' in movieDescription)

#string[inicio:fim]
print(movieName[:6])
print(movieName[-1:])
print(movieName[2:])
print(movieName[::2])
print(movieName[1::2])
print(movieName[::-1])
print(movieName.upper())
print(movieName.lower())
print(movieName.capitalize())
print(movieName.title())
print(movieName.center(10, '-'))
print(movieName.find('u'))
print(movieName.replace('Top', 'matrix'))
print(movieName.split('Top', 'matrix'))

