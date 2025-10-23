#!/usr/bin/env python3
"""
Test script for the drug database functionality.
"""

from drug_database import drug_db, DrugInfo

def test_drug_database():
    """Test drug database functionality"""
    print("Testing Drug Database...")
    
    # Test search functionality
    print("\n1. Testing drug search:")
    search_terms = ["paracetamol", "ibu", "amox", "vitamin"]
    
    for term in search_terms:
        results = drug_db.search_drugs(term, limit=3)
        print(f"   Search '{term}': {len(results)} results")
        for drug in results:
            print(f"     - {drug.name}: {drug.presentations[0]}")
    
    # Test specific drug lookup
    print("\n2. Testing specific drug lookup:")
    test_drugs = ["Paracetamol", "Amoxicillin", "Ibuprofen"]
    
    for drug_name in test_drugs:
        drug_info = drug_db.get_drug_info(drug_name)
        if drug_info:
            print(f"   {drug_name}: {len(drug_info.presentations)} presentations")
            print(f"     Common posology: {drug_info.common_posology}")
        else:
            print(f"   {drug_name}: Not found")
    
    # Test category filtering
    print("\n3. Testing category filtering:")
    categories = ["Analgesic", "Antibiotic", "Cardiovascular"]
    
    for category in categories:
        drugs = drug_db.get_drugs_by_category(category)
        print(f"   {category}: {len(drugs)} drugs")
        for drug in drugs[:2]:  # Show first 2
            print(f"     - {drug.name}")
    
    print("\n✓ Drug database tests completed!")

if __name__ == "__main__":
    test_drug_database()
