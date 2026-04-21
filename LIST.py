mevalar = ['olma', 'anjir', 'shaftoli', "o'rik"] # mevalar ro'yxati (matnlar)
narhlar = [12000, 18000, 10900, 22000] # narhlar ro'yxati (sonlar)
sonlar = ['bir', 'ikki', 3, 4, 5] # sonlar va matnlar aralash ro'yxat
ismlar = [] # bo'sh ro'yxat 
print(mevalar)
print(narhlar)  
print(sonlar)
print(ismlar)

narhlar = [12000, 18000, 10900, 22000]
print(narhlar[2] + narhlar[3])

car_models = ['Toyota', 'GM', 'Volvo', 'BMW', 'Hyundai', 'Kia', 'Volkswagen']
print(car_models[-1]) # Listning eng oxirgi elementiga -1 bilan murojat qilamiz 

# append() metodi yordamida ro'yxatga yangi element qo'shish
mevalar = ['olma', 'anjir', 'shaftoli', "o'rik"]
mevalar.append("tarvuz") # mevalar ga tarvuz qo'shamiz
print(mevalar)


cars = [] # bo'sh ro'yxat yaratamiz
cars.append(input("Yaxshi ko'rgan avtomobilingizni kiriting: ")) # cars ro'yxatiga foydalanuvchidan avtomobil nomini kiritamiz
cars.append(input("Yana bir avtomobil nomini kiriting: ")) # cars ro'yxatiga yana bir avtomobil nomini kiritamiz
cars.append(input("Yana bir avtomobil nomini kiriting: ")) # cars ro'yxatiga yana bir avtomobil nomini kiritamiz
print(f"Siz yaxshi korgan mashinalar: {cars}")
  