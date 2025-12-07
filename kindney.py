import pandas as pd

# Read the Excel file into a dataframe
DonorPatientTable = pd.read_excel('kidney-table.xlsx')

# Access the first 5 rows of the dataframe
print(DonorPatientTable.head())