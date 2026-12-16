def potega(liczba,wykladnik):
    if wykladnik==0:
        return 1
    if wykladnik<0:
        return 1/potega(liczba,-wykladnik)
    return liczba* potega(liczba,wykladnik-1)

wykladnik=int(input("Potega: "))
liczba=float(input("Podaj liczbę do spotęgowania: "))
print("Twoja liczba wynosi: ",potega(liczba,wykladnik))