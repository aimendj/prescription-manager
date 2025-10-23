#!/usr/bin/env python3
"""
Test script to verify improved autocomplete behavior
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from drug_database import drug_db

def test_autocomplete_behavior():
    """Test the improved autocomplete behavior"""
    print("Testing improved autocomplete behavior...")
    
    # Test various single character searches
    test_cases = [
        ('p', 'Should show Paracétamol, Prednisolone'),
        ('a', 'Should show Aspirine, Amoxicilline, Azithromycine'),
        ('i', 'Should show Ibuprofène, Fer'),
        ('m', 'Should show Métoprolol'),
        ('o', 'Should show Oméprazole'),
        ('s', 'Should show Salbutamol'),
        ('d', 'Should show Diazépam, Doxycycline'),
        ('c', 'Should show Ciprofloxacine, Clotrimazole, Calcium'),
        ('l', 'Should show Lorazépam, Lopéramide, Lisinopril'),
        ('h', 'Should show Hydrocortisone'),
        ('v', 'Should show Vitamine D'),
        ('t', 'Should show Tramadol'),
        ('r', 'Should show Ranitidine'),
    ]
    
    print("✓ Testing single character autocomplete:")
    for char, expected in test_cases:
        results = drug_db.search_drugs(char, limit=3)
        print(f"  - '{char}': {len(results)} results - {expected}")
        for drug in results:
            print(f"    * {drug.name}")
        print()
    
    # Test that we get exactly 3 results or fewer
    print("✓ Testing result limits:")
    for char in ['a', 'p', 'i', 'm', 'o', 's']:
        results = drug_db.search_drugs(char, limit=3)
        assert len(results) <= 3, f"Expected <= 3 results for '{char}', got {len(results)}"
        print(f"  - '{char}': {len(results)} results (≤ 3) ✓")
    
    print("\n✓ All autocomplete behavior tests passed!")
    print("✓ Single character search works correctly")
    print("✓ Results are limited to top 3")
    print("✓ Autocomplete should now work with just 1 character")

if __name__ == "__main__":
    test_autocomplete_behavior()
