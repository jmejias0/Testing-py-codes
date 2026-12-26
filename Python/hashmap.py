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

# Print each country with it number of cities
for country, city in cities_of_countries.items():
    print(f"{country}: {len(city)}")

# Count total cities
total = 0
for cities in cities_of_countries.values():
    total += len(cities)
print(f"Total cities: {total}")

# Find and print the country wirh most cities
max_cities = 0
max_country = "" 
for country, cities in cities_of_countries.items():
    if len(cities) > max_cities:
        max_cities = len(cities)
        max_country = country
print(max_country, max_cities)


# Practice: print number with counts
nums = [1,1,1,1,2,3]
repeated_nums = {}
for n in nums:
    if n in repeated_nums:
        repeated_nums[n] += 1
    else:
        repeated_nums[n] = 1
print(repeated_nums)

for key, value in repeated_nums.items():
    if value > 1:
        print(key)