def ilosc(*args):
    print(f"Ilość argumentów w tej funkcji to: {len(args)}")
    if not args:
        print("Brak argumentów")
        return None
    print(f"Najmniejsza wartość tych parametrów to {min(args)}")
    maksimum = max(args)
    print(f"Największa wartość tych parametrów to {maksimum}")
    return maksimum

ilosc(1,2,3,4,9,6,3)