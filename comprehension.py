lst = [5, 8, 20, 3, 30, 14]
lst2 = [num for num in lst if num > 10]
print("Values greater than 10:", lst2)
dct = {"book": 40, "notebook": 25, "marker": 15, "bag": 60}
dct = {key: value + 5 for key, value in dct.items()}
print("Updated dictionary:", dct)