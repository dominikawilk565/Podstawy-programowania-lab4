def powitanie(imie="Użytkowniku",jezyk="polski"):
    match jezyk:
        case "polski":
            print("Cześć, "+imie)
        case "angielski":
            print("Hello, "+imie)
        case "niemiecki":
            print("Guten Morgen, "+imie)
        case _:
            print("Witaj, "+imie)

powitanie(jezyk="niemiecki")
powitanie("Marcin")
powitanie("Agnieszka","angielski")
powitanie("Bonifacy","POLSKI")