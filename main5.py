def search():
    A = input("Введіть текст латинськими літерами: ")
    
    B = A.lower()
    
    repeated = set()
    
    for letter in B:
        if B.count(letter) >= 2 and letter.isalpha():  
            repeated.add(letter)
    
    print("Літери, що зустрічаються не менше двох разів:", *sorted(repeated))

search()