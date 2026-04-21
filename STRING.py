# """          
# # + bilganimizdek, + belgisini matnlarni birlashtirish uchun ishlatamiz
# ism = 'Ahad'
# familiya = 'Qayum'
# print(ism + ' ' + familiya)

# # f string yordamida matnlarni birlashtirish
# ism = "Ahad"
# familiya = 'Qayum'
# ism_sharif = f"{ism} {familiya}"
# print(ism_sharif)

# # uppwer() metodi yordamida matnni katta harflarga aylantirish
# ism = 'Ahad'
# familiya = 'Qayum'
# ism_sharif = f"{ism} {familiya}"
# print(ism_sharif.upper())

# # lower() metodi yordamida matnni kichik harflarga aylantirish
# ism = 'Ahad'
# familiya = 'Qayum'
# ism_sharif = f"{ism} {familiya}"
# print(ism_sharif.lower())

# # title() metodi yordamida matnni har bir so'zning bosh harfi katta bo'lishi uchun aylantirish
# ism_sharif = 'james bond'
# print(ism_sharif.title())

# # capitalize() metodi yordamida matnni faqat birinchi harfi katta bo'lishi uchun aylantirish
# ism_sharif = 'james bond'
# print(ism_sharif.capitalize())

# # lstrip(), rstrip(), strip() metodlari yordamida matnning boshidagi, oxiridagi yoki har ikkala tomonidagi bo'sh joylarni olib tashlash 
# meva = "     olma     "
# print("Men " + meva.lstrip() + " yaxshi ko'raman")
# print("Men " + meva.rstrip() + " yaxshi ko'raman")
# print("Men " + meva.strip() + " yaxshi ko'raman")
# print("Men " + meva + " yaxshi ko'raman")

# # input() funksiyasi yordamida foydalanuvchidan ma'lumot olish
# ism = input("Ismingiz nima?\n") 
# print("Assalom alaykum, " + ism)
# """
# # Amalyot :

# # viloyat="Xorazm"
# # tuman="Shovot"
# # mahalla="Oqko'l"
# # kocha="Zarbuloq"
# # print(viloyat + " viloyatining " + tuman + " tumanidagi " + mahalla + " mahallasining " + kocha + " ko'chasi")      

# # viloyat = input("siz yashaydigan viloyatni kiriting: ")
# # tuman = input("siz yashaydigan tumanni kiriting: ")
# # mahalla = input("siz yashaydigan mahallani kiriting: ")
# # kocha = input("siz yashaydigan ko'chanı kiriting: ")
# # print(f"Siz {viloyat} viloyatining {tuman} tumanidagi {mahalla} mahallasining {kocha} ko'chasi yashaysiz")


# # Raxmat aka o'z o'g'illari Rustam va Dilshodga qiziqarli bir topshiriq berdi. Raxmat aka 2 ta butun son S va P(1≤S,P≤104)(1≤S,P≤10 ) sonlarini aytadi. Rustam va Dilshodning vazifasi esa shunday 2 sonni topishi kerakki ular yig'indisi S ga, ko'paytmasi esa P ga teng bo'lgan butun sonlarni topsishi kerak bo'ladi. Javoblar bir nechta bo'lsa istalgan birini chop eting. Agar yechim yo'q bo'lsa -1 ni chop eting.
# # S = int(input("S ni kiriting: "))
# # P = int(input("P ni kiriting: "))   
# # x = (S + (S**2 - 4*P)**0.5) / 2
# # y = (S - (S**2 - 4*P)**0.5) / 2
# # if x.is_integer() and y.is_integer() and x > 0 and y > 0:
# #     print(f"Topilgan sonlar: {int(x)} va {int(y)}") 
# # else:
# #     print(-1)

# import math
# s = int(input("S ni kiriting: "))
# p = int(input("P ni kiriting: "))
# d = s**2 - 4*p
# if d >= 0:
#     a = int(math.sqrt(d))
#     if a * a == d:
#         x = (s + a) // 2
#         y = (s - a) // 2
#         if x + y == s and x * y == p:
#             print(f"Topilgan sonlar: {x} va {y}")
# else:
#     print("-1")











