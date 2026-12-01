
eleves = [
    {
        "nom": "Ava",
        "niveau": 12,
        "activites": ["programmation", "robotique", "mathématiques"]
    },
    {
        "nom": "Noah",
        "niveau": 11,
        "activites": ["robotique", "sport"]
    },
    {
        "nom": "Mia",
        "niveau": 12,
        "activites": ["programmation", "robotique", "mathématiques", "sport"]
    },
    {
        "nom": "Liam",
        "niveau": 10,
        "activites": ["robotique"]
    }
]


print("Noms des élèves :")

for eleve in eleves:
    print(eleve["nom"])


print("Élèves de 12e année :")

for eleve in eleves:
    if eleve["niveau"] == 12:
        print(eleve["nom"])


activites = set()

for eleve in eleves:
    for activite in eleve["activites"]:
        activites.add(activite)

print("Activités uniques :", activites)


plus_activites = eleves[0]

for eleve in eleves:
    if len(eleve["activites"]) > len(plus_activites["activites"]):
        plus_activites = eleve

print("Élève avec le plus d'activités :", plus_activites["nom"])


nombre = 0

for eleve in eleves:
    if "robotique" in eleve["activites"]:
        nombre += 1

print("Élèves en robotique :", nombre)