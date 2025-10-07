def replace_even():

    A = list(map(int, input("Введіть список чисел через пробіл: ").split()))

    value = int(input("Введіть число для вставки на парні позиції: "))

    for i in range(len(A)):
        if i % 2 == 0:
            A[i] = value

    print("Модифікований список:", A)
    return A

replace_even()