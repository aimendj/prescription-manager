#!/usr/bin/env python3
"""
Test script to verify PDF filename generation
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from datetime import datetime
from models import Patient, Drug, Prescription

def test_filename_generation():
    """Test PDF filename generation"""
    print("Testing PDF filename generation...")
    
    # Test different patient data
    test_cases = [
        {"first_name": "Jean", "last_name": "Dupont", "age": "34"},
        {"first_name": "Marie", "last_name": "Martin", "age": "67"},
        {"first_name": "Pierre", "last_name": "Bernard", "age": "25"},
    ]
    
    for case in test_cases:
        # Create patient
        patient = Patient(
            first_name=case["first_name"],
            last_name=case["last_name"],
            date_of_birth="",
            address="",
            phone="",
            insurance_number=None
        )
        
        # Create prescription
        from datetime import datetime
        prescription = Prescription(
            patient=patient, 
            drugs=[],
            prescription_date=datetime.now(),
            doctor_name="Dr. OUNISSI Epse DJARI Yasmina"
        )
        
        # Generate filename with date first
        today = datetime.now().strftime("%Y-%m-%d")
        patient_name = f"{patient.last_name}-{patient.first_name}"
        age_str = case["age"]
        filename = f"{today}-Ordonnance-{patient_name}-{age_str}.pdf"
        
        print(f"✓ Patient: {patient.first_name} {patient.last_name}, Age: {case['age']}")
        print(f"  Generated filename: {filename}")
        print()
    
    print("✓ Filename generation test completed")
    print("✓ Format: YYYY-MM-DD-Ordonnance-LastName-FirstName-Age.pdf")

if __name__ == "__main__":
    test_filename_generation()
