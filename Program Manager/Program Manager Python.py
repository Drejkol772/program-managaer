import json


SCIEZKA_PLIKU = "projekty.json"

# =========================
# PAMIĘĆ PROGRAMU (lista projektów)
# Każdy projekt = słownik: {"id": int, "nazwa": str, "status": str}
# =========================

projekty = [
    {"id": 1, "nazwa": "test", "status": "todo"}
]
DOZWOLONE_STATUSY = ["todo", "doing", "done"]

DOZWOLONE_TRYBY_SORT = ["id", "nazwa", "status"]

KOLEJNOSC_STATUSOW = ['todo', 'doing', 'done']


def zapisz_projekty(projekty, sciezka):
    with open(sciezka, "w", encoding="utf-8") as f:
        json.dump(projekty, f, ensure_ascii=False, indent=2)


def wczytaj_projekty(sciezka):
    try:
        with open(sciezka, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def usun_projekty(projekty, id_projektu):
        projekt= znajdz_projekt_po_id(projekty, id_projektu)
        if projekt is None:
            return False,'nie ma projektu o takim id'

        projekty.remove(projekt)
        return True, 'Usunięto projekt'


def sortuj_projekty(projekty, tryb):
    if tryb == "id":
        return sorted(projekty, key=lambda projekt: projekt["id"])

    elif tryb == "nazwa":
        return sorted(projekty, key=lambda projekt: projekt["nazwa"])

    elif tryb == "status":
        return sorted(projekty, key=lambda projekt: KOLEJNOSC_STATUSOW.index(projekt["status"]))


def filtr_statusow(projekty, status_uzytkownika):

    wynikk = []
    for projekt in projekty:
        if projekt["status"] == status_uzytkownika:
            wynikk.append(projekt)
    return wynikk


def zmien_status_silnik(projekty, projekt_id, nowy_status):
    nowy_status = nowy_status.strip().lower()
    projekt = znajdz_projekt_po_id(projekty, projekt_id)
    if projekt is None:
        return False, "nie znaleziono projektu"

    if nowy_status == "":
        return False, "Status nie może być pusty"

    if nowy_status not in DOZWOLONE_STATUSY:
        return False, "Zły status użyj dozwolonych: " + ", ".join(DOZWOLONE_STATUSY)

    if nowy_status == projekt["status"]:
        return False, "projekt już ma taki status"
    projekt["status"] = nowy_status
    return True, "status został zmieniony"


def zmien_nazwe_silnik(projekty, projekt_id, nowa_nazwa):
    nowa_nazwa = nowa_nazwa.strip()

    projekt = znajdz_projekt_po_id(projekty, projekt_id)
    if projekt is None:
        return False, "Nie ma projektu o takim id."

    if nowa_nazwa == "":
        return False, "Nazwa nie może być pusta."

    # sprawdzenie duplikatu nazwy (ignorujemy wielkość liter)
    nowa_lower = nowa_nazwa.lower()
    for p in projekty:
        if p["id"] != projekt_id and p["nazwa"].lower() == nowa_lower:
            return False, "Projekt o takiej nazwie już istnieje."

    projekt["nazwa"] = nowa_nazwa
    return True, "Nazwa projektu została zmieniona."


def pokaz_projekty(projekty):
    # Pokazuje wszystkie projekty w czytelnej formie
    if not projekty:
        print("Lista jest pusta.")
        return

    for projekt in projekty:
        print(f'{projekt["id"]} | {projekt["nazwa"]} | {projekt["status"]}')


def znajdz_projekt_po_id(projekty, szukane_id):
    # Zwraca projekt (słownik), jeśli znajdzie pasujące id
    # Jeśli nie znajdzie, zwraca None
    for projekt in projekty:
        if projekt["id"] == szukane_id:
            return projekt
    return None

def szukaj_projektów(projekty, fraza):
    fraza = fraza.strip().lower()
    wynik =[]
    for p in projekty:
        if fraza in p["nazwa"].lower():
            wynik.append(p)
    return wynik



def nastepne_id(projekty):
    # Zwraca kolejne id (max + 1)
    if not projekty:
        return 1
    max_id = 0
    for projekt in projekty:
        if projekt["id"] > max_id:
            max_id = projekt["id"]
    return max_id + 1

def komenda_filtr(projekty):
    wynik = []
    while True:
        status_uzytkownika = input("wybierz status: todo, doing, done").strip().lower()

        if status_uzytkownika not in DOZWOLONE_STATUSY:
            print("Nie ma statusu o takiej nazwie")
            continue
        wynik = filtr_statusow(projekty, status_uzytkownika)

        if not wynik:
            print("brak projektów o takim statusie")
            continue
        pokaz_projekty(wynik)
        break
    while True:
        odp = input("czy chcesz posortować projekty?:Tak lub Nie").strip().lower()
        if odp == "nie":
            break
        elif odp == "tak":
            tryb = input("Tryb sortowania(id/nazwa/status):").strip().lower()
            if tryb not in DOZWOLONE_TRYBY_SORT:
                print("zły tryb sortowania")
                continue
            wynik = sortuj_projekty(wynik, tryb)
            pokaz_projekty(wynik)
            break

        else:
            print("Wpisz 'tak' albo 'nie'")
            continue

def komenda_szukaj(projekty):
    while True:

        wpisana_fraza = input("Wpisz fraze projektów które szukasz")
        if wpisana_fraza == "0":
            break
        if wpisana_fraza == "":
            print("pole nie może być puste")
            continue
        wynik = szukaj_projektów(projekty, wpisana_fraza)

        if not wynik:
            print("lista jest pusta")
            continue

        pokaz_projekty(wynik)
        odpo = input("Czy chcesz szukać dalej? (tak/nie):").strip().lower()
        if odpo == "nie":
            break
        elif odpo == 'tak':
            continue
        else:
            print("wpisz tak/nie")
            continue

def komenda_show(projekty):
        if not projekty:
            print("Lista jest pusta.")
            return
        while True:
            tryb = input("Sortuj po: id/ nazwa/ status:").strip().lower()
            print("Wybrany tryb :", tryb)

            if tryb not in DOZWOLONE_TRYBY_SORT:
                print("Zły tryb. Wpisz: id, nazwa, status")
                continue
            else:
                print("OK sortuje po:", tryb)
                break
        sortowane = sortuj_projekty(projekty, tryb)
        pokaz_projekty(sortowane)
        return

def komenda_dodaj(projekty):
    while True:
        nazwa = input("Podaj nazwę projektu: ").strip()
        if nazwa == "":
            print("Nazwa nie może być pusta.")
            continue

        # (opcjonalnie) blokada duplikatów nazw
        nazwa_lower = nazwa.lower()
        duplikat = False
        for projekt in projekty:
            if projekt["nazwa"].lower() == nazwa_lower:
                duplikat = True
                break

        if duplikat:
            print("Projekt o takiej nazwie już istnieje.")
            continue

        nowe_id = nastepne_id(projekty)
        projekty.append({"id": nowe_id, "nazwa": nazwa, "status": "todo"})
        zapisz_projekty(projekty, SCIEZKA_PLIKU)
        print("Dodano projekt.")
        break
def komenda_usun(projekty):

    if not projekty:
        print("Nie ma czego usuwać.")
        return

    pokaz_projekty(projekty)

    try:
        iduzytkownika = int(input("Podaj id projektu do usunięcia: "))
    except ValueError:
        print("To nie jest liczba.")
        return

    ok, msg = usun_projekty(projekty, iduzytkownika)
    print(msg)
    if ok:
        pokaz_projekty(projekty)
        zapisz_projekty(projekty, SCIEZKA_PLIKU)
    return

def komenda_status(projekty):
    if not projekty:
        print("Lista jest pusta.")
        return

    pokaz_projekty(projekty)

    try:
        iduzytkownika = int(input("Podaj id projektu: "))
    except ValueError:
        print("To nie jest liczba.")
        return
    nowy_status = input("Podaj nowy status (todo/doing/done): ").strip().lower()
    if nowy_status == "":
        print("Status nie może być pusty.")
        return

    ok, msg = zmien_status_silnik(projekty, iduzytkownika, nowy_status)
    print(msg)
    if ok:
        zapisz_projekty(projekty, SCIEZKA_PLIKU)

    return

def komenda_zmien_nazwe(projekty):
    if not projekty:
        print("Lista jest pusta.")
        return

    pokaz_projekty(projekty)

    try:
        projekt_id = int(input("Podaj id projektu: "))
    except ValueError:
        print("To nie jest liczba.")
        return

    nowa_nazwa = input("Podaj nową nazwę: ").strip()
    ok, msg = zmien_nazwe_silnik(projekty, projekt_id, nowa_nazwa)

    print(msg)
    if ok:
        zapisz_projekty(projekty, SCIEZKA_PLIKU)
    return

projekty = wczytaj_projekty(SCIEZKA_PLIKU)
if not projekty:
    projekty =[{"id": 1, "nazwa": "test", "status": "todo"}]
while True:
    wpis = input("Wpisz komendę (help aby zobaczyć listę): ").strip().lower()



    # --- HELP ---
    if wpis == "help":
        print(
            "Dostępne komendy:\n"
            "help   - pomoc\n"
            "show   - pokaż projekty\n"
            "dodaj  - dodaj projekt\n"
            "usun   - usuń projekt (po id)\n"
            "status - zmień status projektu (po id)\n"
            "0      - wyjście\n"
            "zmien nazwe     - zmiana nazwy\n"
            "filtr      - filtrowanie statusów\n"
            "szukaj    -  szukanie projektów\n"
        )
        continue

    if wpis == "zmien nazwe":
        komenda_zmien_nazwe(projekty)
        continue

    if wpis == "szukaj":
        komenda_szukaj(projekty)
        continue

    if wpis == "filtr":
        komenda_filtr(projekty)
        continue

    if wpis == "0":
        print("Koniec programu.")
        break

    if wpis == "":
        print("Nie wpisałeś komendy.")
        continue

    if wpis == "show":
        komenda_show(projekty)
        continue

    if wpis == "dodaj":
        komenda_dodaj(projekty)
        continue


    if wpis == "usun":
        komenda_usun(projekty)
        continue


    if wpis == "status":
        komenda_status(projekty)
        continue

