#!/usr/bin/env python3
"""
Test script to verify updated PDF format with age, bigger doctor name, and right-aligned signature
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from datetime import datetime
from models import Patient, Drug, Prescription
from pdf_generator import PrescriptionPDFGenerator

def test_updated_pdf_format():
    """Test updated PDF format"""
    print("Testing updated PDF format...")
    
    # Create patient with age information
    patient = Patient(
        first_name="Jean",
        last_name="Dupont",
        date_of_birth="01/01/1990",  # This will be used to calculate age
        address="",  # Not used anymore
        phone="",    # Not used anymore
        insurance_number=None  # Not used anymore
    )
    
    # Create drugs
    drugs = [
        Drug(
            name="Paracétamol 1000mg",
            presentation="Comprimé",
            posology="1 comprimé toutes les 6 heures",
            duration="7 jours"
        ),
        Drug(
            name="Amoxicilline 500mg",
            presentation="Gélule",
            posology="1 gélule matin et soir",
            duration="10 jours"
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
    test_filename = "test_updated_format.pdf"
    
    try:
        pdf_generator.generate_prescription_pdf(prescription, test_filename)
        print("✓ PDF generated successfully with updated format")
        print(f"✓ Check file: {test_filename}")
        print("✓ Verify that patient info shows:")
        print("  - Name and first name")
        print("  - Age (calculated from date of birth)")
        print("  - NO date of birth, address, or phone")
        print("✓ Verify that doctor signature is:")
        print("  - Right-aligned")
        print("  - Bigger font size")
        print("  - Professional appearance")
        
        # Keep the test file for manual inspection
        print(f"✓ Test file saved as: {test_filename}")
        print("✓ You can open this file to verify the updated format")
        
    except Exception as e:
        print(f"✗ Error generating PDF: {e}")
        return False
    
    print("✅ Updated PDF format test completed successfully!")
    return True

if __name__ == "__main__":
    test_updated_pdf_format()
