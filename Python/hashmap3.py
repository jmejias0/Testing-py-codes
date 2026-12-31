#   list of random numbers
numbers = [8, 3, 10, 2, 6]

# Exercise 1
# sort the numbers in ascending order
print("Print list in ascending order")
print(sorted(numbers))
print("\n")

# Exercise 2
print("Print list in descensding order")
print(sorted(numbers, reverse = True))

# Exercise 3
print(numbers[0:3])

# Exercise 4
numbers_list = [12, 3, 8, 20, 5, 17]
k = 3
sorted_list = sorted(numbers_list, reverse = True)
print(sorted_list[0:k])
print("\n")

# Exercise 5
students = { "Jose": 95, "Daniel": 85, "Maria": 100, "Carlos": 90}

# Print list of keys
print(list(students.keys()))

# Print list of values
print(list(students.values()))

# Print list of key-value pairs
print(list(students.items()))

# Exercise 6 - Tuples
print("\n")
gym = ("Maria", 100)
print(gym[0])
print(gym[1])
print("\n")

# Exercise 7
gym_2 = [("Jose", 95), ("Daniel", 85), ("Maria", 100)]
for name, number in gym_2:
    print(number)

# Exercise 8
print("\n")
gym_3 = { "Jose": 95, "Daniel": 85, "Maria": 100, "Carlos": 90 }
new_list = []
for name in gym_3:
    if gym_3[name] >= 90:
        new_list.append(name)
print(new_list)
print("\n")

# Exercise 9
products = { "Laptop": 900, "Mouse": 25, "Keyboard": 75, "Monitor": 300 }
print(list(products.items()))
sorted_products = sorted(products.items(), key = lambda products:products[1], reverse = True)
print(sorted_products)
print("\n")

# Exercise 10
products_stored = { "Laptop": 900, "Mouse": 25, "Keyboard": 75, "Monitor": 300}
new_sort = []
k = 2
sorted_products_stored = sorted(products_stored.items(), key = lambda products_stored:products_stored[1], reverse = True)
for product_name in sorted_products_stored[0:k]:
        new_sort.append(product_name[0])
print(new_sort)




        




