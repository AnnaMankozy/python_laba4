n = 7
a = [[(j + 1) % 2 for i in range(n)] for j in range(n)]

for row in a:
    print(*row)