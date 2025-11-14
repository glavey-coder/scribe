import openpyxl

# Create a new Excel workbook
workbook = openpyxl.Workbook()

# Select the active sheet
sheet = workbook.active

# Write data to the sheet
sheet['A1'] = 'Hello'
sheet['B1'] = 'World'
sheet['C1'] = 'Champion'
sheet['D1'] = 'of the Century'

# Save the workbook
workbook.save('example.xlsx')
