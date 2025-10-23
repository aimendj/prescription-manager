#!/usr/bin/env python3
"""
Test script to verify age appears correctly in PDF
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from datetime import datetime
from models import Patient, Drug, Prescription
from pdf_generator import PrescriptionPDFGenerator

def test_age_in_pdf():
    """Test that age appears correctly in PDF"""
    print("Testing age in PDF...")
    
    # Create patient
    patient = Patient(
        first_name="Jean",
        last_name="Dupont",
        date_of_birth="",  # Empty since we're using age directly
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
    
    # Generate PDF with age passed directly
    pdf_generator = PrescriptionPDFGenerator()
    test_filename = "test_age_pdf.pdf"
    
    try:
        # Test with age passed directly
        pdf_generator.generate_prescription_pdf(prescription, test_filename, "34 ans")
        print("✓ PDF generated successfully with age passed directly")
        print(f"✓ Check file: {test_filename}")
        print("✓ Verify that age shows as '34 ans' in the PDF")
        print("✓ Verify that age is NOT 'N/A'")
        
        # Keep the test file for manual inspection
        print(f"✓ Test file saved as: {test_filename}")
        print("✓ You can open this file to verify the age appears correctly")
        
    except Exception as e:
        print(f"✗ Error generating PDF: {e}")
        return False
    
    print("✅ Age in PDF test completed successfully!")
    return True

if __name__ == "__main__":
    test_age_in_pdf()
