from . import DataGen
import openpyxl

def dataGenerator():
    wb=openpyxl.load_workbook("/home/muhammadsalman/ss.xlsx",)
    sheet=wb["Sheet1"]
    data=[]

    for row in range(1,sheet.max_row+1):
        username=sheet.cell(row=row,column=1).value
        email=sheet.cell(row=row,column=2).value
        data.append([username,email])
    return data

