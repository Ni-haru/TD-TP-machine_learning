import pandas as pd
import numpy as np

n = 1_000_000

df = pd.DataFrame({
    'A_int': np.random.randint(0, 100, size=n),
    'B_int': np.random.randint(0, 100, size=n),
    'C_float': np.random.randn(n),
    'D_float': np.random.randn(n),
    'E_obj': np.random.choice(['Alpha', 'Bravo', 'Charlie', 'Delta'], size=n)
})

print(df._mgr)

print(df.memory_usage(deep=True))