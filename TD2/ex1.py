import pandas as pd

df = pd.DataFrame({
    "A": [1, 2, 3, 4],
    "B": [4, 5, 6, 7],
    "C": [1.1, 2.2, 3.3, 4.4],
    "D": ["a", "b", "c","d"]
})

# 1
print(df.dtypes)

# 3 structure interne  
print(df._mgr)








