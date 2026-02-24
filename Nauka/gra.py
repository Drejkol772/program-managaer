pola = ["0","1","2","3","4","5","6","7","8"]
gracz = "X"
while True:


    print()
    print(pola[0], "|", pola[1], "|", pola[2])
    print("---------")
    print(pola[3], "|", pola[4], "|", pola[5])
    print("---------")
    print(pola[6], "|", pola[7], "|", pola[8])
    print()

    try:
        indeks = int(input(f"Gracz {gracz}, wybierz pole 0-8: "))
        if pola[indeks] == "X" or pola[indeks] == "O":
            print("Pole zajęte!")
            continue
        pola[indeks] = gracz
    except:
        print("to nie jest liczba")
        continue

    # sprawdzanie wygranej
    if (
        pola[0] == pola[1] == pola[2] or
        pola[3] == pola[4] == pola[5] or
        pola[6] == pola[7] == pola[8] or
        pola[0] == pola[3] == pola[6] or
        pola[1] == pola[4] == pola[7] or
        pola[2] == pola[5] == pola[8] or
        pola[0] == pola[4] == pola[8] or
        pola[2] == pola[4] == pola[6]
    ):
        print()
        print(pola[0], "|", pola[1], "|", pola[2])
        print("---------")
        print(pola[3], "|", pola[4], "|", pola[5])
        print("---------")
        print(pola[6], "|", pola[7], "|", pola[8])
        print()
        print("Wygrał gracz", gracz)
        break

    # zmiana gracza
    if gracz == "X":
        gracz = "O"
    else:
        gracz = "X"
