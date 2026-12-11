# cars = ['toyota', 'mazda', 'hyundai', 'gm', 'kia']
# for car in cars: 
#     if car != 'gm': 
#         print(car.title()) 
#     else: 
#         print(car.upper())
# login = input("Login ismingizni kiriting: ")

# if login == 'admin':
#     print("Xush kelibsiz, Admin. Foydalanuvchilar ro'yxatini ko'rasizmi?")
# else:
#     print(f"Xush kelibsiz, {login}!")
# son1 = int(input("Birinchi sonni kiriting: "))
# son2 = int(input("Ikkinchi sonni kiriting: "))

# if son1 == son2:
#     print("Sonlar teng")
son = int(input("Istalgan sonni kiriting: "))

if son < 0:
    print("Manfiy son")
elif son > 0:
    print("Musbat son")
else:
    print("Son nolga teng")
