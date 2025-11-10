n = int(input("n = "))
print(f"Введіть {n} елементів масив:")
arr = [int(input()) for _ in range(n)]
print("Початковий масив: ", arr)
min_element=min(arr)
print("Мінімальне число:",min_element)