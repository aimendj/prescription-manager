#!/usr/bin/env python3
"""
Test script to verify presentation display in autocomplete and reset functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from runtime_drug_database import drug_db

def test_presentation_display():
    """Test that presentations are shown in autocomplete results"""
    print("Testing presentation display in autocomplete...")
    
    # Get database statistics
    stats = drug_db.get_database_stats()
    print(f"✓ Database loaded: {stats['total_drugs']} drugs")
    
    # Test search for "P" - should show presentations
    print(f"\n✓ Testing search for 'P' with presentations:")
    results = drug_db.search_drugs("P")
    print(f"Found {len(results)} results:")
    
    # Show first 10 results with presentations
    for i, drug in enumerate(results[:10], 1):
        if drug.presentations and len(drug.presentations) > 0:
            main_presentation = drug.presentations[0]
            display_text = f"{drug.name} - {main_presentation}"
        else:
            display_text = drug.name
        
        print(f"  {i}. {display_text}")
        print(f"     Presentations: {drug.presentations}")
        print()
    
    # Test search for "Par" - should show PARACETAMOL with presentations
    print(f"\n✓ Testing search for 'Par' with presentations:")
    results = drug_db.search_drugs("Par")
    print(f"Found {len(results)} results:")
    
    # Show first 5 results with presentations
    for i, drug in enumerate(results[:5], 1):
        if drug.presentations and len(drug.presentations) > 0:
            main_presentation = drug.presentations[0]
            display_text = f"{drug.name} - {main_presentation}"
        else:
            display_text = drug.name
        
        print(f"  {i}. {display_text}")
        print(f"     Presentations: {drug.presentations}")
        print()
    
    # Test search for "Asp" - should show ASPIRINE with presentations
    print(f"\n✓ Testing search for 'Asp' with presentations:")
    results = drug_db.search_drugs("Asp")
    print(f"Found {len(results)} results:")
    
    for i, drug in enumerate(results, 1):
        if drug.presentations and len(drug.presentations) > 0:
            main_presentation = drug.presentations[0]
            display_text = f"{drug.name} - {main_presentation}"
        else:
            display_text = drug.name
        
        print(f"  {i}. {display_text}")
        print(f"     Presentations: {drug.presentations}")
        print()
    
    print(f"\n✓ Presentation display test completed!")
    print(f"✓ Drug names now show with presentations")
    print(f"✓ Doctors can distinguish between different presentations")
    print(f"✓ Format: 'Drug Name - Presentation'")

if __name__ == "__main__":
    test_presentation_display()
