import numpy as np

print("exercice 1")

t = np.array([1, 2, 3, 4, 5])

print("type:", t.dtype)
print("dimension:", t.ndim)
print("taille:", t.size)
print("données:", t)

# ex2
print("exercice 2")

m3=np.zeros((3,3))
m4 = np.ones((4,4))
m5 = np.eye((5))
m=np.arange(1,21).reshape(4,5)

print("Matrice 3x3 de zeros:\n", m3)
print("Matrice 4x4 de uns:\n", m4)
print("Matrice identité 5x5:\n", m5)
print("Matrice de 1 à 20:\n", m)

#ex3
print("exercice 3")
tb = np.arange(1, 13)
print("Tableau 1D:\n", tb)
print("Forme:", tb.shape)

mb = tb.reshape(3, 4)
print("Matrice 3x4:\n", mb)
print("Nombre de lignes:", mb.shape)

mb1 = tb.reshape(2, 6)
print("Matrice 2x6:\n", mb1)
print("Nombre de lignes:", mb1.shape)

#ex4
print("exercice 4")
A = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
    ])

print("Matrice A premiere ligne:\n", A[0])
print("Matrice A deuxieme colonne:\n", A[:, 1])
print("les elements centre de A:\n", A[1:3, 1:3])

A[1,2] = 100

print("Matrice A apres modification:\n", A)

#ex5
print("exercice 5")
A = [1, 2, 3]
B = [4, 5, 6]

print("Addition de A et B:\n", np.add(A, B))
print("Soustraction de A et B:\n", np.subtract(A, B))
print("Multiplication de A et B:\n", np.multiply(A, B))
print("Division de A et B:\n", np.divide(A, B))
print("Produit scalaire de A et B:\n", np.dot(A, B))

#ex6
print("exercice 6")
t = np.arange(1, 11)
print("sinus:\n", np.sin(t))
print("cosinus:\n", np.cos(t))
print("exponentielle:\n", np.exp(t))
print("logarithme:\n", np.log(t))
print("racine carrée:\n", np.sqrt(t))

