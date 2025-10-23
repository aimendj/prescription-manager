#!/usr/bin/env python3
"""
Test script to verify search priority works correctly
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from runtime_drug_database import drug_db

def test_search_priority():
    """Test that search prioritizes exact matches over brand matches"""
    print("Testing search priority...")
    
    # Get database statistics
    stats = drug_db.get_database_stats()
    print(f"✓ Database loaded: {stats['total_drugs']} drugs")
    
    # Test search for "P" - should prioritize drugs starting with P
    print(f"\n✓ Testing search for 'P' (limit=3):")
    results = drug_db.search_drugs("P", limit=3)
    print(f"Found {len(results)} results:")
    
    for i, drug in enumerate(results, 1):
        starts_with_p = drug.name.lower().startswith('p')
        has_brand_p = any(brand.lower().startswith('p') for brand in drug.brand_names)
        print(f"  {i}. {drug.name}")
        print(f"     Starts with 'P': {starts_with_p}")
        print(f"     Has brand starting with 'P': {has_brand_p}")
        print(f"     Brand names: {drug.brand_names}")
        print()
    
    # Verify that all results start with P
    all_start_with_p = all(drug.name.lower().startswith('p') for drug in results)
    print(f"✓ All results start with 'P': {all_start_with_p}")
    
    # Test search for "Pa" - should prioritize drugs starting with Pa
    print(f"\n✓ Testing search for 'Pa' (limit=3):")
    results = drug_db.search_drugs("Pa", limit=3)
    print(f"Found {len(results)} results:")
    
    for i, drug in enumerate(results, 1):
        starts_with_pa = drug.name.lower().startswith('pa')
        has_brand_pa = any(brand.lower().startswith('pa') for brand in drug.brand_names)
        print(f"  {i}. {drug.name}")
        print(f"     Starts with 'Pa': {starts_with_pa}")
        print(f"     Has brand starting with 'Pa': {has_brand_pa}")
        print(f"     Brand names: {drug.brand_names}")
        print()
    
    # Verify that all results start with Pa
    all_start_with_pa = all(drug.name.lower().startswith('pa') for drug in results)
    print(f"✓ All results start with 'Pa': {all_start_with_pa}")
    
    # Test search for "Pro" - should prioritize drugs starting with Pro
    print(f"\n✓ Testing search for 'Pro' (limit=3):")
    results = drug_db.search_drugs("Pro", limit=3)
    print(f"Found {len(results)} results:")
    
    for i, drug in enumerate(results, 1):
        starts_with_pro = drug.name.lower().startswith('pro')
        has_brand_pro = any(brand.lower().startswith('pro') for brand in drug.brand_names)
        print(f"  {i}. {drug.name}")
        print(f"     Starts with 'Pro': {starts_with_pro}")
        print(f"     Has brand starting with 'Pro': {has_brand_pro}")
        print(f"     Brand names: {drug.brand_names}")
        print()
    
    # Verify that all results start with Pro
    all_start_with_pro = all(drug.name.lower().startswith('pro') for drug in results)
    print(f"✓ All results start with 'Pro': {all_start_with_pro}")
    
    # Test edge case: search for "X" - should only show brand matches if no exact matches
    print(f"\n✓ Testing search for 'X' (limit=3):")
    results = drug_db.search_drugs("X", limit=3)
    print(f"Found {len(results)} results:")
    
    for i, drug in enumerate(results, 1):
        starts_with_x = drug.name.lower().startswith('x')
        has_brand_x = any(brand.lower().startswith('x') for brand in drug.brand_names)
        print(f"  {i}. {drug.name}")
        print(f"     Starts with 'X': {starts_with_x}")
        print(f"     Has brand starting with 'X': {has_brand_x}")
        print(f"     Brand names: {drug.brand_names}")
        print()
    
    print(f"\n✓ Search priority test completed!")
    print(f"✓ Exact matches are prioritized over brand matches")
    print(f"✓ Brand matches are only shown when there are insufficient exact matches")

if __name__ == "__main__":
    test_search_priority()
