import pandas as pd

# Create a DataFrame
data = {'Column1': [1, 2, 3], 'Column2': ['A', 'B', 'C']}
df = pd.DataFrame(data)

# Write DataFrame to Excel
df.to_excel('example1.xlsx', index=False)
