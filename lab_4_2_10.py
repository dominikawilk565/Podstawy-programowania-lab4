import random
import math
import statistics

try:
    zakres_dol = int(input("Podaj dolny zakres: "))
    zakres_gora = int(input("Podaj górny zakres: "))

    if zakres_dol <= 0:
        raise ValueError("Dolny zakres musi być większy od 0 (średnia geometryczna wymaga liczb dodatnich)")
    if zakres_gora < zakres_dol:
        raise ValueError("Górny zakres nie może być mniejszy od dolnego")

    zakres = range(zakres_dol, zakres_gora + 1)   # +1, żeby górna granica też wchodziła
    if len(zakres) < 10:
        raise ValueError(f"Zakres zawiera tylko {len(zakres)} liczb, a potrzeba co najmniej 10")

    dane_do_sredniej = random.sample(zakres, 10)
    srednia = statistics.geometric_mean(dane_do_sredniej)

except ValueError as e:
    # łapie też błąd z int(), gdy ktoś wpisze tekst
    print("Błąd danych:", e)
except statistics.StatisticsError as e:
    print("Błąd obliczeń:", e)
else:
    print("Wylosowane liczby:", dane_do_sredniej)
    print(f"Średnia geometryczna w przybliżeniu to: {math.ceil(srednia * 100) / 100:.2f}")