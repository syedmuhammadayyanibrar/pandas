import pandas as pd
import numpy as np

# DataFrame with Integer Index
df_int = pd.DataFrame(
    {'col': ['foo', 'bar', np.nan]},
    index=[1, 2, 3]
)

# DataFrame with String Index
df_obj = pd.DataFrame(
    {'col': [np.nan, np.nan, 'baz']},
    index=['1', '2', '3']
)

print("--- Original df_int ---")
print(df_int)
print("\n--- df_obj (Notice index is '1', '2', '3') ---")
print(df_obj)

# Attempting the update
df_int.update(df_obj)

print("\n--- Result after update (Should have 'baz' at index 3) ---")
print(df_int)

# Check if the bug exists
if pd.isna(df_int.loc[3, 'col']):
    print("\n[BUG REPRODUCED]: Index mismatch caused update to fail silently.")
else:
    print("\n[SUCCESS]: Update worked as expected.")
