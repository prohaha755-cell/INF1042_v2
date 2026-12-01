
inventaire = {
    "stylos": 24,
    "cahiers": 15,
    "gommes": 10
}


print("Cahiers :", inventaire["cahiers"])


inventaire["marqueurs"] = 18


inventaire["stylos"] = 30


del inventaire["gommes"]


for produit in inventaire:
    print(produit, ":", inventaire[produit])


total = sum(inventaire.values())

print("Total des articles :", total)