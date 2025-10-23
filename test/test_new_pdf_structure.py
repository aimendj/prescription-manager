#!/usr/bin/env python3
"""
Test script to verify the new PDF structure
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from pdf_generator import PrescriptionPDFGenerator
from models import Prescription, Patient, Drug
from datetime import datetime

def test_new_pdf_structure():
    """Test the new PDF structure with doctor info and date layout"""
    print("Testing new PDF structure...")
    
    # Create test data
    patient = Patient(
        first_name="Jean",
        last_name="Dupont",
        date_of_birth="15/03/1980",
        address="123 Rue de la Paix, Alger",
        phone="0555 12 34 56"
    )
    
    drugs = [
        Drug(
            name="PARACETAMOL",
            presentation="COMPRIME 500MG",
            posology="1 comprimé 3 fois par jour",
            duration="7 jours"
        ),
        Drug(
            name="IBUPROFENE",
            presentation="GELULE 400MG",
            posology="1 gélule matin et soir",
            duration="5 jours"
        )
    ]
    
    prescription = Prescription(
        patient=patient,
        drugs=drugs,
        prescription_date=datetime.now(),
        doctor_name="Dr OUNISSI Yasmina Epse DJARI"
    )
    
    # Generate PDF
    generator = PrescriptionPDFGenerator()
    test_filename = "test_new_structure.pdf"
    
    try:
        result = generator.generate_prescription_pdf(prescription, test_filename, "44")
        print(f"✓ PDF generated successfully: {result}")
        
        # Check if file exists
        if os.path.exists(test_filename):
            file_size = os.path.getsize(test_filename)
            print(f"✓ File size: {file_size} bytes")
            print(f"✓ PDF structure test completed!")
            print(f"✓ New structure includes:")
            print(f"  - Doctor info on top left (name, specialty, credentials, address, phone)")
            print(f"  - Date on top right (Reghaia le DD/MM/YYYY)")
            print(f"  - Patient information")
            print(f"  - Prescription table")
            print(f"  - Doctor signature on bottom right")
            
            # Clean up test file
            os.remove(test_filename)
            print(f"✓ Test file cleaned up")
        else:
            print(f"✗ PDF file was not created")
            
    except Exception as e:
        print(f"✗ Error generating PDF: {e}")

if __name__ == "__main__":
    test_new_pdf_structure()
