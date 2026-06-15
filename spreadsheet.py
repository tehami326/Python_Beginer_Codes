import openpyxl as xl

wb = xl.load_workbook(r"C:\Users\muham\Downloads\transaction.xlsx")
sheet = wb["Sheet1"]

cell = sheet.cell(1,1)
print(cell.value)