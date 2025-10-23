"""
Drug database with common medications and their presentations.
This database contains frequently prescribed drugs with their standard presentations.
"""

from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class DrugInfo:
    """Drug information from database"""
    name: str
    presentations: List[str]  # Available presentations for this drug
    common_posology: str     # Common posology pattern
    category: str           # Drug category (e.g., "Analgesic", "Antibiotic")

# Drug database with common medications in French
DRUG_DATABASE = {
    # Analgésiques
    "paracetamol": DrugInfo(
        name="Paracétamol",
        presentations=["Comprimés 500mg", "Comprimés 1000mg", "Sirop 250mg/5ml", "Suppositoires 500mg"],
        common_posology="1 comprimé toutes les 6-8 heures",
        category="Analgésique"
    ),
    "ibuprofen": DrugInfo(
        name="Ibuprofène",
        presentations=["Comprimés 200mg", "Comprimés 400mg", "Gel 5%", "Sirop 100mg/5ml"],
        common_posology="1 comprimé toutes les 8 heures",
        category="Analgésique"
    ),
    "aspirin": DrugInfo(
        name="Aspirine",
        presentations=["Comprimés 100mg", "Comprimés 300mg", "Comprimés 500mg"],
        common_posology="1 comprimé par jour",
        category="Analgésique"
    ),
    "tramadol": DrugInfo(
        name="Tramadol",
        presentations=["Gélules 50mg", "Comprimés 100mg", "Injectable 50mg/ml"],
        common_posology="1 gélule toutes les 8 heures",
        category="Analgésique"
    ),
    
    # Antibiotiques
    "amoxicillin": DrugInfo(
        name="Amoxicilline",
        presentations=["Gélules 250mg", "Gélules 500mg", "Sirop 250mg/5ml", "Injectable 1g"],
        common_posology="1 gélule toutes les 8 heures",
        category="Antibiotique"
    ),
    "azithromycin": DrugInfo(
        name="Azithromycine",
        presentations=["Comprimés 250mg", "Comprimés 500mg", "Sirop 200mg/5ml"],
        common_posology="1 comprimé par jour pendant 3 jours",
        category="Antibiotique"
    ),
    "ciprofloxacin": DrugInfo(
        name="Ciprofloxacine",
        presentations=["Comprimés 250mg", "Comprimés 500mg", "Injectable 200mg/100ml"],
        common_posology="1 comprimé toutes les 12 heures",
        category="Antibiotique"
    ),
    "doxycycline": DrugInfo(
        name="Doxycycline",
        presentations=["Gélules 100mg", "Comprimés 200mg"],
        common_posology="1 gélule toutes les 12 heures",
        category="Antibiotique"
    ),
    
    # Cardiovasculaire
    "metoprolol": DrugInfo(
        name="Métoprolol",
        presentations=["Comprimés 25mg", "Comprimés 50mg", "Comprimés 100mg"],
        common_posology="1 comprimé par jour",
        category="Cardiovasculaire"
    ),
    "amlodipine": DrugInfo(
        name="Amlodipine",
        presentations=["Comprimés 5mg", "Comprimés 10mg"],
        common_posology="1 comprimé par jour",
        category="Cardiovasculaire"
    ),
    "lisinopril": DrugInfo(
        name="Lisinopril",
        presentations=["Comprimés 5mg", "Comprimés 10mg", "Comprimés 20mg"],
        common_posology="1 comprimé par jour",
        category="Cardiovasculaire"
    ),
    
    # Gastro-intestinal
    "omeprazole": DrugInfo(
        name="Oméprazole",
        presentations=["Gélules 20mg", "Gélules 40mg"],
        common_posology="1 gélule par jour",
        category="Gastro-intestinal"
    ),
    "ranitidine": DrugInfo(
        name="Ranitidine",
        presentations=["Comprimés 150mg", "Comprimés 300mg", "Sirop 75mg/5ml"],
        common_posology="1 comprimé toutes les 12 heures",
        category="Gastro-intestinal"
    ),
    "loperamide": DrugInfo(
        name="Lopéramide",
        presentations=["Gélules 2mg", "Sirop 1mg/5ml"],
        common_posology="2 gélules initialement, puis 1 après chaque selles liquides",
        category="Gastro-intestinal"
    ),
    
    # Respiratoire
    "salbutamol": DrugInfo(
        name="Salbutamol",
        presentations=["Inhalateur 100mcg", "Comprimés 4mg", "Sirop 2mg/5ml"],
        common_posology="2 bouffées si nécessaire",
        category="Respiratoire"
    ),
    "prednisolone": DrugInfo(
        name="Prednisolone",
        presentations=["Comprimés 5mg", "Comprimés 20mg", "Sirop 5mg/5ml"],
        common_posology="1 comprimé par jour",
        category="Respiratoire"
    ),
    
    # Neurologique
    "diazepam": DrugInfo(
        name="Diazépam",
        presentations=["Comprimés 5mg", "Comprimés 10mg", "Injectable 5mg/ml"],
        common_posology="1 comprimé si nécessaire",
        category="Neurologique"
    ),
    "lorazepam": DrugInfo(
        name="Lorazépam",
        presentations=["Comprimés 1mg", "Comprimés 2.5mg"],
        common_posology="1 comprimé si nécessaire",
        category="Neurologique"
    ),
    
    # Dermatologique
    "hydrocortisone": DrugInfo(
        name="Hydrocortisone",
        presentations=["Crème 1%", "Pommade 1%", "Comprimés 20mg"],
        common_posology="Appliquer deux fois par jour",
        category="Dermatologique"
    ),
    "clotrimazole": DrugInfo(
        name="Clotrimazole",
        presentations=["Crème 1%", "Comprimés vaginaux 100mg"],
        common_posology="Appliquer deux fois par jour",
        category="Dermatologique"
    ),
    
    # Vitamines et Compléments
    "vitamin_d": DrugInfo(
        name="Vitamine D",
        presentations=["Gélules 1000 UI", "Gélules 2000 UI", "Gouttes 400 UI/ml"],
        common_posology="1 gélule par jour",
        category="Vitamine"
    ),
    "calcium": DrugInfo(
        name="Calcium",
        presentations=["Comprimés 500mg", "Comprimés 1000mg", "Sirop 200mg/5ml"],
        common_posology="1 comprimé deux fois par jour",
        category="Vitamine"
    ),
    "iron": DrugInfo(
        name="Fer",
        presentations=["Comprimés 100mg", "Sirop 50mg/5ml", "Injectable 50mg/ml"],
        common_posology="1 comprimé par jour",
        category="Vitamine"
    )
}

