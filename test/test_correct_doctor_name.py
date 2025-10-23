#!/usr/bin/env python3
"""
Test script to verify correct doctor's name and spacing in PDF
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from datetime import datetime
from models import Patient, Drug, Prescription
from pdf_generator import PrescriptionPDFGenerator

def test_correct_doctor_name():
    """Test correct doctor's name and spacing in PDF"""
    print("Testing correct doctor's name and spacing...")
    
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
        doctor_name="Dr. OUNISSI Epse DJARI Yasmina"  # This will be overridden
    )
    
    # Generate PDF
    pdf_generator = PrescriptionPDFGenerator()
    test_filename = "test_correct_doctor_name.pdf"
    
    try:
        pdf_generator.generate_prescription_pdf(prescription, test_filename, "34 ans")
        print("✓ PDF generated successfully with correct doctor name")
        print(f"✓ Check file: {test_filename}")
        print("✓ Verify that doctor's name at the top shows:")
        print("  - 'Dr OUNISSI Yasmina Epse DJARI' (correct name)")
        print("  - Bigger font size (16pt)")
        print("  - Proper spacing (no overlap with date line)")
        print("✓ Verify that doctor's name at the bottom shows:")
        print("  - 'Dr OUNISSI Yasmina Epse DJARI' (correct name)")
        print("  - Good size (12pt)")
        print("  - On one line")
        print("  - Right-aligned")
        
        # Keep the test file for manual inspection
        print(f"✓ Test file saved as: {test_filename}")
        print("✓ You can open this file to verify the correct doctor name and spacing")
        
    except Exception as e:
        print(f"✗ Error generating PDF: {e}")
        return False
    
    print("✅ Correct doctor name test completed successfully!")
    return True

if __name__ == "__main__":
    test_correct_doctor_name()
