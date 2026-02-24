projekty = []

try:
    plik = open("projekty.txt", "r",encoding="utf-8")
    for lista in plik:
        projekty.append(lista.strip())
    plik.close()
except FileNotFoundError:
    pass
while True:
    wpis=input("Dostępne komendy wpisz: help" ).strip().lower()
    if wpis == "help":
        print(f"Dostępne komendy:\nhelp - pomoc\n" f"show - pokaż liste\n"f"0 - wyjście\n" f"usun- usuwa projekt\n"
            f"dodaj - dodaj projekt\n")
        continue


    if wpis == "usun":
        if not projekty:
            print("nie ma czego usuwać")
        else:
            for i in range(len(projekty)):
                print(i + 1, projekty[i])
            try:
                numer = int(input("podaj numer do usunięcia"))
                projekty.pop(numer - 1)
                print("usunięto z listy")

            except ValueError:
                print("to nie liczba")
                continue
            except IndexError:
                print("pop poza listą")
        continue



    if wpis == '0':
        plik = open("projekty.txt", "w", encoding='utf-8')
        for lista in projekty:
            plik.write(lista + "\n")
        plik.close()
        break
    if wpis == "":
        print("nazwa nie została podana")
        continue
    if wpis == "show":
        if not projekty:
            print("lista jest pusta")
        else:
            for numer, nazwa in enumerate(projekty, start=1):
                print(numer, nazwa)
        continue
    if not wpis in projekty:
        projekty.append(wpis)
        print("dodano projekt")
    else:
        print("juz istnieje program o takiej nazwie")


# TODO: w przeciwnym razie -> powiedz że już istnieje



