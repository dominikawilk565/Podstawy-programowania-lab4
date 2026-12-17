import time

try:
    czas = int(input("Podaj czas w sekundach: "))
    if czas <= 0:
        raise ValueError("Czas musi być większy od 0")
except ValueError as e:
    print("Błąd:", e)
else:
    for pozostalo in range(czas, 0, -1):
        print(f"\rPozostało sekund: {pozostalo}   ", end="", flush=True)
        time.sleep(1)
    print("\rKoniec czasu!")