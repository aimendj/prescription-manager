#!/usr/bin/env python3
"""
Build script for creating cross-platform binaries of the prescription management application.
This script uses PyInstaller to create standalone executables for Windows and macOS.
"""

import os
import sys
import subprocess
import platform
import shutil
from pathlib import Path

class PrescriptionAppBuilder:
    """Builder class for creating cross-platform binaries"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.dist_dir = self.project_root / "dist"
        self.build_dir = self.project_root / "build"
        self.current_platform = platform.system().lower()
        
    def clean_build_dirs(self):
        """Clean previous build artifacts"""
        print("Cleaning previous build artifacts...")
        if self.dist_dir.exists():
            shutil.rmtree(self.dist_dir)
        if self.build_dir.exists():
            shutil.rmtree(self.build_dir)
        print("✓ Build directories cleaned")
    
    def install_dependencies(self):
        """Install required dependencies"""
        print("Installing dependencies...")
        try:
            requirements_path = self.project_root.parent / "requirements.txt"
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(requirements_path)], 
                         check=True, cwd=self.project_root)
            print("✓ Dependencies installed")
        except subprocess.CalledProcessError as e:
            print(f"✗ Error installing dependencies: {e}")
            sys.exit(1)
    
    def create_spec_file(self):
        """Create PyInstaller spec file"""
        spec_content = '''# -*- mode: python ; coding: utf-8 -*-
import os

block_cipher = None

a = Analysis(
    ['gui.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[
        'reportlab',
        'reportlab.lib',
        'reportlab.lib.pagesizes',
        'reportlab.lib.styles',
        'reportlab.lib.units',
        'reportlab.platypus',
        'reportlab.lib.colors',
        'reportlab.lib.enums',
        'PIL',
        'PIL.Image',
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox',
        'tkinter.filedialog'
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='PrescriptionManager',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    icon='../icon.png' if os.path.exists('../icon.png') else None,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None
)

'''
        
        spec_file = self.project_root / "prescription.spec"
        with open(spec_file, 'w', encoding='utf-8') as f:
            f.write(spec_content)
        
        print(f"✓ Spec file created: {spec_file}")
        return spec_file
    
    def build_for_current_platform(self):
        """Build binary for current platform"""
        print(f"Building for {self.current_platform}...")
        
        # Create spec file
        spec_file = self.create_spec_file()
        
        try:
            # Build with PyInstaller
            cmd = [
                sys.executable, "-m", "PyInstaller",
                "--clean",
                "--noconfirm",
                str(spec_file)
            ]
            
            print(f"Running: {' '.join(cmd)}")
            subprocess.run(cmd, check=True, cwd=self.project_root)
            print("✓ Build completed successfully")
            
        except subprocess.CalledProcessError as e:
            print(f"✗ Build failed: {e}")
            sys.exit(1)
        finally:
            # Clean up spec file
            if spec_file.exists():
                spec_file.unlink()
    
    def build_for_windows(self):
        """Build Windows executable (if running on Windows or with Wine)"""
        if self.current_platform == "windows":
            self.build_for_current_platform()
        else:
            print("Windows build requires running on Windows or with Wine")
            print("Skipping Windows build...")
    
    def build_for_macos(self):
        """Build macOS executable (if running on macOS)"""
        if self.current_platform == "darwin":
            self.build_for_current_platform()
        else:
            print("macOS build requires running on macOS")
            print("Skipping macOS build...")
    
    def create_launcher_script(self):
        """Create a launcher script for easier execution"""
        if self.current_platform == "windows":
            launcher_content = '''@echo off
echo Starting Prescription Manager...
PrescriptionManager.exe %*
'''
            launcher_file = self.dist_dir / "run_prescription.bat"
        else:
            launcher_content = '''#!/bin/bash
echo "Starting Prescription Manager..."
./PrescriptionManager "$@"
'''
            launcher_file = self.dist_dir / "run_prescription.sh"
        
        with open(launcher_file, 'w') as f:
            f.write(launcher_content)
        
        # Make executable for Unix systems
        if self.current_platform != "windows":
            os.chmod(launcher_file, 0o755)
        
        print(f"✓ Launcher script created: {launcher_file}")
    
    def copy_drug_database_file(self):
        """Copy CSV drug database file to dist directory"""
        csv_file = "LISTE_MEDICAMENTS_ORDONNANCE.csv"
        source_path = self.project_root.parent / csv_file
        
        if source_path.exists():
            dest_path = self.dist_dir / csv_file
            shutil.copy2(source_path, dest_path)
            print(f"✓ CSV drug database file copied: {dest_path}")
        else:
            print(f"⚠ Warning: {csv_file} not found in project root")
            print("The application will fail to start without this file")
    
    def copy_icon_files(self):
        """Copy icon files to dist directory"""
        icon_files = ["icon.ico", "icon.png"]
        for icon_file in icon_files:
            source_path = self.project_root.parent / icon_file
            if source_path.exists():
                dest_path = self.dist_dir / icon_file
                shutil.copy2(source_path, dest_path)
                print(f"✓ Icon file copied: {dest_path}")
            else:
                print(f"⚠ Warning: {icon_file} not found")
    
    def create_readme(self):
        """Create README for the built application"""
        readme_content = '''# Prescription Manager

## Description
A Python application for managing medical prescriptions with a graphical user interface.

## Usage

### Running the Application
- **Windows**: Double-click `PrescriptionManager.exe` or run `run_prescription.bat`
- **macOS**: Double-click `PrescriptionManager` or run `./run_prescription.sh`

### Command Line Arguments
You can pass patient information as command line arguments:

```
./PrescriptionManager --first-name=John --last-name=Doe --age=34
```

### Features
- Create and manage prescriptions
- Add multiple drugs to prescriptions with autocomplete
- Generate PDF files
- Print prescriptions
- Cross-platform support (Windows, macOS)
- Dynamic drug database from CSV file

### Drug Database
The application requires a specific CSV file:
- `LISTE_MEDICAMENTS_ORDONNANCE.csv` - Required drug database file
- Application will fail to start if this file is not found
- Supports autocomplete with single character search
- Shows top 3 results for each search

### Requirements
- No additional installation required (standalone executable)
- PDF viewer for printing functionality
- LISTE_MEDICAMENTS_ORDONNANCE.csv file in same directory as executable (REQUIRED)

## File Structure
- `PrescriptionManager` / `PrescriptionManager.exe` - Main application
- `run_prescription.sh` / `run_prescription.bat` - Launcher script
- `LISTE_MEDICAMENTS_ORDONNANCE.csv` - Drug database (REQUIRED)
- `README.md` - This file

## Support
For issues or questions, please contact the development team.
'''
        
        readme_file = self.dist_dir / "README.md"
        with open(readme_file, 'w', encoding='utf-8') as f:
            f.write(readme_content)
        
        print(f"✓ README created: {readme_file}")
    
    def build(self):
        """Main build process"""
        print("=" * 50)
        print("Prescription Manager - Build Script")
        print("=" * 50)
        
        # Clean previous builds
        self.clean_build_dirs()
        
        # Install dependencies
        self.install_dependencies()
        
        # Build for current platform
        self.build_for_current_platform()
        
        # Create additional files
        self.copy_drug_database_file()
        self.copy_icon_files()
        self.create_launcher_script()
        self.create_readme()
        
        print("\n" + "=" * 50)
        print("Build completed successfully!")
        print(f"Executable location: {self.dist_dir}")
        print("=" * 50)

def main():
    """Main function"""
    builder = PrescriptionAppBuilder()
    builder.build()

if __name__ == "__main__":
    main()
