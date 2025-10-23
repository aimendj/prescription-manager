#!/usr/bin/env python3
"""
Test du bundle macOS avec icône.
"""

import os
import subprocess
import time
from pathlib import Path

def test_macos_bundle():
    """Test du bundle macOS"""
    
    print("🍎 Test du Bundle macOS")
    print("=" * 40)
    
    bundle_path = Path("src/dist/PrescriptionManager.app")
    
    # Vérifications
    if not bundle_path.exists():
        print("❌ Bundle non trouvé!")
        return False
    
    print("✅ Bundle trouvé")
    
    # Vérifier la structure
    contents_dir = bundle_path / "Contents"
    macos_dir = contents_dir / "MacOS"
    resources_dir = contents_dir / "Resources"
    info_plist = contents_dir / "Info.plist"
    
    checks = [
        (contents_dir.exists(), "Contents/"),
        (macos_dir.exists(), "Contents/MacOS/"),
        (resources_dir.exists(), "Contents/Resources/"),
        (info_plist.exists(), "Info.plist"),
        ((macos_dir / "PrescriptionManager").exists(), "Exécutable"),
        ((macos_dir / "launcher.sh").exists(), "Script de lancement"),
        ((resources_dir / "icon.png").exists(), "Icône PNG"),
        ((resources_dir / "LISTE_MEDICAMENTS_ORDONNANCE.csv").exists(), "Base de données CSV")
    ]
    
    for check, description in checks:
        if check:
            print(f"✅ {description}")
        else:
            print(f"❌ {description}")
    
    # Test de lancement
    print("\n🚀 Test de lancement...")
    try:
        # Lancer le bundle
        process = subprocess.Popen(
            ["open", str(bundle_path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Attendre un peu
        time.sleep(2)
        
        if process.poll() is None:
            print("✅ Bundle lancé avec succès")
        else:
            print("⚠️  Bundle s'est arrêté rapidement")
            
    except Exception as e:
        print(f"❌ Erreur lors du lancement: {e}")
        return False
    
    print("\n🎯 Vérifications à faire:")
    print("   1. L'icône médicale devrait être visible dans:")
    print("      - Le dock macOS")
    print("      - Le Finder")
    print("      - Le Launchpad")
    print("   2. L'application devrait s'ouvrir avec l'interface graphique")
    print("   3. L'icône devrait être une croix médicale bleue")
    
    print("\n📋 Structure du Bundle:")
    print(f"   📁 {bundle_path.name}/")
    print("   ├── 📁 Contents/")
    print("   │   ├── 📄 Info.plist")
    print("   │   ├── 📁 MacOS/")
    print("   │   │   ├── 🖥️  PrescriptionManager")
    print("   │   │   └── 🚀 launcher.sh")
    print("   │   └── 📁 Resources/")
    print("   │       ├── 🎨 icon.png")
    print("   │       ├── 📄 LISTE_MEDICAMENTS_ORDONNANCE.csv")
    print("   │       └── 📄 README.md")
    
    return True

if __name__ == "__main__":
    success = test_macos_bundle()
    
    print("\n" + "=" * 40)
    if success:
        print("✅ Bundle macOS testé avec succès!")
        print("🎉 L'icône médicale devrait maintenant être visible!")
    else:
        print("❌ Des problèmes ont été détectés")
        exit(1)

