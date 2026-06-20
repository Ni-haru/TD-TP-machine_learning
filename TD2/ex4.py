import pandas as pd

pd.options.mode.copy_on_write = True

df = pd.DataFrame({ "A": [10,20,30,40] })
#Créer une vue :
view = df["A"]
print("Avant modification : view :",view)
print("DataFrame original :")
print(df)

view.iloc[0] = 999
print("Après modification : view :",view)
print("DataFrame original :")
print(df)

# 1. Que devient la vue ?
# la vue est modifiée
# 2. Le DataFrame original est-il modifié ?
#  Non, la modification de la vue ne modifie pas le DataFrame original. La vue est une copie indépendante des données, et les modifications apportées à la vue n'affectent pas le DataFrame original.
# 3. Pourquoi ?
#  CoW (Copy on Write) est une technique d'optimisation de la mémoire qui permet de différer la copie des données jusqu'à ce qu'une modification soit nécessaire. Lorsque vous créez une vue, elle partage les mêmes données que le DataFrame original. Cependant, lorsque vous modifiez la vue, CoW crée une copie des données pour la vue modifiée, laissant le DataFrame original inchangé. Cela permet d'économiser de la mémoire en évitant des copies inutiles tant que les données ne sont pas modifiées.
# 4. Quel problème historique CoW cherche-t-il à résoudre ?
# CoW cherche à résoudre le problème de la consommation excessive de mémoire lors de la création de vues ou de copies de données. Avant l'introduction de CoW, chaque fois qu'une vue était créée, une copie complète des données était effectuée, ce qui pouvait entraîner une utilisation inefficace de la mémoire, surtout pour les grands ensembles de données. CoW permet d'optimiser l'utilisation de la mémoire en différant les copies jusqu'à ce qu'elles soient réellement nécessaires, réduisant ainsi la consommation de mémoire et améliorant les performances.
# 5. Quel est l'avantage mémoire de CoW ?
# L'avantage mémoire de CoW est qu'il permet de partager les données entre les vues et le DataFrame original tant que les données ne sont pas modifiées. 
# Cela signifie que plusieurs vues peuvent coexister sans dupliquer les données, ce qui réduit considérablement la consommation de mémoire, surtout pour les grands ensembles de données. 
# Lorsque des modifications sont apportées à une vue, seule cette vue nécessite une copie des données, tandis que les autres vues et le DataFrame original restent inchangés,
#  optimisant ainsi l'utilisation de la mémoire.