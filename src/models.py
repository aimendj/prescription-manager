from dataclasses import dataclass
from typing import List
from datetime import datetime

@dataclass
class Patient:
    """Patient information model"""
    first_name: str
    last_name: str
    date_of_birth: str
    address: str
    phone: str
    insurance_number: str = ""

@dataclass
class Drug:
    """Drug information model"""
    name: str
    presentation: str  # e.g., "Tablets 500mg", "Syrup 100ml"
    posology: str      # e.g., "1 tablet twice daily"
    duration: str      # e.g., "7 days", "2 weeks"
    quantity: int = 1

@dataclass
class Prescription:
    """Prescription model containing patient and drugs"""
    patient: Patient
    drugs: List[Drug]
    prescription_date: datetime
    doctor_name: str
    doctor_signature: str = ""
    
    def add_drug(self, drug: Drug):
        """Add a drug to the prescription"""
        self.drugs.append(drug)
    
    def remove_drug(self, index: int):
        """Remove a drug from the prescription by index"""
        if 0 <= index < len(self.drugs):
            self.drugs.pop(index)
    
    def get_total_drugs(self) -> int:
        """Get total number of drugs in prescription"""
        return len(self.drugs)
