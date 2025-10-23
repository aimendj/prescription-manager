#!/usr/bin/env python3
"""
Script to find drug data in the Excel file
"""

from openpyxl import load_workbook

def find_drug_data():
    wb = load_workbook('NOMENCLATURE-VERSION-SEPTEMBRE-2025.xlsx')
    
    print("=== ANALYZING ALL SHEETS ===")
    
    for sheet_name in wb.sheetnames:
        print(f"\n--- SHEET: {sheet_name} ---")
        ws = wb[sheet_name]
        
        # Find the actual data section (skip headers)
        data_start_row = None
        for row in range(1, min(100, ws.max_row + 1)):
            # Look for a row that has multiple non-empty cells
            non_empty_count = 0
            for col in range(1, ws.max_column + 1):
                cell_value = ws.cell(row=row, column=col).value
                if cell_value and str(cell_value).strip():
                    non_empty_count += 1
            
            if non_empty_count >= 3:  # Found a row with at least 3 non-empty cells
                data_start_row = row
                break
        
        if data_start_row:
            print(f"Data starts at row: {data_start_row}")
            
            # Get headers from the data start row
            headers = []
            for col in range(1, ws.max_column + 1):
                cell_value = ws.cell(row=data_start_row, column=col).value
                headers.append(str(cell_value) if cell_value else "")
            
            print("Headers:")
            for i, header in enumerate(headers, 1):
                if header.strip():
                    print(f"  Column {i}: {header}")
            
            # Look for drug names in the data
            print(f"\nFirst 10 rows of data:")
            drug_names = []
            for row in range(data_start_row + 1, min(data_start_row + 11, ws.max_row + 1)):
                row_data = []
                for col in range(1, ws.max_column + 1):
                    cell_value = ws.cell(row=row, column=col).value
                    if cell_value:
                        cell_str = str(cell_value).strip()
                        row_data.append(cell_str[:40])  # Truncate long values
                        
                        # Collect potential drug names (longer than 3 characters)
                        if len(cell_str) > 3 and any(keyword in cell_str.lower() for keyword in ['mg', 'g', 'ml', 'comprimé', 'gélule', 'sirop', 'crème', 'pommade']):
                            drug_names.append(cell_str)
                    else:
                        row_data.append("")
                
                print(f"Row {row}: {row_data}")
            
            # Show some potential drug names found
            if drug_names:
                print(f"\nPotential drug names found in {sheet_name}:")
                for i, name in enumerate(drug_names[:10], 1):
                    print(f"  {i}: {name}")
        else:
            print("No structured data found in this sheet")
    
    # Try to find the main drug database sheet
    print(f"\n=== LOOKING FOR MAIN DRUG DATABASE ===")
    
    main_sheet = wb['Nomenclature Septembre 2025']
    
    # Look for a row that might contain column headers for drugs
    for row in range(1, min(200, main_sheet.max_row + 1)):
        row_text = ""
        for col in range(1, min(10, main_sheet.max_column + 1)):
            cell_value = main_sheet.cell(row=row, column=col).value
            if cell_value:
                row_text += str(cell_value) + " "
        
        # Look for rows that might contain drug information
        if any(keyword in row_text.lower() for keyword in ['denomination', 'specialite', 'medicament', 'produit', 'nom', 'libelle']):
            print(f"Found potential header row {row}: {row_text.strip()}")
            
            # Show the next few rows to see if they contain drug data
            print(f"Next 5 rows after potential header:")
            for next_row in range(row + 1, min(row + 6, main_sheet.max_row + 1)):
                next_row_data = []
                for col in range(1, min(10, main_sheet.max_column + 1)):
                    cell_value = main_sheet.cell(row=next_row, column=col).value
                    if cell_value:
                        next_row_data.append(str(cell_value)[:30])
                    else:
                        next_row_data.append("")
                print(f"  Row {next_row}: {next_row_data}")

if __name__ == "__main__":
    find_drug_data()
