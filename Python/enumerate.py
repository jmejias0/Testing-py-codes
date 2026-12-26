# List of fruits
frutas = ["apple", "banana", "orange"]

# Enumerate through the list of fruits and print each with its index starting from 0
for indice, fruta in enumerate(frutas):
    print(f"{indice}: {fruta}")

numbers = [1, 2, 3, 4, 5]
target = 9
targeted = {}

# Find two numbers in the list that add up to the target
for key, value in enumerate(numbers):
    remaining = target - value
    if remaining in targeted:
        targeted[remaining]
        return [targeted[remaining], key]

    
    targeted[value] = key