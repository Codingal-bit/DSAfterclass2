import pandas as pd
import numpy as np

data = {"Id": [1, 2, 3, 4],
        "Name": ["Pankaj", "Meghna", "David", "Lisa"],
        "Role": ["CEO", np.nan, np.nan, np.nan],
        "Salary": [100, 200, np.nan, np.nan]}
dataFrame = pd.DataFrame(data)
print(dataFrame)
print("\n")
null_datas = dataFrame.isna().sum().sum()
print(null_datas)
print("\n")
print(dataFrame.info())
print("\n")
clean_dataFrame = dataFrame.dropna()
print(clean_dataFrame)
print("\n")
filled_salary = dataFrame["Salary"].fillna(300)
print(filled_salary)
print("\n")
filled_roles = dataFrame["Role"].fillna("Worker")
print(filled_roles)