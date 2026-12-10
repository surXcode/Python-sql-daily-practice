"""Practice: OpenPyXL workbook
Date sequence: 18 November 2026 (learning-plan order; not a historical commit claim).
"""

from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws.title = "Summary"
ws.append(["Invoice", "Total"])
ws.append(["A1", 500])
wb.save("summary.xlsx")
