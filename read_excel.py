#!/usr/bin/env python3
"""
Script to read and analyze the Excel file
"""

try:
    from openpyxl import load_workbook
    
    # Load the workbook
    wb = load_workbook('NOMENCLATURE-VERSION-SEPTEMBRE-2025.xlsx')
    ws = wb.active
    
    print(f"Sheet name: {ws.title}")
    print(f"Max row: {ws.max_row}")
    print(f"Max column: {ws.max_column}")
    print()
    
    # Get column headers (first row)
    headers = []
    for col in range(1, ws.max_column + 1):
        cell_value = ws.cell(row=1, column=col).value
        headers.append(cell_value)
    
    print("Column headers:")
    for i, header in enumerate(headers, 1):
        print(f"  {i}: {header}")
    print()
    
    # Show first 10 rows of data
    print("First 10 rows of data:")
    for row in range(1, min(11, ws.max_row + 1)):
        row_data = []
        for col in range(1, ws.max_column + 1):
            cell_value = ws.cell(row=row, column=col).value
            row_data.append(cell_value)
        print(f"Row {row}: {row_data}")
    
    # Show some statistics
    print(f"\nTotal rows: {ws.max_row}")
    print(f"Total columns: {ws.max_column}")
    
    # Check if this looks like a drug database
    if any('medicament' in str(header).lower() or 'drug' in str(header).lower() or 'nom' in str(header).lower() for header in headers):
        print("\nThis appears to be a drug/medication database!")
        
        # Try to find drug names
        drug_names = []
        for row in range(2, min(100, ws.max_row + 1)):  # Skip header, check first 100 rows
            for col in range(1, ws.max_column + 1):
                cell_value = ws.cell(row=row, column=col).value
                if cell_value and isinstance(cell_value, str) and len(cell_value) > 3:
                    drug_names.append(cell_value)
                    if len(drug_names) >= 10:  # Show first 10 potential drug names
                        break
            if len(drug_names) >= 10:
                break
        
        print("\nPotential drug names found:")
        for i, name in enumerate(drug_names[:10], 1):
            print(f"  {i}: {name}")

except ImportError:
    print("openpyxl not installed. Installing...")
    import subprocess
    subprocess.run(['pip3', 'install', 'openpyxl'])
    print("Please run the script again after installation.")
except Exception as e:
    print(f"Error reading Excel file: {e}")
