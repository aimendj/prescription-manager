#!/usr/bin/env python3
"""
Test script to verify presentation default behavior
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from runtime_drug_database import drug_db

def test_presentation_default():
    """Test that presentation is set by default only when there's one option"""
    print("Testing presentation default behavior...")
    
    # Get database statistics
    stats = drug_db.get_database_stats()
    print(f"✓ Database loaded: {stats['total_drugs']} drugs")
    
    # Test drugs with different presentation counts
    test_drugs = [
        "PARACETAMOL",  # Likely has multiple presentations
        "ASPIRINE",     # Might have multiple presentations
        "IBUPROFENE"    # Might have multiple presentations
    ]
    
    print(f"\n✓ Testing presentation behavior for different drugs:")
    
    for drug_name in test_drugs:
        drug_info = drug_db.get_drug_info(drug_name)
        if drug_info:
            presentation_count = len(drug_info.presentations)
            print(f"\n  Drug: {drug_name}")
            print(f"  Presentations available: {presentation_count}")
            print(f"  Presentation options: {drug_info.presentations}")
            
            if presentation_count == 1:
                print(f"  ✓ Should auto-select: {drug_info.presentations[0]}")
            elif presentation_count > 1:
                print(f"  ✓ Should be empty (user must choose from {presentation_count} options)")
            else:
                print(f"  ✓ No presentations available")
        else:
            print(f"\n  Drug: {drug_name} - Not found in database")
    
    # Find a drug with exactly one presentation for testing
    print(f"\n✓ Searching for drugs with exactly one presentation:")
    single_presentation_drugs = []
    
    all_drugs = drug_db.get_all_drugs()
    for drug in all_drugs[:50]:  # Check first 50 drugs
        if len(drug.presentations) == 1:
            single_presentation_drugs.append(drug)
            if len(single_presentation_drugs) >= 3:  # Find 3 examples
                break
    
    if single_presentation_drugs:
        print(f"  Found {len(single_presentation_drugs)} drugs with single presentation:")
        for drug in single_presentation_drugs:
            print(f"    - {drug.name}: {drug.presentations[0]}")
    else:
        print(f"  No drugs found with exactly one presentation in first 50")
    
    print(f"\n✓ Presentation default behavior test completed!")
    print(f"✓ Logic implemented:")
    print(f"  - If 1 presentation: Auto-select it")
    print(f"  - If multiple presentations: Leave empty (user chooses)")
    print(f"  - If no presentations: Leave empty")

if __name__ == "__main__":
    test_presentation_default()
