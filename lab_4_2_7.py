from datetime import datetime, date

def wczytaj_date(komunikat):
    return datetime.strptime(input(komunikat), "%d.%m.%Y").date()

try:
    ostatnie_laby = wczytaj_date("Data ostatnich laboratoriów (DD.MM.RRRR): ")
    data_kolosa = wczytaj_date("Data kolokwium (DD.MM.RRRR): ")
except ValueError:
    print("Błędny format daty, użyj DD.MM.RRRR")
else:
    dzisiaj = date.today()
    print("Dni od ostatnich labów:", (dzisiaj - ostatnie_laby).days)
    print("Dni do kolosa:", (data_kolosa - dzisiaj).days)
