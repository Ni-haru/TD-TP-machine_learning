import numpy as np

jours = 365
moy = 25
ecart = 5

# la température moyenne annuelle
temp = np.random.normal(moy, ecart, jours)
print("Températures moyennes quotidiennes:\n", temp)
# 2. le nombre de jours > 30°C
jours_chauds = np.sum(temp > 30)
print("Nombre de jours > 30°C:", jours_chauds)

# 3. le nombre de jours < 15°C
jours_froids = np.sum(temp < 15)
print("Nombre de jours < 15°C:", jours_froids)