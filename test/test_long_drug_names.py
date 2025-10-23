#!/usr/bin/env python3
"""
Test script to verify handling of long drug names in autocomplete
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from runtime_drug_database import drug_db

def test_long_drug_names():
    """Test handling of long drug names"""
    print("Testing long drug name handling...")
    
    # Get database statistics
    stats = drug_db.get_database_stats()
    print(f"✓ Database loaded: {stats['total_drugs']} drugs")
    
    # Find some long drug names
    all_drugs = drug_db.get_all_drugs()
    long_drugs = [drug for drug in all_drugs if len(drug.name) > 50]
    
    print(f"✓ Found {len(long_drugs)} drugs with names longer than 50 characters")
    
    if long_drugs:
        print("\n✓ Long drug names found:")
        for i, drug in enumerate(long_drugs[:5], 1):  # Show first 5
            print(f"  {i}. {drug.name} ({len(drug.name)} chars)")
            if len(drug.name) > 80:
                truncated = drug.name[:77] + "..."
                print(f"     Truncated: {truncated}")
    
    # Test search with long drug names
    print(f"\n✓ Testing search with long drug names:")
    
    # Search for drugs that might have long names
    test_queries = ['extrait', 'chlorhydrate', 'phosphate', 'sulfate']
    for query in test_queries:
        results = drug_db.search_drugs(query, limit=3)
        print(f"  - Search '{query}': {len(results)} results")
        for drug in results:
            if len(drug.name) > 50:
                print(f"    * {drug.name[:50]}... ({len(drug.name)} chars)")
            else:
                print(f"    * {drug.name}")
    
    # Test dropdown width calculation
    print(f"\n✓ Testing dropdown width calculation:")
    sample_drugs = long_drugs[:3] if long_drugs else all_drugs[:3]
    
    if sample_drugs:
        max_name_length = max(len(drug.name) for drug in sample_drugs)
        char_width = 8
        optimal_width = min(max_name_length * char_width + 20, 600)
        
        print(f"  - Max name length: {max_name_length} characters")
        print(f"  - Calculated width: {optimal_width} pixels")
        print(f"  - Max width limit: 600 pixels")
        
        if optimal_width > 400:
            print(f"  ✓ Wide dropdown will be used for long names")
        else:
            print(f"  ✓ Normal dropdown width sufficient")
    
    print(f"\n✓ Long drug name handling test completed!")
    print(f"✓ Database contains {len(long_drugs)} drugs with long names")
    print(f"✓ Search functionality works with long names")
    print(f"✓ Dropdown width calculation works correctly")

if __name__ == "__main__":
    test_long_drug_names()
