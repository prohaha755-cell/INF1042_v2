import random

victoires = 0
defait = 0
egal = 0

while True:
    joueur = input("pierre, papier, ciseaux ou quitter : ")

    if joueur == "quitter":
        break

    ordinateur = random.choice(["pierre", "papier", "ciseaux"])
    print("ordinateur:", ordinateur)

    if joueur == ordinateur:
        print("egal")
        egal += 1

    elif joueur == "pierre" and ordinateur == "ciseaux" or joueur == "papier" and ordinateur == "pierre" or joueur == "ciseaux" and ordinateur == "papier":
        print("joueur gagne")
        victoires += 1

    elif joueur == "pierre" or joueur == "papier" or joueur == "ciseaux":
        print("defaite")
        defait += 1

    else:
        print("choix invalide")

print("Victoires :", victoires)
print("Defaites :", defait)
print("Egalites :", egal)