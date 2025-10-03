try:
    son = input("Son kiriting: ")
    son = float(son) 
except ValueError:
    print("Xato! Iltimos, faqat son kiriting.")
else:
    kvadrat = son ** 2
    print(kvadrat)
