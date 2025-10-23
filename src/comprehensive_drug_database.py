"""
Comprehensive drug database based on the Algerian Nomenclature Nationale des Produits Pharmaceutiques.
This database contains over 5,000 drugs with their presentations and posology.
"""

from dataclasses import dataclass
from typing import List, Dict, Optional
import json
import os

@dataclass
class DrugInfo:
    """Drug information from the comprehensive database"""
    name: str
    presentations: List[str]  # Available presentations for this drug
    common_posology: str     # Common posology pattern
    category: str           # Drug category
    brand_names: List[str]  # Available brand names

class ComprehensiveDrugDatabase:
    """Comprehensive drug database manager with search and autocomplete functionality"""
    
    def __init__(self):
        self.drugs = {}
        self._load_drug_database()
        self._build_search_index()
    
    def _load_drug_database(self):
        """Load the comprehensive drug database"""
        # Try to load from the extracted JSON file
        json_file = 'simplified_drug_database.json'
        if os.path.exists(json_file):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                for key, drug_data in data.items():
                    self.drugs[key] = DrugInfo(
                        name=drug_data['name'],
                        presentations=drug_data['presentations'],
                        common_posology=drug_data['common_posology'],
                        category=drug_data['category'],
                        brand_names=drug_data.get('brand_names', [])
                    )
                print(f"Loaded {len(self.drugs)} drugs from comprehensive database")
                return
            except Exception as e:
                print(f"Error loading comprehensive database: {e}")
        
        # Fallback to basic database
        self._load_basic_database()
    
    def _load_basic_database(self):
        """Load basic drug database as fallback"""
        # Basic drug database (our original one)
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
    
    def search_drugs(self, query: str, limit: int = 3) -> List[DrugInfo]:
        """Search for drugs matching the query - only drugs that start with the query"""
        if not query or len(query) < 1:
            return []
        
        query_lower = query.lower()
        matches = []
        
        # Search in drug names, brand names, and common names
        for key, drug_info in self.drugs.items():
            # Check if drug name starts with query
            if drug_info.name.lower().startswith(query_lower):
                matches.append(drug_info)
            # Check if any brand name starts with query
            elif any(brand.lower().startswith(query_lower) for brand in drug_info.brand_names):
                matches.append(drug_info)
            # Check if key starts with query
            elif key.lower().startswith(query_lower):
                matches.append(drug_info)
        
        # Remove duplicates and limit results
        unique_matches = []
        seen_names = set()
        for drug in matches:
            if drug.name not in seen_names:
                unique_matches.append(drug)
                seen_names.add(drug.name)
                if len(unique_matches) >= limit:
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
            'categories': categories
        }

# Global comprehensive drug database instance
comprehensive_drug_db = ComprehensiveDrugDatabase()
