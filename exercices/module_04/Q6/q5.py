eleves_A = {"Mia", "Noah", "Liam", "Zoe"}
eleves_B = {"Zoe", "Emma", "Liam", "Olivier"}

groupe_A_seulement = eleves_A - eleves_B

deux_groupes = eleves_A & eleves_B

print("Élèves dans A seulement :", groupe_A_seulement)
print("Élèves dans les deux groupes :", deux_groupes)