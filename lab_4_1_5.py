def bmi(wzrost, waga):
    if wzrost > 0 and waga > 0:
        wskazanie = waga / (wzrost ** 2)
        if wskazanie < 18.5:
            print("Masz niedowagę")
        elif wskazanie < 25:
            print("Pożądana masa ciała")
        elif wskazanie < 30:
            print("Nadwaga")
        elif wskazanie < 35:
            print("Otyłość I stopnia")
        elif wskazanie < 40:
            print("Otyłość II stopnia")
        else:
            print("Otyłość III stopnia")
    elif wzrost <= 0 and waga <= 0:
        print("Obie dane są nieprawidłowe")
    elif wzrost <= 0:
        print("Podaj prawidłowy wzrost")
    else:
        print("Podaj prawidłową wagę")

bmi(1.60,48.8)