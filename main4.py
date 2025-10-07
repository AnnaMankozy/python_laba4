def swap_even_odd():
    A = list(map(int, input("Введіть список чисел через пробіл: ").split()))
    print("Початковий список:", A)

    for i in range(0, len(A)-1, 2):
        A[i], A[i+1] = A[i+1], A[i]

    print("Список після перестановки:", A)
    return A

swap_even_odd()