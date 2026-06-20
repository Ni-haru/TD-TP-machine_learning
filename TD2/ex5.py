import pandas as pd

N = 100000
df = pd.DataFrame({
    "ville": ["Fes"] * N
    })

# Mesurer :
df.memory_usage(deep=True)

# Convertir :
df_arrow = df.convert_dtypes(
    dtype_backend="pyarrow"
    )