def pole_kwadratu(bok):
    pole=bok**2
    return pole

bok = float(input("Podaj długość boku kwadratu: "))
if bok>=0:
    print(pole_kwadratu(bok))
else:
    print("Niepoprawna długość boku kwadratu")