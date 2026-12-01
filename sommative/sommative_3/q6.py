# Liste des achats
achats = [
    ("Liam", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Speed Zone", "PlayStation", 49.99),
    ("Liam", "Pixel Quest", "Switch", 39.99),
    ("Noah", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Sky Builder", "PC", 29.99),
    ("Olivia", "Speed Zone", "Xbox", 54.99),
    ("Liam", "Sky Builder", "PC", 29.99),
    ("Noah", "Pixel Quest", "Switch", 39.99)
]


for achat in achats:
    nom, jeu, plateforme, prix = achat
    print(nom, "-", jeu, "-", plateforme, "-", prix, "$")


jeux = set()
plateformes = set()

for achat in achats:
    jeux.add(achat[1])
    plateformes.add(achat[2])

print("Jeux uniques :", jeux)
print("Plateformes uniques :", plateformes)

# Calculer le montant total
total = 0

for achat in achats:
    total += achat[3]

print("Montant total dépensé :", total, "$")


depenses = {}

for achat in achats:
    nom = achat[0]
    prix = achat[3]

    if nom in depenses:
        depenses[nom] += prix
    else:
        depenses[nom] = prix

print("Dépenses par client :", depenses)


client_max = ""

for client in depenses:
    if client_max == "" or depenses[client] > depenses[client_max]:
        client_max = client

print("Client qui a dépensé le plus :", client_max)


nombre_jeux = {}

for achat in achats:
    jeu = achat[1]

    if jeu in nombre_jeux:
        nombre_jeux[jeu] += 1
    else:
        nombre_jeux[jeu] = 1

print("Nombre d'achats par jeu :", nombre_jeux)


print("Achats sur PC :")

for achat in achats:
    if achat[2] == "PC":
        print(achat)


maximum = 0

for jeu in nombre_jeux:
    if nombre_jeux[jeu] > maximum:
        maximum = nombre_jeux[jeu]

print("Jeux les plus achetés :")

for jeu in nombre_jeux:
    if nombre_jeux[jeu] == maximum:
        print(jeu)


print("----- RÉSUMÉ FINAL -----")
print("Nombre total d'achats :", len(achats))
print("Jeux uniques :", jeux)
print("Plateformes uniques :", plateformes)
print("Client qui a dépensé le plus :", client_max)
print("Jeux les plus achetés :")

for jeu in nombre_jeux:
    if nombre_jeux[jeu] == maximum:
        print(jeu)