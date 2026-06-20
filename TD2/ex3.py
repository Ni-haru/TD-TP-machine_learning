import numpy as np
import pandas  as pd
import time as t

N = 1000000

df = pd.DataFrame({ "x": np.random.rand(N) })

# Version 1 : Boucle Python
t1 = t.time()

result = []
for v in df["x"]:
    result.append(v * 2)

t2 = t.time()
print(f"Time taken by loop: {t2 - t1}")

# Version 2 : Vectorisation

t3 = t.time()

df["x"] * 2

t4 = t.time()
print(f"Time taken by vectorisation: {t4 - t3}")
