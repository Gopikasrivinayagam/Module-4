data = {'banana': 'yellow', 'apple': 'red', 'grape': 'purple', 'cherry': 'crimson'}
print("Original Dictionary:", data)

sorted_by_keys = dict(sorted(data.items()))
print("Sorted by Keys:", sorted_by_keys)

sorted_by_values = dict(sorted(data.items(), key=lambda item: item[1]))
print("Sorted by Values:", sorted_by_values)
