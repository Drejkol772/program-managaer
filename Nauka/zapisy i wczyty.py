imiona= ["Ala", "Ola", "Ela"]
plik=open("imiona.txt", "w")
for linia in range(len(imiona)):
    plik.write(imiona[linia] + "\n")
plik.close()