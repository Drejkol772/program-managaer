zakupy=[]

try:
    plik = open("zakupy.txt", "r")
    for linia in plik:
        zakupy.append(linia.strip())
    plik.close()
except:
    pass


def koniec_zakupów(zakupy, licznik):
    print("Cześć wpisałeś", licznik, "komend")
    plik = open("zakupy.txt", "w")
    for produkt in zakupy:
        plik.write(produkt + "\n")
    plik.close()

def szukaj_zakupy(zakupy):
    szukane = input("Czego szukasz? ").strip().lower()
    if szukane in zakupy:
        print("znalezione")
    else:
        print("nie znalezione")

def dodaj_zakupy(zakupy):
    nowy = input("co dodać?")
    zakupy.append(nowy)
    print("dodano do listy zakupów")

def usun_zakupy(zakupy):
    if not zakupy:
            print("nie ma czego usuwać")
    else:
        for i in range(len(zakupy)):
            print(i + 1, zakupy[i])
        try:
            numer = int(input("podaj numer do usunięcia"))
            zakupy.pop(numer - 1)
            print("usunięto z listy")
        except:
            print("nieprawidłowy numer")


def pokaz_zakupy(zakupy):
    if not zakupy:
        print("brak zakupów na liście")
    else:
        for i in range(len(zakupy)):
            print(i + 1, zakupy[i])
def main():
    licznik = 0
    while True:

        komenda = input("wybierz opcje (help): ").strip().lower()
        licznik += 1
        if komenda == 'help':
            print("dodaj, pokaz, usun, szukaj, koniec")

        elif komenda == "dodaj":
            dodaj_zakupy(zakupy)

        elif komenda == "pokaz":
            pokaz_zakupy(zakupy)

        elif komenda == "usun":
            usun_zakupy(zakupy)

        elif komenda == "szukaj":
            szukaj_zakupy(zakupy)

        elif komenda == 'koniec':
            koniec_zakupów(zakupy, licznik)
            break
main()

