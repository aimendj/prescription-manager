#!/usr/bin/env python3
"""
Script to extract drug data from the Excel file and create a comprehensive drug database
"""

from openpyxl import load_workbook
import json
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional

@dataclass
class DrugInfo:
    """Drug information from the nomenclature"""
    name: str
    brand_name: str
    form: str
    dosage: str
    common_name: str  # International Common Name (DCI)

def extract_drug_database():
    """Extract drug data from the Excel file"""
    wb = load_workbook('NOMENCLATURE-VERSION-SEPTEMBRE-2025.xlsx')
    ws = wb['Nomenclature Septembre 2025']
    
    print("Extracting drug database from Excel file...")
    
    # Find the header row
    header_row = None
    for row in range(1, 50):
        row_text = ""
        for col in range(1, 10):
            cell_value = ws.cell(row=row, column=col).value
            if cell_value:
                row_text += str(cell_value) + " "
        
        if "DENOMINATION COMMUNE INTERNATIONALE" in row_text and "NOM DE MARQUE" in row_text:
            header_row = row
            break
    
    if not header_row:
        print("Could not find header row")
        return
    
    print(f"Found header row: {header_row}")
    
    # Extract drugs
    drugs = []
    drug_count = 0
    
    for row in range(header_row + 1, ws.max_row + 1):
        # Get the drug information
        common_name = ws.cell(row=row, column=2).value  # DENOMINATION COMMUNE INTERNATIONALE
        brand_name = ws.cell(row=row, column=3).value   # NOM DE MARQUE
        form = ws.cell(row=row, column=4).value         # FORME
        dosage = ws.cell(row=row, column=5).value        # DOSAGE
        
        # Skip empty rows
        if not common_name or not brand_name:
            continue
        
        # Create drug info
        drug = DrugInfo(
            name=brand_name,
            brand_name=brand_name,
            form=form or "",
            dosage=dosage or "",
            common_name=common_name
        )
        
        drugs.append(drug)
        drug_count += 1
        
        if drug_count % 100 == 0:
            print(f"Extracted {drug_count} drugs...")
    
    print(f"Total drugs extracted: {drug_count}")
    
    # Save to JSON file
    drugs_dict = [asdict(drug) for drug in drugs]
    
    with open('drug_database_extracted.json', 'w', encoding='utf-8') as f:
        json.dump(drugs_dict, f, ensure_ascii=False, indent=2)
    
    print("Drug database saved to 'drug_database_extracted.json'")
    
    # Show some examples
    print("\nSample drugs extracted:")
    for i, drug in enumerate(drugs[:10], 1):
        print(f"{i}. {drug.brand_name} ({drug.common_name}) - {drug.form} {drug.dosage}")
    
    # Create a simplified drug database for our prescription system
    create_simplified_database(drugs)

def create_simplified_database(drugs):
    """Create a simplified drug database for the prescription system"""
    print("\nCreating simplified drug database...")
    
    # Group drugs by common name (DCI)
    grouped_drugs = {}
    
    for drug in drugs:
        common_name = drug.common_name
        if common_name not in grouped_drugs:
            grouped_drugs[common_name] = {
                'name': common_name,
                'presentations': [],
                'brand_names': []
            }
        
        # Add presentation (form + dosage)
        presentation = f"{drug.form} {drug.dosage}".strip()
        if presentation and presentation not in grouped_drugs[common_name]['presentations']:
            grouped_drugs[common_name]['presentations'].append(presentation)
        
        # Add brand name
        if drug.brand_name not in grouped_drugs[common_name]['brand_names']:
            grouped_drugs[common_name]['brand_names'].append(drug.brand_name)
    
    # Convert to our drug database format
    simplified_drugs = {}
    
    for common_name, data in list(grouped_drugs.items())[:50]:  # Take first 50 for now
        # Create a key for our database
        key = common_name.lower().replace(' ', '_').replace('-', '_')
        
        # Generate common posology based on drug type
        posology = "Selon prescription médicale"
        if "mg" in data['presentations'][0] if data['presentations'] else "":
            posology = "1 comprimé par jour"
        elif "sirop" in data['presentations'][0].lower() if data['presentations'] else "":
            posology = "1 cuillère à café 3 fois par jour"
        elif "crème" in data['presentations'][0].lower() if data['presentations'] else "":
            posology = "Appliquer 2 fois par jour"
        
        simplified_drugs[key] = {
            'name': common_name,
            'presentations': data['presentations'][:5],  # Limit to 5 presentations
            'common_posology': posology,
            'category': 'Médicament',
            'brand_names': data['brand_names'][:3]  # Limit to 3 brand names
        }
    
    # Save simplified database
    with open('simplified_drug_database.json', 'w', encoding='utf-8') as f:
        json.dump(simplified_drugs, f, ensure_ascii=False, indent=2)
    
    print(f"Simplified database created with {len(simplified_drugs)} drugs")
    print("Saved to 'simplified_drug_database.json'")
    
    # Show some examples
    print("\nSample simplified drugs:")
    for i, (key, drug) in enumerate(list(simplified_drugs.items())[:5], 1):
        print(f"{i}. {drug['name']}")
        print(f"   Presentations: {drug['presentations']}")
        print(f"   Posology: {drug['common_posology']}")
        print()

if __name__ == "__main__":
    extract_drug_database()
