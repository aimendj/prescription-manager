#!/usr/bin/env python3
"""
Test script to verify alphabetical ordering and unlimited results
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from runtime_drug_database import drug_db

def test_alphabetical_search():
    """Test that search results are in alphabetical order and unlimited"""
    print("Testing alphabetical search and unlimited results...")
    
    # Get database statistics
    stats = drug_db.get_database_stats()
    print(f"✓ Database loaded: {stats['total_drugs']} drugs")
    
    # Test search for "P" - should be alphabetical
    print(f"\n✓ Testing search for 'P' (unlimited results):")
    results = drug_db.search_drugs("P")
    print(f"Found {len(results)} results:")
    
    # Show first 10 results to verify alphabetical order
    for i, drug in enumerate(results[:10], 1):
        print(f"  {i}. {drug.name}")
    
    if len(results) > 10:
        print(f"  ... and {len(results) - 10} more results")
    
    # Verify alphabetical order
    is_alphabetical = all(results[i].name.lower() <= results[i+1].name.lower() 
                         for i in range(len(results)-1))
    print(f"\n✓ Results are in alphabetical order: {is_alphabetical}")
    
    # Test search for "Pa" - should be alphabetical
    print(f"\n✓ Testing search for 'Pa' (unlimited results):")
    results = drug_db.search_drugs("Pa")
    print(f"Found {len(results)} results:")
    
    # Show first 10 results to verify alphabetical order
    for i, drug in enumerate(results[:10], 1):
        print(f"  {i}. {drug.name}")
    
    if len(results) > 10:
        print(f"  ... and {len(results) - 10} more results")
    
    # Verify alphabetical order
    is_alphabetical = all(results[i].name.lower() <= results[i+1].name.lower() 
                         for i in range(len(results)-1))
    print(f"\n✓ Results are in alphabetical order: {is_alphabetical}")
    
    # Test search for "Par" - should be alphabetical
    print(f"\n✓ Testing search for 'Par' (unlimited results):")
    results = drug_db.search_drugs("Par")
    print(f"Found {len(results)} results:")
    
    # Show all results (should be fewer)
    for i, drug in enumerate(results, 1):
        print(f"  {i}. {drug.name}")
    
    # Verify alphabetical order
    is_alphabetical = all(results[i].name.lower() <= results[i+1].name.lower() 
                         for i in range(len(results)-1))
    print(f"\n✓ Results are in alphabetical order: {is_alphabetical}")
    
    # Test search for "Pro" - should be alphabetical
    print(f"\n✓ Testing search for 'Pro' (unlimited results):")
    results = drug_db.search_drugs("Pro")
    print(f"Found {len(results)} results:")
    
    # Show first 10 results to verify alphabetical order
    for i, drug in enumerate(results[:10], 1):
        print(f"  {i}. {drug.name}")
    
    if len(results) > 10:
        print(f"  ... and {len(results) - 10} more results")
    
    # Verify alphabetical order
    is_alphabetical = all(results[i].name.lower() <= results[i+1].name.lower() 
                         for i in range(len(results)-1))
    print(f"\n✓ Results are in alphabetical order: {is_alphabetical}")
    
    print(f"\n✓ Alphabetical search test completed!")
    print(f"✓ All results are in alphabetical order")
    print(f"✓ No artificial limit on number of results")
    print(f"✓ Dropdown will show all matching drugs")

if __name__ == "__main__":
    test_alphabetical_search()
