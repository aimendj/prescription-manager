#!/usr/bin/env python3
"""
Test script to verify PDF generation with very long text
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from datetime import datetime
from models import Patient, Drug, Prescription
from pdf_generator import PrescriptionPDFGenerator

def test_long_text_pdf():
    """Test PDF generation with very long text"""
    print("Testing PDF with very long text...")
    
    # Create patient
    patient = Patient(
        first_name="Marie",
        last_name="Martin",
        date_of_birth="15/03/1985",
        address="456 Avenue des Champs-Élysées, 75008 Paris, France",
        phone="01 98 76 54 32",
        insurance_number="9876543210987"
    )
    
    # Create drugs with very long text to test wrapping
    drugs = [
        Drug(
            name="Médicament avec un nom très long qui pourrait poser problème",
            presentation="Comprimé pelliculé gastro-résistant",
            posology="Prendre 1 comprimé le matin à jeun avec un grand verre d'eau, puis 1 comprimé le soir après le dîner, à espacer d'au moins 12 heures entre les prises, ne pas dépasser 2 comprimés par jour, en cas d'oubli ne pas doubler la dose, consulter un médecin en cas d'effets indésirables",
            duration="14 jours"
        ),
        Drug(
            name="Autre médicament avec un nom encore plus long et complexe",
            presentation="Gélule à libération prolongée",
            posology="Avaler 1 gélule entière avec un verre d'eau, de préférence le matin au petit-déjeuner, ne pas croquer ni écraser, respecter un intervalle de 24 heures entre chaque prise, en cas de vomissement dans les 2 heures suivant la prise, reprendre une gélule, ne pas dépasser la dose prescrite",
            duration="21 jours"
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
    test_filename = "test_long_text.pdf"
    
    try:
        pdf_generator.generate_prescription_pdf(prescription, test_filename)
        print("✓ PDF generated successfully with very long text")
        print(f"✓ Check file: {test_filename}")
        print("✓ Verify that all text is visible and properly wrapped")
        print("✓ Verify that no text is cut off or hidden")
        print("✓ Verify that the table layout is readable")
        
        # Keep the test file for manual inspection
        print(f"✓ Test file saved as: {test_filename}")
        print("✓ You can open this file to verify the text wrapping works correctly")
        
    except Exception as e:
        print(f"✗ Error generating PDF: {e}")
        return False
    
    print("✅ Long text PDF test completed successfully!")
    return True

if __name__ == "__main__":
    test_long_text_pdf()
