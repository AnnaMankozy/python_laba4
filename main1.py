n = int(input("n = "))

print(f"Введи {n} елементів масиву:")

arr = [int(input()) for _ in range(n)]

print("Масив: ", arr)

pos_els = [i for i in arr if i > 0]

if pos_els:
    min_pos = min(pos_els)
    print("Мінімальний додатний елемент:", min_pos)
else:
    print("У масиві немає додатних елементів")