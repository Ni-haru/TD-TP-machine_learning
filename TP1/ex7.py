import time
import numpy as np

n = 1000000

liste1 = list(range(n))
liste2 = list(range(n))

debut = time.time()

resultat = []
for i in range(n):
    resultat.append(liste1[i] + liste2[i])

fin = time.time()

print("Temps avec les listes Python :", fin - debut, "s")

tab1 = np.arange(n)
tab2 = np.arange(n)

debut1 = time.time()

resultat = tab1 + tab2

fin1 = time.time()

print("Temps avec NumPy :", fin1 - debut1, "s")

print("Numpy faster with", (fin - debut) / (fin1 - debut1), "times")