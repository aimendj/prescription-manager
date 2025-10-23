"""
Runtime drug database that reads Excel files dynamically.
This allows the executable to read drug data from external files.
"""

from dataclasses import dataclass
from typing import List, Dict, Optional
import os
import sys
from pathlib import Path

# Try to import pandas for CSV reading, install if not available
try:
    import pandas as pd
except ImportError:
    print("Installing pandas for CSV file reading...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pandas"])
    import pandas as pd

@dataclass
class DrugInfo:
    """Drug information from the runtime database"""
    name: str
    presentations: List[str]
    common_posology: str
    category: str
    brand_names: List[str]

class RuntimeDrugDatabase:
    """Runtime drug database that reads from Excel files"""
    
    def __init__(self):
        self.drugs = {}
        self.excel_file_path = None
        self._load_drug_database()
        self._build_search_index()
    
    def _get_excel_file_path(self):
        """Get the path to the Excel file relative to the executable"""
        # Get the directory where the executable is located
        if getattr(sys, 'frozen', False):
            # Running as compiled executable
            exe_dir = Path(sys.executable).parent
        else:
            # Running as script
            exe_dir = Path(__file__).parent.parent
        
        # Look for the specific CSV file
        csv_file = 'LISTE_MEDICAMENTS_ORDONNANCE.csv'
        csv_path = exe_dir / csv_file
        
        if csv_path.exists():
            return str(csv_path)
        
        return None
    
    def _load_drug_database(self):
        """Load drug database from CSV file - REQUIRED"""
        self.excel_file_path = self._get_excel_file_path()
        
        if not self.excel_file_path:
            raise FileNotFoundError(
                "LISTE_MEDICAMENTS_ORDONNANCE.csv not found in executable directory. "
                "Please ensure the CSV file is in the same directory as the executable."
            )
        
        try:
            print(f"Loading drug database from: {self.excel_file_path}")
            self._load_from_csv()
        except Exception as e:
            raise Exception(f"Error loading CSV file: {e}")
    
    def _load_from_csv(self):
        """Load drug database from CSV file"""
        # Read CSV file
        df = pd.read_csv(self.excel_file_path, encoding='utf-8')
        
        print(f"CSV file loaded: {len(df)} rows")
        print(f"Columns: {list(df.columns)}")
        
        # Find the correct columns (case-insensitive)
        columns = df.columns.str.lower()
        
        # Map column names
        common_name_col = None
        brand_name_col = None
        form_col = None
        dosage_col = None
        
        for i, col in enumerate(columns):
            if 'denomination' in col and 'commune' in col and 'internationale' in col:
                common_name_col = df.columns[i]
            elif 'nom' in col and 'marque' in col:
                brand_name_col = df.columns[i]
            elif 'forme' in col:
                form_col = df.columns[i]
            elif 'dosage' in col:
                dosage_col = df.columns[i]
        
        if not common_name_col or not brand_name_col:
            raise Exception("Could not find required columns in CSV file")
        
        print(f"Using columns: {common_name_col}, {brand_name_col}, {form_col}, {dosage_col}")
        
        # Extract all drugs from CSV
        drug_count = 0
        
        for index, row in df.iterrows():
            # Get the drug information
            common_name = row[common_name_col] if pd.notna(row[common_name_col]) else None
            brand_name = row[brand_name_col] if pd.notna(row[brand_name_col]) else None
            form = row[form_col] if form_col and pd.notna(row[form_col]) else None
            dosage = row[dosage_col] if dosage_col and pd.notna(row[dosage_col]) else None
            
            # Skip empty rows
            if not common_name or not brand_name:
                continue
            
            # Create drug info
            drug_key = str(common_name).lower().replace(' ', '_').replace('-', '_')
            
            # Generate presentations
            presentations = []
            if form and dosage:
                presentations.append(f"{form} {dosage}")
            elif form:
                presentations.append(str(form))
            elif dosage:
                presentations.append(str(dosage))
            
            # Generate common posology
            posology = "Selon prescription médicale"
            if dosage and "mg" in str(dosage).lower():
                posology = "1 comprimé par jour"
            elif form and "sirop" in str(form).lower():
                posology = "1 cuillère à café 3 fois par jour"
            elif form and "crème" in str(form).lower():
                posology = "Appliquer 2 fois par jour"
            
            drug = DrugInfo(
                name=str(common_name),
                presentations=presentations,
                common_posology=posology,
                category="Médicament",
                brand_names=[str(brand_name)] if brand_name else []
            )
            
            self.drugs[drug_key] = drug
            drug_count += 1
        
        print(f"Loaded {drug_count} drugs from CSV file")
    
    def _load_basic_database(self):
        """Load basic drug database as fallback"""
        basic_drugs = {
            "paracetamol": DrugInfo(
                name="Paracétamol",
                presentations=["Comprimés 500mg", "Comprimés 1000mg", "Sirop 250mg/5ml", "Suppositoires 500mg"],
                common_posology="1 comprimé toutes les 6-8 heures",
                category="Analgésique",
                brand_names=["Doliprane", "Efferalgan"]
            ),
            "ibuprofen": DrugInfo(
                name="Ibuprofène",
                presentations=["Comprimés 200mg", "Comprimés 400mg", "Gel 5%", "Sirop 100mg/5ml"],
                common_posology="1 comprimé toutes les 8 heures",
                category="Analgésique",
                brand_names=["Advil", "Nurofen"]
            ),
            "aspirin": DrugInfo(
                name="Aspirine",
                presentations=["Comprimés 100mg", "Comprimés 300mg", "Comprimés 500mg"],
                common_posology="1 comprimé par jour",
                category="Analgésique",
                brand_names=["Aspégic"]
            ),
            "amoxicillin": DrugInfo(
                name="Amoxicilline",
                presentations=["Gélules 250mg", "Gélules 500mg", "Sirop 250mg/5ml", "Injectable 1g"],
                common_posology="1 gélule toutes les 8 heures",
                category="Antibiotique",
                brand_names=["Clamoxyl", "Amoxil"]
            ),
            "metoprolol": DrugInfo(
                name="Métoprolol",
                presentations=["Comprimés 25mg", "Comprimés 50mg", "Comprimés 100mg"],
                common_posology="1 comprimé par jour",
                category="Cardiovasculaire",
                brand_names=["Lopressor", "Toprol"]
            )
        }
        
        self.drugs = basic_drugs
        print(f"Loaded {len(self.drugs)} drugs from basic database")
    
    def _build_search_index(self):
        """Build search index for faster lookups"""
        self.search_index = {}
        for key, drug_info in self.drugs.items():
            # Add exact name
            self.search_index[drug_info.name.lower()] = drug_info
            # Add key
            self.search_index[key.lower()] = drug_info
            # Add brand names
            for brand_name in drug_info.brand_names:
                self.search_index[brand_name.lower()] = drug_info
            # Add partial matches
            words = drug_info.name.lower().split()
            for word in words:
                if len(word) > 2:  # Only index words longer than 2 characters
                    self.search_index[word] = drug_info
    
    def search_drugs(self, query: str, limit: int = None) -> List[DrugInfo]:
        """Search for drugs matching the query"""
        if not query or len(query) < 1:
            return []
        
        query_lower = query.lower()
        exact_matches = []  # Drugs that start with the query
        brand_matches = []  # Drugs with brand names that start with the query
        
        # Search in drug names first (exact matches)
        for key, drug_info in self.drugs.items():
            # Check if drug name starts with query (highest priority)
            if drug_info.name.lower().startswith(query_lower):
                exact_matches.append(drug_info)
            # Check if key starts with query (second priority)
            elif key.lower().startswith(query_lower):
                exact_matches.append(drug_info)
        
        # Sort exact matches alphabetically
        exact_matches.sort(key=lambda drug: drug.name.lower())
        
        # If we have enough exact matches, return them
        if limit is None or len(exact_matches) >= limit:
            # Remove duplicates
            unique_matches = []
            seen_names = set()
            for drug in exact_matches:
                if drug.name not in seen_names:
                    unique_matches.append(drug)
                    seen_names.add(drug.name)
                    if limit is not None and len(unique_matches) >= limit:
                        break
            return unique_matches
        
        # If not enough exact matches, add brand name matches
        for key, drug_info in self.drugs.items():
            # Check if any brand name starts with query (lower priority)
            if any(brand.lower().startswith(query_lower) for brand in drug_info.brand_names):
                brand_matches.append(drug_info)
        
        # Sort brand matches alphabetically
        brand_matches.sort(key=lambda drug: drug.name.lower())
        
        # Combine exact matches and brand matches
        all_matches = exact_matches + brand_matches
        
        # Remove duplicates
        unique_matches = []
        seen_names = set()
        for drug in all_matches:
            if drug.name not in seen_names:
                unique_matches.append(drug)
                seen_names.add(drug.name)
                if limit is not None and len(unique_matches) >= limit:
                    break
        
        return unique_matches
    
    def get_drug_info(self, drug_name: str) -> Optional[DrugInfo]:
        """Get drug information by name"""
        drug_name_lower = drug_name.lower()
        
        # Try exact match first
        for key, drug_info in self.drugs.items():
            if drug_info.name.lower() == drug_name_lower or key.lower() == drug_name_lower:
                return drug_info
            # Check brand names
            if any(brand.lower() == drug_name_lower for brand in drug_info.brand_names):
                return drug_info
        
        # Try partial match
        for key, drug_info in self.drugs.items():
            if drug_name_lower in key.lower() or drug_name_lower in drug_info.name.lower():
                return drug_info
            # Check brand names
            if any(drug_name_lower in brand.lower() for brand in drug_info.brand_names):
                return drug_info
        
        return None
    
    def get_all_drugs(self) -> List[DrugInfo]:
        """Get all drugs in the database"""
        return list(self.drugs.values())
    
    def get_drugs_by_category(self, category: str) -> List[DrugInfo]:
        """Get drugs by category"""
        return [drug for drug in self.drugs.values() if drug.category.lower() == category.lower()]
    
    def get_database_stats(self) -> Dict:
        """Get database statistics"""
        total_drugs = len(self.drugs)
        total_presentations = sum(len(drug.presentations) for drug in self.drugs.values())
        total_brands = sum(len(drug.brand_names) for drug in self.drugs.values())
        
        categories = {}
        for drug in self.drugs.values():
            category = drug.category
            categories[category] = categories.get(category, 0) + 1
        
        return {
            'total_drugs': total_drugs,
            'total_presentations': total_presentations,
            'total_brands': total_brands,
            'categories': categories,
            'excel_file': self.excel_file_path
        }
    
    def reload_database(self):
        """Reload the database from Excel file"""
        print("Reloading drug database...")
        self.drugs = {}
        self._load_drug_database()
        self._build_search_index()
        print("Database reloaded successfully")

# Global runtime drug database instance
drug_db = RuntimeDrugDatabase()
