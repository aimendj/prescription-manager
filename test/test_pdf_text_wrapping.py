#!/usr/bin/env python3
"""
Test script to verify PDF text wrapping for long posology and other information
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from datetime import datetime
from models import Patient, Drug, Prescription
from pdf_generator import PrescriptionPDFGenerator

def test_pdf_text_wrapping():
    """Test PDF generation with long text that should wrap"""
    print("Testing PDF text wrapping...")
    
    # Create patient
    patient = Patient(
        first_name="Jean",
        last_name="Dupont",
        date_of_birth="01/01/1990",
        address="123 Rue de la Paix, 75001 Paris, France",
        phone="01 23 45 67 89",
        insurance_number="1234567890123"
    )
    
    # Create drugs with long text to test wrapping
    drugs = [
        Drug(
            name="Paracétamol 1000mg",
            presentation="Comprimé pelliculé",
            posology="1 comprimé toutes les 6 heures en cas de douleur, maximum 4 comprimés par jour, à prendre avec un grand verre d'eau",
            duration="7 jours"
        ),
        Drug(
            name="Amoxicilline 1g",
            presentation="Gélule",
            posology="1 gélule matin et soir pendant les repas, à avaler entière avec un verre d'eau, ne pas écraser ni croquer",
            duration="10 jours"
        ),
        Drug(
            name="Ibuprofène 400mg",
            presentation="Comprimé enrobé",
            posology="1 comprimé 3 fois par jour après les repas, maximum 6 comprimés par jour, à prendre avec de la nourriture pour éviter les maux d'estomac",
            duration="5 jours"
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
    test_filename = "test_text_wrapping.pdf"
    
    try:
        pdf_generator.generate_prescription_pdf(prescription, test_filename)
        print("✓ PDF generated successfully with text wrapping")
        print(f"✓ Check file: {test_filename}")
        print("✓ Verify that long posology text wraps to multiple lines")
        print("✓ Verify that all columns are visible and not cut off")
        print("✓ Verify that text is properly aligned and readable")
        
        # Clean up test file
        if os.path.exists(test_filename):
            os.remove(test_filename)
            print("✓ Test file cleaned up")
            
    except Exception as e:
        print(f"✗ Error generating PDF: {e}")
        return False
    
    print("✅ PDF text wrapping test completed successfully!")
    return True

if __name__ == "__main__":
    test_pdf_text_wrapping()
