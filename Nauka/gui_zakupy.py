import tkinter as tk

root = tk.Tk()
root.title("Lista zakupów")
root.geometry("400x400")


def dodaj():
    tekst = entry.get().strip()
    if tekst == "":
        return
    lista.insert(tk.END, tekst)
    entry.delete(0, tk.END)
def usun():
    zaznaczone = lista.curselection()
    if not zaznaczone:
        return
    lista.delete(zaznaczone[0])
def zapisz():
    plik = open("zakupy.txt", "w")
    for i in range(lista.size()):
        plik.write(lista.get(i) + "\n")
    plik.close()
def wczytaj():
    try:
        plik = open("zakupy.txt", "r")
        for linia in plik:
            produkt = linia.strip()
            if produkt:
                lista.insert(tk.END, produkt)
        plik.close()
    except:
        pass
def przy_zamknieciu():
    zapisz()
    root.destroy()
root.protocol("WM_DELETE_WINDOW", przy_zamknieciu)


entry = tk.Entry(root)
entry.pack(pady=10)
entry.bind("<Return>", lambda e: dodaj())
btn = tk.Button(root, text="Dodaj", command=dodaj)
btn.pack()
btn_zapisz = tk.Button(root, text="Zapisz", command=zapisz)
btn_zapisz.pack(pady=5)
btn_usun = tk.Button(root, text="Usuń zaznaczone", command=usun)
btn_usun.pack(pady=5)
lista = tk.Listbox(root, height=15)
lista.pack(pady=10, fill="both", expand=True)
wczytaj()


root.mainloop()