class DrugDatabase:
    """Drug database manager with search and autocomplete functionality"""
    
    def __init__(self):
        self.drugs = DRUG_DATABASE
        self._build_search_index()
    
    def _build_search_index(self):
        """Build search index for faster lookups"""
        self.search_index = {}
        for key, drug_info in self.drugs.items():
            # Add exact name
            self.search_index[drug_info.name.lower()] = drug_info
            # Add key
            self.search_index[key.lower()] = drug_info
            # Add partial matches
            words = drug_info.name.lower().split()
            for word in words:
                if len(word) > 2:  # Only index words longer than 2 characters
                    self.search_index[word] = drug_info
            # Add French search terms
            if key == "paracetamol":
                self.search_index["paracetamol"] = drug_info
                self.search_index["paracétamol"] = drug_info
            elif key == "ibuprofen":
                self.search_index["ibuprofen"] = drug_info
                self.search_index["ibuprofène"] = drug_info
    
    def search_drugs(self, query: str, limit: int = 3) -> List[DrugInfo]:
        """Search for drugs matching the query - only drugs that start with the query"""
        if not query or len(query) < 1:
            return []
        
        query_lower = query.lower()
        matches = []
        
        # Only match drugs that start with the query
        for key, drug_info in self.drugs.items():
            # Check if drug name starts with query
            if drug_info.name.lower().startswith(query_lower):
                matches.append(drug_info)
            # Also check if the key starts with query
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
        
        # Try partial match
        for key, drug_info in self.drugs.items():
            if drug_name_lower in key.lower() or drug_name_lower in drug_info.name.lower():
                return drug_info
        
        return None
    
    def get_all_drugs(self) -> List[DrugInfo]:
        """Get all drugs in the database"""
        return list(self.drugs.values())
    
    def get_drugs_by_category(self, category: str) -> List[DrugInfo]:
        """Get drugs by category"""
        return [drug for drug in self.drugs.values() if drug.category.lower() == category.lower()]

# Global drug database instance
drug_db = DrugDatabase()
