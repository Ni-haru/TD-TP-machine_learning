import numpy as np
print("exercice 8")
A = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

B = np.array([10, 20, 30])

print("Addition de A et B:\n", np.add(A, B))

#ex9
print("exercice 9")
tb = np.random.rand(100)

print("Moyenne:", np.mean(tb))
print("Médiane:", np.median(tb))
print("Variance:", np.var(tb))
print("Ecart-type:", np.std(tb))
print("Minimum:", np.min(tb))
print("Maximum:", np.max(tb))

#ex10
print("exercice 10")
A = np.array([
    [1, 2],
    [3, 4]
    ])
B = np.array([
    [5, 6],
    [7, 8]
    ])

print("Addition matricielle de A et B:\n", np.add(A, B))
print("Produit matriciel de A et B:\n", np.dot(A, B))
print("Transposée de A:\n", np.transpose(A))
print("Déterminant de A:", np.linalg.det(A))
print("Valeurs propres de A:", np.linalg.eigvals(A))
print("Inverse de A:\n", np.linalg.inv(A))

#ex11
print("exercice 11")
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

#Concaténation horizontale
concat_h = np.hstack((A, B))
print("Concaténation horizontale:\n", concat_h)

#Concaténation verticale
concat_v = np.vstack((A, B))
print("Concaténation verticale:\n", concat_v)

#ex12
print("exercice 12")

tb = np.random.randint(0, 101, 20)

print("Tableau original:\n", tb)
tb_sorted = np.sort(tb)
print("Tableau trié:\n", tb_sorted)
print("Les valeurs supérieures à 50:", tb[tb > 50])

index_paires = np.where(tb % 2 == 0)[0]
print("Indices des éléments pairs:", index_paires)

#ex13
print("exercice 13")
notes = np.array([12, 15, 8, 18, 10, 14, 16, 9])
print("Notes:", notes)
norm = (notes - np.min(notes)) / (np.max(notes) - np.min(notes))
print("Notes normalisées:", norm)
