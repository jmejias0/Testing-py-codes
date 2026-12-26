word = "python"
sorted_word = sorted(word)
print(word)
print(sorted_word)
print(type(word))
print(type(sorted_word))
print("\n")

Country_list = ["Argentina", "Brazil", "Chile"]
countries_together = "-".join(Country_list)
print(Country_list)
print(countries_together)
print(type(Country_list))
print(type(countries_together))
print("\n")

word2 = "programming"
sorted_word2 = sorted(word2)
print(word2)
print(type(word2))
print(sorted_word2)
print("".join(sorted_word2))
print(type(sorted_word2))
print("\n")

new_word = "listen"
sorted_new_word = "".join(sorted(new_word))
print(sorted_new_word)
print(type(new_word))
print("\n")

word100 = "listen"
word200 = "silent"

word100_sorted = "".join(sorted(word100))
word200_sorted = "".join(sorted(word200))

if word100_sorted == word200_sorted:
    print("The words are anagrams.")
else:
    print("The words are not anagrams.")
print("\n")

# This is not part of the anagram but cheking how to group elements of a list
fruits = ["apple", "banana", "avocado", "blueberry", "cherry"]
# Sort the list by the first letter of each fruit using a hash map
fruit_map = {}
for fruit in fruits:
    first_letter = fruit[0]
    if first_letter in fruit_map:
        fruit_map[first_letter].append(fruit)
    else:
        fruit_map[first_letter] = [fruit]

print(list(fruit_map.values()))
print("\n")

# Group words by their lenght
words = ["cat", "dog", "apple", "hi", "banana", "car", "ok"]
word_map = {}

for word in words:
    length = len(word)
    if length in word_map:
        word_map[length].append(word)
    else:
        word_map[length] = [word]
print(list(word_map.values()))
print("\n")

# Practice

strs = ["act","pots","tops","cat","stop","hat"]
anagram = {}

for word_str in strs:
    new_word = "".join(sorted(word_str))
    if new_word in anagram:
        anagram[new_word].append(word_str)
    else:
        anagram[new_word] = [word_str]

print(list(anagram.values()))