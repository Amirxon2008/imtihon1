try:
    matn = input("Matn kiriting: ")
    if not matn:
        print("Matn bo‘sh!")
    else:
        print(len(matn))
except Exception as e:
    print("Xatolik yuz berdi:", e)