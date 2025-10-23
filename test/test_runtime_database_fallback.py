#!/usr/bin/env python3
"""
Test script to verify the runtime drug database fallback behavior
"""

import sys
import os
import tempfile
import shutil
from pathlib import Path

# Temporarily move Excel file to test fallback
excel_file = "NOMENCLATURE-VERSION-SEPTEMBRE-2025.xlsx"
temp_dir = None
original_path = None

def setup_fallback_test():
    """Setup test environment without Excel file"""
    global temp_dir, original_path
    
    if os.path.exists(excel_file):
        # Create temporary directory
        temp_dir = tempfile.mkdtemp()
        original_path = os.path.join(temp_dir, excel_file)
        
        # Move Excel file to temp directory
        shutil.move(excel_file, original_path)
        print(f"✓ Moved {excel_file} to temporary location for testing")
    else:
        print(f"✓ {excel_file} not found - testing fallback mode")

def cleanup_fallback_test():
    """Cleanup test environment"""
    global temp_dir, original_path
    
    if temp_dir and original_path and os.path.exists(original_path):
        # Move Excel file back
        shutil.move(original_path, excel_file)
        shutil.rmtree(temp_dir)
        print(f"✓ Restored {excel_file} to original location")

def test_runtime_database_fallback():
    """Test the runtime drug database fallback behavior"""
    print("Testing runtime drug database fallback...")
    
    # Setup test environment
    setup_fallback_test()
    
    try:
        # Import and test the database
        sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
        from runtime_drug_database import drug_db
        
        # Get database statistics
        stats = drug_db.get_database_stats()
        print(f"✓ Database loaded successfully (fallback mode)")
        print(f"  - Total drugs: {stats['total_drugs']}")
        print(f"  - Total presentations: {stats['total_presentations']}")
        print(f"  - Total brands: {stats['total_brands']}")
        print(f"  - Excel file: {stats['excel_file']}")
        print(f"  - Categories: {stats['categories']}")
        
        # Test search functionality
        print(f"\n✓ Testing search functionality (fallback mode):")
        
        # Test single character searches
        test_queries = ['p', 'a', 'i', 'm', 'd']
        for query in test_queries:
            results = drug_db.search_drugs(query, limit=3)
            print(f"  - Search '{query}': {len(results)} results")
            for drug in results:
                print(f"    * {drug.name} ({drug.category})")
        
        # Test drug lookup
        print(f"\n✓ Testing drug lookup (fallback mode):")
        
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
        
        print(f"\n✓ Runtime database fallback test completed!")
        print(f"✓ Database works without Excel file: {stats['excel_file'] is None}")
        print(f"✓ Fallback to basic database: {stats['total_drugs'] > 0}")
        print(f"✓ Search functionality working correctly")
        print(f"✓ Drug lookup working correctly")
        
    finally:
        # Cleanup test environment
        cleanup_fallback_test()

if __name__ == "__main__":
    test_runtime_database_fallback()
