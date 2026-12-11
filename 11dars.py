# son = int(input("Juft son kiriting: "))

# if son % 2 == 0:
#     print("Rahmat!")
# else:
#     print("Bu son juft emas")
# yosh = int(input("Yoshingiz nechida? "))

# if yosh < 4 or yosh > 60:
#     print("Kirish bepul")
# elif yosh < 18:
#     print("Chipta narxi 10000 so'm")
# else:
#     print("Chipta narxi 20000 so'm")
# son = int(input("Biror butun son kiriting: "))

# for n in range(2, 11):
#     if son % n == 0:
#         print(f"{son} soni {n} ga qoldiqsiz bo'linadi")
mahsulotlar = [
    "olma", "banan", "anor", "uzum", "nok",
    "shaftoli", "non", "sut", "tuxum", "shakar"
]

savat = []

print("Savatga 5 ta mahsulot kiriting:")

for n in range(5):
    savat.append(input(f"{n+1}-mahsulot: "))

for mahsulot in savat:
    if mahsulot in mahsulotlar:
        print(f"{mahsulot} do'konimizda bor")
    else:
        print(f"{mahsulot} do'konimizda yo'q")