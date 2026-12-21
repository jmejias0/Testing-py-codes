# This is a hashmap example for python, practicing again

cities_of_countries = {'Venezuela': ['Caracas', 'Maracaibo', 'Valencia'],
                       'Argentina': ['Buenos Aires', 'Cordoba', 'Rosario'],
                       'Peru': ['Lima', 'Cusco', 'Arequipa']}

print(cities_of_countries['Argentina'][2])

cities_of_countries['Colombia'] = ['Bogota', 'Medellin', 'Cali']

print(cities_of_countries['Colombia'][0])

# Agregar otra ciudad a Colombia
cities_of_countries['Colombia'].append('Cartagena')

print(cities_of_countries['Colombia'][3])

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