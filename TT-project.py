mahsulotlar = ['olma','nok','anor','gilos','banan','olcha','uzum','orik','kivi','limon']

savat = []
for n in range(5):
    savat.append(input(f"Savatga {n+1} mahsulotni qo'shing: "))

for mahsulot in savat:
    if mahsulot.lower() in mahsulotlar:
       print(f"dokonimizda {mahsulot} bor")
    else:
        print(f"dokonimizda {mahsulot} yo'q")




mahsulotlar = ['un', 'yog', 'sovun', 'tuxum', 'piyoz', 'kartoshka', 'olma', 'banan', 'uzum', 'qovun']
bor_mahsulotlar = []
mavjud_emas = []

for n in range(1, 6):
    mahsulot = input("Savatga " + str(n) + "-mahsulotni qo'shing: ")
    if mahsulot in mahsulotlar:
        bor_mahsulotlar.append(mahsulot)
    else:
        mavjud_emas.append(mahsulot)

if mavjud_emas == []:
    print("Siz so'ragan barcha mahsulotlar do'konimizda bor")
else:
    print("Quyidagi mahsulotlar do'konimizda yo'q:", mavjud_emas)


