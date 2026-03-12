def remove_odds(lst):
    return [x for x in lst if x % 2 == 0]

original = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
filtered = remove_odds(original)

print("Original list:", original)
print("Filtered list:", filtered)