lugat = {
   'boolean': 'mantiqiy qiymat',
    'float': "O'nlik son",
    'for': 'tsiklni qartarish uchun',
    'if': 'agar',
    'integer': 'Butun son',
   'list': "ro'yxat",
    'string': 'matn',
    'tuple': "o'zgarmidigan ro'yxat",
    'else': 'aks holda',
    'print': 'konsolga chiqaradi'
}
for kalit, qiymat in sorted(lugat.items()):
    print(f"{kalit.title()} > {qiymat}")





davlatlar = {
   "ozbekiston": 'toshkent', 'aqsh': 'vashington',
    'rossiya': 'moskva', 'italiya': 'rim', 'singapur': 'sungapur'
}

print("dunyo davlatlar:")
for davlat in sorted(davlatlar):
    print(davlat.upper())

print("\ndavlatlarning poytaxtlari:")
for davlat in sorted(davlatlar.values()):
    print(davlat.title())
