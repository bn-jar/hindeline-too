
try:
    valik = int(input("""Vali programm:
    1 - Aastaaeg
    2 - Kiiruse kontroll
    3 - Taksosõit
    Sisesta valik (1-3) => """))
    
    if (valik == 1): 
        # ' asemel peab olema "
        print("Aastaaeg")
        kuu = int(input("Sisesta kuu number (1-12) => "))

        # 'and' asemel 'or'
        if kuu < 1 or kuu > 12:
            print("Vigane kuu")
        # peab olema kaks = märki
        elif kuu == 12 or kuu <= 2:
            print("Talv")
        # elif mitte else if
        elif 3 <= kuu <= 5:
            print("Kevad")
        # ':' märk oli puudu lõpust
        elif 6<= kuu <=8:
        # indentation oli vale, peab olema tühikud ees
            print("Suvi")
        else:
            print("Sügis")

    elif (valik == 2):
        print("Kiiruse kontroll")
        # lõpust oli ')' puudu
        lubatud = int(input("Sisesta lubatud kiirus (km/h) => "))
        # 'int()' oli ümbert puudu
        kiirus = int(input("Sisesta tegelik kiirus (km/h) => "))
        if (kiirus < 0):
            print("Ei tohi sisestada negatiivset numbrit!")
            exit(0)
        elif (kiirus == 0):
            print("Auto ei sõida.")
            exit(0)

        yletus = kiirus - lubatud

        # '<=' mitte '=<'
        if yletus <= 0:
            print("Kiirust ei ületatud")
        # need olid vales järjekorras, peaks alustama suuremast
        elif yletus > 40:
            print("Juhiluba võetakse ära")
        elif yletus > 20:
            print("Trahv")
        elif yletus > 0:
            print("Hoiatus")

    elif (valik == 3):
        print("Taksosõit")

        km = float(input("Sisesta sõidu pikkus (km) => "))
        oo = input("Kas sõit on öösel (jah/ei)? => ")
        hind = 3 + km + 0.8 # 3.8 eur teenustasu?

        # peab olema 'or' mitte 'jah', veel parem on lihtsalt teha see väikesteks tähtedeks ja siis kontrollida
        #if oo == "jah" or oo == "JAH":
        if (oo.lower() == "jah"):
            hind *= 1.2 # öösel on hind 20% kallim?

        # 10% allahindlus kui sõit on pikem kui 50km
        if (km > 50):
            hind *= 0.9
            print("Pika sõidu allahindlus 10%")

        # lõpust oli ')' puudu
        print("Sõidu hind:", round(hind, 2), "€")
    else:
        print("Vigane valik. Pead tegema valiku 1-3")
        exit(0)
        
except ValueError:
    print("Sisestasid vale muutuja tüübi.")
except:
    print("Tekkis viga.")
    exit(0)
print("Programm lõppes.")