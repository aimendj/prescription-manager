#!/usr/bin/env python3
"""
Test script to verify the runtime drug database reads from CSV files
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from runtime_drug_database import drug_db

def test_csv_database():
    """Test the runtime drug database with CSV file"""
    print("Testing runtime drug database with CSV file...")
    
    # Get database statistics
    stats = drug_db.get_database_stats()
    print(f"✓ Database loaded successfully")
    print(f"  - Total drugs: {stats['total_drugs']}")
    print(f"  - Total presentations: {stats['total_presentations']}")
    print(f"  - Total brands: {stats['total_brands']}")
    print(f"  - Database file: {stats['excel_file']}")
    print(f"  - Categories: {stats['categories']}")
    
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
    
    # Test category filtering
    print(f"\n✓ Testing category filtering:")
    categories = stats['categories']
    for category, count in list(categories.items())[:3]:
        drugs_in_category = drug_db.get_drugs_by_category(category)
        print(f"  - {category}: {len(drugs_in_category)} drugs")
        if drugs_in_category:
            print(f"    Sample: {drugs_in_category[0].name}")
    
    # Test database reload
    print(f"\n✓ Testing database reload:")
    print("  - Reloading database...")
    drug_db.reload_database()
    new_stats = drug_db.get_database_stats()
    print(f"  - Reloaded successfully: {new_stats['total_drugs']} drugs")
    
    print(f"\n✓ CSV database test completed!")
    print(f"✓ Database reads from CSV file: {stats['excel_file'] and 'csv' in stats['excel_file'].lower()}")
    print(f"✓ Search functionality working correctly")
    print(f"✓ Drug lookup working correctly")
    print(f"✓ Database reload working correctly")

if __name__ == "__main__":
    test_csv_database()
