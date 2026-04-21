# def foydalanuvchi_malumotlari(ism, familiya, tugilgan_yil, tugilgan_joy, ):
#     hozirgi_yil =2026
#     yosh = hozirgi_yil - tugilgan_yil
#     malumotlar = {
#         "ism": ism,
#         "familiya": familiya,
#         "tugilgan_yil": tugilgan_yil,
#         "tugilgan_joy": tugilgan_joy,
#         "yosh": yosh
#     }
#     return malumotlar
# a = foydalanuvchi_malumotlari(
#     ism="Elbek",
#     familiya="Atajonov",
#     tugilgan_yil=2010,
#     tugilgan_joy="Xorazm",
# )
# print(a)

def malumotlar(ism, familiya, tugilgan_yil, tugilgan_joy, email=None, tel_nomer=None):    
    yosh = 2026 - tugilgan_yil
    a = {
        'ism': ism,
        'familiya': familiya,
        'tugilgan_yil': tugilgan_yil,
        'yosh': yosh,
        'tugilgan_joy': tugilgan_joy,
        'email': email,
        'telefon': tel_nomer
    }
    return a
b = malumotlar('ELbek', 'Atajonov', 2010, 'Xorazm', 'elbekatajanov7777777@mail.com', '91. 916. 31. 59')
print(b)
