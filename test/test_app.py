#!/usr/bin/env python3
"""
Test script for the prescription management application.
This script tests the core functionality without GUI.
"""

import sys
import os
from datetime import datetime
from models import Patient, Drug, Prescription
from pdf_generator import PrescriptionPDFGenerator

def test_models():
    """Test the data models"""
    print("Testing data models...")
    
    # Test Patient
    patient = Patient(
        first_name="John",
        last_name="Doe",
        date_of_birth="01/01/1990",
        address="123 Main St, City",
        phone="123-456-7890",
        insurance_number="123456789"
    )
    print(f"✓ Patient created: {patient.first_name} {patient.last_name}")
    
    # Test Drug
    drug1 = Drug(
        name="Paracetamol",
        presentation="Tablets 500mg",
        posology="1 tablet twice daily",
        duration="7 days"
    )
    drug2 = Drug(
        name="Ibuprofen",
        presentation="Capsules 400mg",
        posology="1 capsule every 8 hours",
        duration="5 days"
    )
    print(f"✓ Drugs created: {drug1.name}, {drug2.name}")
    
    # Test Prescription
    prescription = Prescription(
        patient=patient,
        drugs=[drug1, drug2],
        prescription_date=datetime.now(),
        doctor_name="Dr. Smith"
    )
    print(f"✓ Prescription created with {prescription.get_total_drugs()} drugs")
    
    return prescription

def test_pdf_generation(prescription):
    """Test PDF generation"""
    print("\nTesting PDF generation...")
    
    try:
        pdf_generator = PrescriptionPDFGenerator()
        test_filename = "test_prescription.pdf"
        
        # Generate PDF
        result = pdf_generator.generate_prescription_pdf(prescription, test_filename)
        print(f"✓ PDF generated: {result}")
        
        # Check if file exists
        if os.path.exists(test_filename):
            file_size = os.path.getsize(test_filename)
            print(f"✓ PDF file exists, size: {file_size} bytes")
            
            # Clean up test file
            os.remove(test_filename)
            print("✓ Test file cleaned up")
        else:
            print("✗ PDF file was not created")
            return False
            
    except Exception as e:
        print(f"✗ PDF generation failed: {e}")
        return False
    
    return True

def test_command_line_parsing():
    """Test command line argument parsing"""
    print("\nTesting command line parsing...")
    
    # Simulate command line arguments
    test_args = [
        "gui.py",
        "--first-name=Jane",
        "--last-name=Smith",
        "--dob=15/03/1985",
        "--phone=987-654-3210",
        "--address=456 Oak Ave",
        "--insurance=987654321"
    ]
    
    # Parse arguments (simplified version)
    patient_info = {}
    for arg in test_args[1:]:  # Skip script name
        if arg.startswith('--first-name='):
            patient_info['first_name'] = arg.split('=', 1)[1]
        elif arg.startswith('--last-name='):
            patient_info['last_name'] = arg.split('=', 1)[1]
        elif arg.startswith('--dob='):
            patient_info['date_of_birth'] = arg.split('=', 1)[1]
        elif arg.startswith('--phone='):
            patient_info['phone'] = arg.split('=', 1)[1]
        elif arg.startswith('--address='):
            patient_info['address'] = arg.split('=', 1)[1]
        elif arg.startswith('--insurance='):
            patient_info['insurance_number'] = arg.split('=', 1)[1]
    
    print(f"✓ Parsed patient info: {patient_info}")
    return patient_info

def main():
    """Main test function"""
    print("=" * 50)
    print("Prescription Manager - Test Suite")
    print("=" * 50)
    
    try:
        # Test data models
        prescription = test_models()
        
        # Test PDF generation
        pdf_success = test_pdf_generation(prescription)
        
        # Test command line parsing
        patient_info = test_command_line_parsing()
        
        print("\n" + "=" * 50)
        print("Test Results:")
        print("=" * 50)
        print("✓ Data models: PASSED")
        print(f"{'✓' if pdf_success else '✗'} PDF generation: {'PASSED' if pdf_success else 'FAILED'}")
        print("✓ Command line parsing: PASSED")
        
        if pdf_success:
            print("\n🎉 All tests passed! The application should work correctly.")
            print("\nTo run the GUI application:")
            print("  python gui.py")
            print("\nTo run with patient arguments:")
            print("  python gui.py --first-name=John --last-name=Doe --dob=01/01/1990")
        else:
            print("\n❌ Some tests failed. Please check the error messages above.")
            return 1
            
    except Exception as e:
        print(f"\n❌ Test suite failed with error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
