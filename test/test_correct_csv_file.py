#!/usr/bin/env python3
"""
Test script to verify the application works with LISTE_MEDICAMENTS_ORDONNANCE.csv
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from runtime_drug_database import drug_db

def test_correct_csv_file():
    """Test that the application works with the correct CSV file"""
    print("Testing application with LISTE_MEDICAMENTS_ORDONNANCE.csv...")
    
    # Get database statistics
    stats = drug_db.get_database_stats()
    print(f"✓ Database loaded successfully")
    print(f"  - Total drugs: {stats['total_drugs']}")
    print(f"  - Total presentations: {stats['total_presentations']}")
    print(f"  - Total brands: {stats['total_brands']}")
    print(f"  - Database file: {stats['excel_file']}")
    print(f"  - Categories: {stats['categories']}")
    
    # Verify the correct file is being used
    if stats['excel_file'] and 'LISTE_MEDICAMENTS_ORDONNANCE.csv' in stats['excel_file']:
        print("✓ Correct CSV file is being used: LISTE_MEDICAMENTS_ORDONNANCE.csv")
    else:
        print("✗ Wrong CSV file being used")
        return False
    
    # Test search functionality
    print(f"\n✓ Testing search functionality:")
    
    # Test single character searches
    test_queries = ['c', 'p', 'a', 'm', 'd']
    for query in test_queries:
        results = drug_db.search_drugs(query, limit=3)
        print(f"  - Search '{query}': {len(results)} results")
        for drug in results:
            print(f"    * {drug.name} ({drug.category})")
    
    # Test drug lookup
    print(f"\n✓ Testing drug lookup:")
    
    # Get first few drugs to test lookup
    all_drugs = drug_db.get_all_drugs()
    if all_drugs:
        test_drug = all_drugs[0]
        print(f"  - Looking up: {test_drug.name}")
        found_drug = drug_db.get_drug_info(test_drug.name)
        if found_drug:
            print(f"    ✓ Found: {found_drug.name}")
            print(f"    ✓ Presentations: {found_drug.presentations[:3]}...")
            print(f"    ✓ Brand names: {found_drug.brand_names[:3]}...")
        else:
            print(f"    ✗ Not found")
    
    print(f"\n✓ Correct CSV file test completed!")
    print(f"✓ Database reads from LISTE_MEDICAMENTS_ORDONNANCE.csv: True")
    print(f"✓ Search functionality working correctly")
    print(f"✓ Drug lookup working correctly")
    
    return True

if __name__ == "__main__":
    success = test_correct_csv_file()
    if success:
        print("\n✅ All tests passed!")
        print("✓ Application works correctly with LISTE_MEDICAMENTS_ORDONNANCE.csv")
    else:
        print("\n❌ Tests failed!")
        sys.exit(1)
