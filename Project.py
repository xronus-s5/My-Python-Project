a = {
    'ism': 'Sharipov Zafar',
    'yil': 1990,
    'joy': 'Toshkent',
    'umr': 30
}

b = {
    'ism': 'Samir',
    'yil': 1995,
    'joy': 'Samarqand',
    'umr': 25
}

c = {
    'ism': 'Eldor',
    'yil': 1998,
    'joy': 'Buxoro',
    'umr': 22
}

d = {
    'ism': 'Aziz',
    'yil': 2000,
    'joy': 'Xiva',
    'umr': 20
}

odamlar = [a, b, c, d]

for odam in odamlar:
    print(f"{odam['ism']} {odam['yil']}-yilda {odam['joy']}da tugilgan. {odam['umr']} yil umr korgan.")





kinolar = {
    'Zafar': ['Terminator', 'Rambo', 'Titanic'],
    'Samir': ['Tenet', 'Inception', 'Interstellar'],
    'Eldor': ['Abdullajon', 'Bomba', 'Shaytanat'],
    'Aziz': ['Day of the jackal', 'John Wick', 'Forsaj']
}

for ism, kino in kinolar.items():
    print(f"\n{ism}ning sevimli kinolari:")
    for k in kino:
        print(k)


davlatlar = {
    "O'zbekiston": {
        'poytaxt': 'Toshkent',
        'hudud': 448978,
        'aholi': 33000000,
        'pul': "so'm"
    },
    "Rossiya": {
        'poytaxt': 'Moskva',
        'hudud': 17098246,
        'aholi': 144000000,
        'pul': "rubl"
    },
    "AQSH": {
        'poytaxt': 'Vashington',
        'hudud': 9631418,
        'aholi': 327000000,
        'pul': "dollar"
    }
}

davlat = input("Davlat nomini kiriting: ")

if davlat in davlatlar:
    info = davlatlar[davlat]
    print(f"\n{davlat}ning poytaxti {info['poytaxt']}")
    print(f"Hududi: {info['hudud']} kv.km")
    print(f"Aholisi: {info['aholi']}")
    print(f"Pul birligi: {info['pul']}")
else:
    print("Bizda bu davlat haqida ma'lumot mavjud emas")
