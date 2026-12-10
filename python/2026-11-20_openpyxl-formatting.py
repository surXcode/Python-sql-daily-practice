"""Practice: OpenPyXL formatting
Date sequence: 20 November 2026 (learning-plan order; not a historical commit claim).
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
wb = Workbook(); ws = wb.active
ws.append(["Invoice", "Total"])
for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="17365D")
wb.save("formatted.xlsx")
