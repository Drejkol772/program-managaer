    if wpis == "filtr":
        # 1) Wybór statusu (pętla aż będzie poprawny)
        while True:
            status_uzytkownika = input("Wybierz status (todo/doing/done): ").strip().lower()

            if status_uzytkownika not in DOZWOLONE_STATUSY:
                print("Nie ma statusu o takiej nazwie. Wpisz: todo, doing, done")
                continue

            wynik = filtr_statusow(projekty, status_uzytkownika)

            if not wynik:
                print("Brak projektów o takim statusie.")
                # tu możesz zdecydować: pytać o status dalej czy wrócić do menu
                # ja zostawiam: pytaj o status dalej
                continue

            # jeśli są wyniki - pokaż
            pokaz_projekty(wynik)
            break  # wychodzimy z pętli wyboru statusu

        # 2) Czy sortować? (pętla aż będzie tak/nie)
        while True:
            odp = input("Czy chcesz posortować te projekty? (tak/nie): ").strip().lower()

            if odp == "nie":
                break  # kończymy komendę filtr (wróci do menu)

            if odp == "tak":
                # 3) Wybór trybu sortowania (pętla aż będzie poprawny)
                while True:
                    tryb = input("Tryb sortowania (id/nazwa/status): ").strip().lower()

                    if tryb not in DOZWOLONE_TRYBY_SORT:
                        print("Zły tryb sortowania. Wpisz: id, nazwa, status")
                        continue

                    wynik = sortuj_projekty(wynik, tryb)  # UWAGA: sortujemy WYNIK, nie 'projekty'
                    pokaz_projekty(wynik)
                    break  # koniec wyboru trybu

                break  # koniec pytania "czy sortować"

            print("Wpisz 'tak' albo 'nie'.")

        continue







