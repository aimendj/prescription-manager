#!/usr/bin/env python3
"""
Test script for the improved autocomplete functionality.
"""

from drug_database import drug_db

def test_autocomplete_logic():
    """Test the improved autocomplete logic"""
    print("Testing Improved Autocomplete Logic...")
    
    # Test cases that should work (starts with query)
    test_cases = [
        ("par", "Paracetamol"),  # Should find Paracetamol
        ("ibu", "Ibuprofen"),    # Should find Ibuprofen
        ("amox", "Amoxicillin"), # Should find Amoxicillin
        ("vit", "Vitamin D"),    # Should find Vitamin D
        ("met", "Metoprolol"),   # Should find Metoprolol
    ]
    
    print("\n1. Testing positive cases (should find drugs):")
    for query, expected in test_cases:
        results = drug_db.search_drugs(query, limit=5)
        found = any(drug.name == expected for drug in results)
        print(f"   '{query}' -> {expected}: {'✓' if found else '✗'}")
        if results:
            for drug in results:
                print(f"     - {drug.name}")
    
    # Test cases that should NOT work (contains but doesn't start with)
    negative_cases = [
        ("pam", "Lorazepam"),    # Should NOT find Lorazepam (contains "pam" but doesn't start with "pam")
        ("ram", "Tramadol"),     # Should NOT find Tramadol (contains "ram" but doesn't start with "ram")
        ("ine", "Aspirin"),      # Should NOT find Aspirin (contains "ine" but doesn't start with "ine")
    ]
    
    print("\n2. Testing negative cases (should NOT find drugs):")
    for query, not_expected in negative_cases:
        results = drug_db.search_drugs(query, limit=5)
        found = any(drug.name == not_expected for drug in results)
        print(f"   '{query}' -> {not_expected}: {'✗' if not found else '✓ (ERROR: Should not find this)'}")
        if results:
            for drug in results:
                print(f"     - {drug.name}")
    
    # Test partial matches
    print("\n3. Testing partial matches:")
    partial_tests = [
        ("para", "Paracetamol"),
        ("amoxi", "Amoxicillin"),
        ("vitam", "Vitamin D"),
    ]
    
    for query, expected in partial_tests:
        results = drug_db.search_drugs(query, limit=5)
        found = any(drug.name == expected for drug in results)
        print(f"   '{query}' -> {expected}: {'✓' if found else '✗'}")
    
    print("\n✓ Autocomplete logic tests completed!")

if __name__ == "__main__":
    test_autocomplete_logic()
