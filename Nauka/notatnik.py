notatki=[]
try:
    plik = open("notes.txt", "r")
    for linijka in plik:
        notatki.append(linijka.strip())
    plik.close()
except:
    pass

while True:
    komenda=input("Notatnik menu (dodaj) (pokaz) (wyjscie):").strip().lower()

    if komenda == "dodaj":
        nowa = input("co dodać?")
        notatki.append(nowa)
        print("dodano notatke!")

    elif komenda == "pokaz":
        if not notatki:
            print("nie ma jeszcze notatek")
        else:
            for i in range(len(notatki)):
                print(i + 1, notatki[i])

    elif komenda == "wyjscie":
        print("powrót do menu")
        plik = open("notes.txt", "w")
        for notatek in notatki:
            plik.write(notatek + "\n")
        plik.close()

        break


