
imie = input("Cześć jak masz na imie?")
print("Cześć", imie)
licznik= 0
while True:
    komenda = input("wybierz opcje (help): ").strip().lower()
    licznik += 1

    if komenda =='help':
        print("wiek, kalkulator, losuj, koniec")


    elif komenda =="wiek":

        try:
            wiek = int(input("ile masz lat?"))
            print('Masz', wiek, "lat")
        except:
            print("to nie jest liczba!")
            continue

        if wiek>=18:
             print("jesteś pełnoletni")
        else:
             print("Nie jesteś pełnoletni")

    elif komenda == "kalkulator":

        try:
            liczba1 =float(input("podaj liczbe może być nie całkowita"))
            liczba2 =float(input("podaj drugą liczbę może być nie całkowita"))
        except:
            print("to nie jest liczba!")
            continue

        suma = liczba1+liczba2
        roznica = liczba1-liczba2
        mnożenie = liczba1*liczba2

        print("suma", suma)
        print("roznica", roznica)
        print("mnożenie",mnożenie)
        if liczba2 == 0:
            print("nie dzielimy przez 0!")
        else:
            dzielenie = liczba1 / liczba2
            print("dzielenie", dzielenie)

    elif komenda == "losuj":

        import random

        liczba = random.randint(1, 10)
        while True:
            tekst = input("zgadnij liczbe od 1 do 10")
            try:
                 strzal = int(tekst)
            except:
                print("to nie jest liczba!")
                continue

            if   strzal > liczba:
                 print("za dużo!")
            elif strzal < liczba:
                 print("za mało")
            else:
                 print("brawo zgadłeś liczbe")
                 break
    elif komenda == "koniec":
        print("Pa", imie, "! Wpisałeś", licznik, "komend.")

        break





















