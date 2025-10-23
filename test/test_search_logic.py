#!/usr/bin/env python3
"""
Test script to debug the search logic issue
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from runtime_drug_database import drug_db

def test_search_logic():
    """Test the search logic to understand why P shows MEQUITAZINE"""
    print("Testing search logic...")
    
    # Get database statistics
    stats = drug_db.get_database_stats()
    print(f"✓ Database loaded: {stats['total_drugs']} drugs")
    
    # Test search for "P"
    print(f"\n✓ Testing search for 'P':")
    results = drug_db.search_drugs("P", limit=10)
    print(f"Found {len(results)} results:")
    
    for i, drug in enumerate(results, 1):
        print(f"  {i}. {drug.name}")
        print(f"     Brand names: {drug.brand_names}")
        print(f"     Key: {drug.name}")
        print(f"     Starts with 'P'? {drug.name.lower().startswith('p')}")
        print()
    
    # Test search for "Pa"
    print(f"\n✓ Testing search for 'Pa':")
    results = drug_db.search_drugs("Pa", limit=10)
    print(f"Found {len(results)} results:")
    
    for i, drug in enumerate(results, 1):
        print(f"  {i}. {drug.name}")
        print(f"     Starts with 'Pa'? {drug.name.lower().startswith('pa')}")
        print()
    
    # Find MEQUITAZINE specifically
    print(f"\n✓ Looking for MEQUITAZINE:")
    all_drugs = drug_db.get_all_drugs()
    mequitazine_drugs = [drug for drug in all_drugs if 'MEQUITAZINE' in drug.name.upper()]
    
    for drug in mequitazine_drugs:
        print(f"  Found: {drug.name}")
        print(f"  Brand names: {drug.brand_names}")
        print(f"  Starts with 'P'? {drug.name.lower().startswith('p')}")
        print(f"  Contains 'P'? {'p' in drug.name.lower()}")
        print()
    
    # Test the exact search logic
    print(f"\n✓ Testing exact search logic:")
    query = "p"
    query_lower = query.lower()
    
    matches = []
    for key, drug_info in drug_db.drugs.items():
        # Check if drug name starts with query
        if drug_info.name.lower().startswith(query_lower):
            matches.append(drug_info)
            print(f"  MATCH by name: {drug_info.name}")
        # Check if any brand name starts with query
        elif any(brand.lower().startswith(query_lower) for brand in drug_info.brand_names):
            matches.append(drug_info)
            print(f"  MATCH by brand: {drug_info.name} (brands: {drug_info.brand_names})")
        # Check if key starts with query
        elif key.lower().startswith(query_lower):
            matches.append(drug_info)
            print(f"  MATCH by key: {drug_info.name} (key: {key})")
    
    print(f"\nTotal matches found: {len(matches)}")

if __name__ == "__main__":
    test_search_logic()
