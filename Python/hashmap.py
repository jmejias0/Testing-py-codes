# This is a hashmap example for python, practicing again

cities_of_countries = {'Venezuela': ['Caracas', 'Maracaibo', 'Valencia'],
                       'Argentina': ['Buenos Aires', 'Cordoba', 'Rosario'],
                       'Peru': ['Lima', 'Cusco', 'Arequipa']}

# Imprimir ciudad de la tercera ciudad de Argentina
print(cities_of_countries['Argentina'][2])

# Crear un nuevo key (Colombia), y definir values (ciudades)
cities_of_countries['Colombia'] = ['Bogota', 'Medellin', 'Cali']

# Imprimir primera ciudad de Colombia
print(cities_of_countries['Colombia'][0])

# Agregar otra ciudad a Colombia
cities_of_countries['Colombia'].append('Cartagena')

print(cities_of_countries['Colombia'][3])

# Cambiar ciudad en Venezuela, cambiar Valencia a Maracay
cities_of_countries['Venezuela'][2] = 'Maracay'
print(cities_of_countries['Venezuela'][2])

# Verificar si existe Colombia en el hashmap, sin imprimir las ciudades
if 'Colombia' in cities_of_countries:
    print("Colombia existe")
else:
    print("Colombia no existe")

if "Panama" in cities_of_countries:
    print("Panama existe")
else:
    print("Panama no existe")

# Verificar si la ciudad existe en el key correspondiente
if 'Caracas' in cities_of_countries['Venezuela']:
    print("Caracas existe")
else:
    print("Caracas no existe")

# Delete value (Maracaibo) from key (Venezuela)
cities_of_countries['Venezuela'].remove('Maracaibo')    
print(cities_of_countries['Venezuela'])

# Delete key (Peru)
del cities_of_countries['Peru']
print(cities_of_countries)

# Only print countries names in the hashmap, key is not a reserved word
for key in cities_of_countries:
    print(key)

# Print countries and their cities
for key in cities_of_countries:
    print(key,cities_of_countries[key])

# Print a list, each country with its cities
for key in cities_of_countries:
    print(key)
    for city in cities_of_countries[key]:
        print(" ", city)