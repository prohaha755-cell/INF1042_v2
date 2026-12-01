import random

eleves = {
    "Alexandre", "Lorenzo", "Yonas", "Sebastian",
    "Liam", "Joshua", "Ben", "Hansel", "Elisee",
    "Verlaine", "Miguel", "Roman", "Edwin", "Alexander"
}

while len(eleves) > 0:

    liste = list(eleves)

    nom = random.choice(liste)

    print(nom)

    eleves.remove(nom)