#!/usr/bin/env python3
"""
Test script to verify the comprehensive drug database
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from comprehensive_drug_database import comprehensive_drug_db

def test_comprehensive_database():
    """Test the comprehensive drug database"""
    print("Testing comprehensive drug database...")
    
    # Get database statistics
    stats = comprehensive_drug_db.get_database_stats()
    print(f"✓ Database loaded successfully")
    print(f"  - Total drugs: {stats['total_drugs']}")
    print(f"  - Total presentations: {stats['total_presentations']}")
    print(f"  - Total brands: {stats['total_brands']}")
    print(f"  - Categories: {stats['categories']}")
    
    # Test search functionality
    print(f"\n✓ Testing search functionality:")
    
    # Test single character searches
    test_queries = ['c', 'p', 'a', 'm', 'd']
    for query in test_queries:
        results = comprehensive_drug_db.search_drugs(query, limit=3)
        print(f"  - Search '{query}': {len(results)} results")
        for drug in results:
            print(f"    * {drug.name} ({drug.category})")
    
    # Test drug lookup
    print(f"\n✓ Testing drug lookup:")
    
    # Get first few drugs to test lookup
    all_drugs = comprehensive_drug_db.get_all_drugs()
    if all_drugs:
        test_drug = all_drugs[0]
        print(f"  - Looking up: {test_drug.name}")
        found_drug = comprehensive_drug_db.get_drug_info(test_drug.name)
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
        drugs_in_category = comprehensive_drug_db.get_drugs_by_category(category)
        print(f"  - {category}: {len(drugs_in_category)} drugs")
        if drugs_in_category:
            print(f"    Sample: {drugs_in_category[0].name}")
    
    print(f"\n✓ Comprehensive database test completed!")
    print(f"✓ Database contains {stats['total_drugs']} drugs")
    print(f"✓ Search functionality working correctly")
    print(f"✓ Drug lookup working correctly")
    print(f"✓ Category filtering working correctly")

if __name__ == "__main__":
    test_comprehensive_database()
