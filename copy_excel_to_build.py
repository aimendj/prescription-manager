#!/usr/bin/env python3
"""
Script to copy the Excel file to the build directory for the executable
"""

import shutil
import os
from pathlib import Path

def copy_excel_to_build():
    """Copy Excel file to build directory"""
    
    # Source Excel file
    source_file = "NOMENCLATURE-VERSION-SEPTEMBRE-2025.xlsx"
    
    if not os.path.exists(source_file):
        print(f"Error: {source_file} not found in current directory")
        return
    
    # Build directories
    build_dirs = [
        "dist",
        "build", 
        "src/dist",
        "src/build"
    ]
    
    copied_files = []
    
    for build_dir in build_dirs:
        if os.path.exists(build_dir):
            dest_path = os.path.join(build_dir, source_file)
            try:
                shutil.copy2(source_file, dest_path)
                copied_files.append(dest_path)
                print(f"✓ Copied {source_file} to {dest_path}")
            except Exception as e:
                print(f"✗ Failed to copy to {build_dir}: {e}")
    
    if copied_files:
        print(f"\n✓ Excel file copied to {len(copied_files)} build directories")
        print("The executable will now be able to read the drug database from the Excel file")
    else:
        print("\n✗ No build directories found")
        print("Run the build script first to create the executable")

if __name__ == "__main__":
    copy_excel_to_build()
