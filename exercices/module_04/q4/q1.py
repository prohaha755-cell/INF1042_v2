notes = [12, 15, 9, 18, 15, 12]

moyenne = sum(notes) / len(notes)

print("Moyenne :", moyenne)

frequent = notes[0]
maximum = 0

for note in notes:
    compteur = 0

    for autre in notes:
        if note == autre:
            compteur += 1

    if compteur > maximum:
        maximum = compteur
        frequent = note

print("Valeur la plus fréquente :", frequent)