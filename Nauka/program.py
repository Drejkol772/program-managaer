from pathlib import Path

folder = Path("zapisy")
folder.mkdir(parents=True, exist_ok=True)

pliki = list(folder.iterdir())

if len(pliki) == 0:
    print("Brak zapisów")
else:
    print("Dostępne zapisy:")
    for i, plik in enumerate(pliki, start=1):
        print(f"{i}) {plik.name}")

    wybor = int(input("Wybierz numer zapisu: "))
    wybrany_plik = pliki[wybor - 1]

    print("Wybrałeś:", wybrany_plik.name)

