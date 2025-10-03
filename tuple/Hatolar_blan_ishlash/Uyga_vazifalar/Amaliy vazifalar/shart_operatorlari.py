n = float(input("Son kiriting: "))
if n > 0:
    print("Musbat")
elif n < 0:
    print("Manfiy")
else:
    print("Nol")



yosh = int(input("Yoshingizni kiriting: "))
if yosh < 18:
    print("Kirish mumkin emas")
else:
    print("Xush kelibsiz")


for i in range(2, 21, 2):  
    print(i)


matn = input("Matn kiriting: ")
unli = "aeiouyäöüAEIOUYÄÖÜ"  
natija = ""
for ch in matn:
    if ch in unli:
        natija += ch
print("Faqar unli harflar:", natija)


yigindi = 0
while True:
    try:
        x = float(input("Son kiriting (to'xtatish uchun 0): "))
    except ValueError:
        print("Iltimos, son kiriting.")
        continue
    if x == 0:
        break
    yigindi += x
print("Jami yigʻindi:", yigindi)


n = int(input("Musbat butun son (N) kiriting: "))
if n < 1:
    print("N kamida 1 bo'lishi kerak.")
else:
    i = 1
    kopaytma = 1
    while i <= n:
        kopaytma *= i
        i += 1
    print(f"1 dan {n} gacha sonlarning ko'paytmasi: {kopaytma}")



n = int(input("Musbat butun son (N) kiriting: "))
if n < 1:
    print("N kamida 1 bo'lishi kerak.")
else:
    i = 1
    kopaytma = 1
    while i <= n:
        kopaytma *= i
        i += 1
    print(f"1 dan {n} gacha sonlarning ko'paytmasi: {kopaytma}")



try:
    a = float(input("Birinchi son: "))
    b = float(input("Ikkinchi son (bo'luvchi): "))
    natija = a / b
except ZeroDivisionError:
    print("Xato: nolga bo'linmaydi.")
except ValueError:
    print("Iltimos, son kiriting.")
else:
    print("Natija:", natija)





try:
    x = int(input("Butun son kiriting: "))
    print("Siz kiritdingiz:", x)
except ValueError:
    print("Xato: bu raqam emas. Iltimos, raqam kiriting.")



tuple_1 = (24, 56, 34, 67, 23, 45, 89)
print("Eng katta son:", max(tuple_1))
