def salom_tekshir(matn):
    try:
        if "Assalomu alaykum" in matn:
            print("Assalomu alaykum")
        else:
            print("Bunday text mavjud emas")
    except Exception as e:
        print("Xatolik yuz berdi:", e)