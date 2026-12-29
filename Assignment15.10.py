numbers = [10, 15, 20, 25, 30, 35]

result = len(list(filter(lambda x: x % 2 == 0, numbers)))

print(result)