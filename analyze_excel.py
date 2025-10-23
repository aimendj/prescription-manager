#!/usr/bin/env python3
"""
Script to analyze the Excel file structure and find drug data
"""

from openpyxl import load_workbook

def analyze_excel():
    wb = load_workbook('NOMENCLATURE-VERSION-SEPTEMBRE-2025.xlsx')
    ws = wb.active
    
    print(f"Sheet name: {ws.title}")
    print(f"Total rows: {ws.max_row}")
    print(f"Total columns: {ws.max_column}")
    print()
    
    # Find the first row with actual data (not None values)
    data_start_row = None
    for row in range(1, min(50, ws.max_row + 1)):
        row_has_data = False
        for col in range(1, ws.max_column + 1):
            cell_value = ws.cell(row=row, column=col).value
            if cell_value is not None and str(cell_value).strip():
                row_has_data = True
                break
        
        if row_has_data:
            data_start_row = row
            break
    
    if data_start_row:
        print(f"Data starts at row: {data_start_row}")
        
        # Get the header row (first row with data)
        headers = []
        for col in range(1, ws.max_column + 1):
            cell_value = ws.cell(row=data_start_row, column=col).value
            headers.append(cell_value)
        
        print("\nHeaders:")
        for i, header in enumerate(headers, 1):
            if header:
                print(f"  Column {i}: {header}")
        
        # Show first few rows of actual data
        print(f"\nFirst 5 rows of data (starting from row {data_start_row}):")
        for row in range(data_start_row, min(data_start_row + 6, ws.max_row + 1)):
            row_data = []
            for col in range(1, ws.max_column + 1):
                cell_value = ws.cell(row=row, column=col).value
                if cell_value:
                    row_data.append(str(cell_value)[:50])  # Truncate long values
                else:
                    row_data.append("")
            print(f"Row {row}: {row_data}")
        
        # Look for drug-related columns
        drug_columns = []
        for i, header in enumerate(headers):
            if header and any(keyword in str(header).lower() for keyword in ['medicament', 'drug', 'nom', 'denomination', 'produit', 'specialite']):
                drug_columns.append((i + 1, header))
        
        if drug_columns:
            print(f"\nPotential drug-related columns:")
            for col_num, header in drug_columns:
                print(f"  Column {col_num}: {header}")
                
                # Show some sample values from this column
                print(f"    Sample values:")
                for row in range(data_start_row + 1, min(data_start_row + 11, ws.max_row + 1)):
                    cell_value = ws.cell(row=row, column=col_num).value
                    if cell_value:
                        print(f"      Row {row}: {cell_value}")
    else:
        print("No data found in the Excel file")
    
    # Check if there are multiple sheets
    print(f"\nAll sheets in workbook:")
    for sheet_name in wb.sheetnames:
        print(f"  - {sheet_name}")
    
    # If there are multiple sheets, check the others
    if len(wb.sheetnames) > 1:
        for sheet_name in wb.sheetnames[1:]:  # Skip the first sheet we already checked
            print(f"\nAnalyzing sheet: {sheet_name}")
            ws2 = wb[sheet_name]
            print(f"  Rows: {ws2.max_row}, Columns: {ws2.max_column}")
            
            # Check first few rows
            for row in range(1, min(6, ws2.max_row + 1)):
                row_data = []
                for col in range(1, min(6, ws2.max_column + 1)):  # Check first 5 columns
                    cell_value = ws2.cell(row=row, column=col).value
                    if cell_value:
                        row_data.append(str(cell_value)[:30])
                    else:
                        row_data.append("")
                print(f"  Row {row}: {row_data}")

if __name__ == "__main__":
    analyze_excel()
