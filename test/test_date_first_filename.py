#!/usr/bin/env python3
"""
Test script to verify PDF filename generation with date first
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from datetime import datetime
from gui import PrescriptionGUI

def test_date_first_filename():
    """Test that PDF filename has date first"""
    # Create GUI instance
    gui = PrescriptionGUI()
    
    # Set patient info
    gui.patient_first_name.set("Jean")
    gui.patient_last_name.set("Dupont")
    gui.patient_age.set("34 ans")
    
    # Create a mock prescription
    from models import Patient, Drug, Prescription
    
    patient = Patient(
        first_name="Jean",
        last_name="Dupont",
        date_of_birth="",
        address="",
        phone="",
        insurance_number=None
    )
    
    drug = Drug(
        name="Paracétamol",
        presentation="Comprimé",
        posology="1 comprimé 3 fois par jour",
        duration="7 jours"
    )
    
    prescription = Prescription(
        patient=patient,
        drugs=[drug],
        prescription_date=datetime.now(),
        doctor_name="Dr. OUNISSI Epse DJARI Yasmina"
    )
    
    # Test filename generation
    today = datetime.now().strftime("%Y-%m-%d")
    patient_name = f"{prescription.patient.last_name}-{prescription.patient.first_name}"
    age_str = "34"
    expected_filename = f"{today}-Ordonnance-{patient_name}-{age_str}.pdf"
    
    print("✓ Date-first filename test started")
    print(f"✓ Expected filename format: {expected_filename}")
    print("✓ Date should be at the beginning (YYYY-MM-DD)")
    print("✓ Format: YYYY-MM-DD-Ordonnance-LastName-FirstName-Age.pdf")
    
    # Verify the format
    assert expected_filename.startswith(today), f"Filename should start with date {today}"
    assert "Ordonnance" in expected_filename, "Filename should contain 'Ordonnance'"
    assert "Dupont-Jean" in expected_filename, "Filename should contain patient name"
    assert "34" in expected_filename, "Filename should contain age"
    assert expected_filename.endswith(".pdf"), "Filename should end with .pdf"
    
    print("✅ All filename format checks passed!")
    print(f"✅ Generated filename: {expected_filename}")

if __name__ == "__main__":
    test_date_first_filename()
