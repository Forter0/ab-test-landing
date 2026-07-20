import numpy as np
import pandas as pd

np.random.seed(42)

# Версия A: базовый лендинг
time_a = np.random.normal(loc=45, scale=15, size=200).clip(5, 120)
# Версия B: новый лендинг (эффект +10 сек)
time_b = np.random.normal(loc=55, scale=16, size=200).clip(5, 120)

pd.DataFrame({'time_seconds': time_a}).to_csv('data/landing_a.csv', index=False)
pd.DataFrame({'time_seconds': time_b}).to_csv('data/landing_b.csv', index=False)

print("Данные успешно сгенерированы.")