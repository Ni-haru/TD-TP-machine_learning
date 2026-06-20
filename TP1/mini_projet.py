import numpy as np

notes = np.random.randint(0, 21, (10, 5))

moy_etudiants = np.mean(notes, axis=1)
print("moyenne de chaque étudiant:", moy_etudiants)
print("moyenne de chaque module:", np.mean(notes, axis=0))

print("meilleure note", np.max(notes))
print("plus faible note", np.min(notes))

admis = np.where(moy_etudiants >= 10)[0]
ajournés = np.where(moy_etudiants < 10)[0]
print("les etudiants ayant la moyenne >= 10 (admis):", admis)
print("les etudiants ayant la moyenne < 10 (ajournés):", ajournés)


print("les étudiants ayant une moyenne supérieure à 16:", np.where(moy_etudiants > 16)[0])

