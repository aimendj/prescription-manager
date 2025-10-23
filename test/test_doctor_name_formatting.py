#!/usr/bin/env python3
"""
Test script to verify doctor's name formatting in PDF
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from datetime import datetime
from models import Patient, Drug, Prescription
from pdf_generator import PrescriptionPDFGenerator

def test_doctor_name_formatting():
    """Test doctor's name formatting in PDF"""
    print("Testing doctor's name formatting...")
    
    # Create patient
    patient = Patient(
        first_name="Jean",
        last_name="Dupont",
        date_of_birth="",
        address="",
        phone="",
        insurance_number=None
    )
    
    # Create drugs
    drugs = [
        Drug(
            name="Paracétamol 1000mg",
            presentation="Comprimé",
            posology="1 comprimé toutes les 6 heures",
            duration="7 jours"
        )
    ]
    
    # Create prescription
    prescription = Prescription(
        patient=patient,
        drugs=drugs,
        prescription_date=datetime.now(),
        doctor_name="Dr. OUNISSI Epse DJARI Yasmina"
    )
    
    # Generate PDF
    pdf_generator = PrescriptionPDFGenerator()
    test_filename = "test_doctor_name.pdf"
    
    try:
        pdf_generator.generate_prescription_pdf(prescription, test_filename, "34 ans")
        print("✓ PDF generated successfully with doctor name formatting")
        print(f"✓ Check file: {test_filename}")
        print("✓ Verify that doctor's name at the top is:")
        print("  - Bigger font size (16pt)")
        print("  - Dark blue color")
        print("  - Professional appearance")
        print("✓ Verify that doctor's name at the bottom is:")
        print("  - Good size (12pt)")
        print("  - On one line")
        print("  - Right-aligned")
        print("  - Professional signature format")
        
        # Keep the test file for manual inspection
        print(f"✓ Test file saved as: {test_filename}")
        print("✓ You can open this file to verify the doctor name formatting")
        
    except Exception as e:
        print(f"✗ Error generating PDF: {e}")
        return False
    
    print("✅ Doctor name formatting test completed successfully!")
    return True

if __name__ == "__main__":
    test_doctor_name_formatting()
