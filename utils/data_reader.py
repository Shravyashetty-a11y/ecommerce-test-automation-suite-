"""
Data reader utility for loading test data from Excel (.xlsx) files.
"""

from openpyxl import load_workbook


def read_excel_data(file_path: str, sheet_name: str = "Sheet1") -> list[dict]:
    """
    Reads an Excel sheet and returns a list of dictionaries,
    using the first row as column headers.
    """
    workbook = load_workbook(filename=file_path, read_only=True, data_only=True)
    sheet = workbook[sheet_name]
    rows = list(sheet.iter_rows(values_only=True))
    workbook.close()

    if len(rows) < 2:
        return []

    headers = [str(h).strip() for h in rows[0]]
    return [
        {headers[i]: str(row[i]) if row[i] is not None else "" for i in range(len(headers))}
        for row in rows[1:]
    ]
