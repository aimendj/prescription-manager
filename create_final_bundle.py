#!/usr/bin/env python3
"""
Script pour créer le bundle macOS final avec icône médicale.
"""

import os
import shutil
import subprocess
from pathlib import Path

def create_final_macos_bundle():
    """Crée le bundle macOS final avec icône médicale"""
    
    print("🍎 Création du Bundle macOS Final")
    print("=" * 50)
    
    # Chemins
    dist_dir = Path("src/dist")
    app_name = "PrescriptionManager"
    bundle_name = f"{app_name}.app"
    bundle_path = dist_dir / bundle_name
    
    # Nettoyer l'ancien bundle
    if bundle_path.exists():
        shutil.rmtree(bundle_path)
        print("✅ Ancien bundle supprimé")
    
    # Créer la structure du bundle
    print("📁 Création de la structure du bundle...")
    
    # Dossier principal
    bundle_path.mkdir(parents=True, exist_ok=True)
    
    # Dossier Contents
    contents_dir = bundle_path / "Contents"
    contents_dir.mkdir(exist_ok=True)
    
    # Dossier MacOS
    macos_dir = contents_dir / "MacOS"
    macos_dir.mkdir(exist_ok=True)
    
    # Dossier Resources
    resources_dir = contents_dir / "Resources"
    resources_dir.mkdir(exist_ok=True)
    
    # Copier l'exécutable
    executable_src = dist_dir / app_name
    executable_dst = macos_dir / app_name
    
    if executable_src.exists():
        shutil.copy2(executable_src, executable_dst)
        os.chmod(executable_dst, 0o755)
        print("✅ Exécutable copié")
    else:
        print("❌ Exécutable non trouvé!")
        return False
    
    # Copier l'icône
    icon_src = "icon.png"
    icon_dst = resources_dir / "icon.png"
    
    if os.path.exists(icon_src):
        shutil.copy2(icon_src, icon_dst)
        print("✅ Icône médicale copiée")
    else:
        print("❌ Icône non trouvée!")
        return False
    
    # Créer le fichier Info.plist
    info_plist_content = '''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleExecutable</key>
    <string>PrescriptionManager</string>
    <key>CFBundleIdentifier</key>
    <string>com.drounissi.prescriptionmanager</string>
    <key>CFBundleName</key>
    <string>Prescription Manager</string>
    <key>CFBundleDisplayName</key>
    <string>Gestion d'Ordonnances</string>
    <key>CFBundleVersion</key>
    <string>1.0.0</string>
    <key>CFBundleShortVersionString</key>
    <string>1.0.0</string>
    <key>CFBundleIconFile</key>
    <string>icon</string>
    <key>CFBundlePackageType</key>
    <string>APPL</string>
    <key>CFBundleSignature</key>
    <string>????</string>
    <key>NSHighResolutionCapable</key>
    <true/>
    <key>LSMinimumSystemVersion</key>
    <string>10.13</string>
    <key>NSPrincipalClass</key>
    <string>NSApplication</string>
    <key>NSAppleScriptEnabled</key>
    <false/>
    <key>LSUIElement</key>
    <false/>
    <key>CFBundleDocumentTypes</key>
    <array>
        <dict>
            <key>CFBundleTypeName</key>
            <string>Prescription Document</string>
            <key>CFBundleTypeRole</key>
            <string>Editor</string>
            <key>LSItemContentTypes</key>
            <array>
                <string>com.drounissi.prescription</string>
            </array>
        </dict>
    </array>
</dict>
</plist>'''
    
    info_plist_path = contents_dir / "Info.plist"
    with open(info_plist_path, 'w', encoding='utf-8') as f:
        f.write(info_plist_content)
    print("✅ Info.plist créé")
    
    # Copier les fichiers de données
    data_files = [
        "LISTE_MEDICAMENTS_ORDONNANCE.csv",
        "icon.ico",
        "icon.png",
        "README.md",
        "run_prescription.sh"
    ]
    
    for file_name in data_files:
        src_file = dist_dir / file_name
        if src_file.exists():
            dst_file = resources_dir / file_name
            shutil.copy2(src_file, dst_file)
            print(f"✅ {file_name} copié")
    
    # Créer un script de lancement amélioré
    launcher_script = '''#!/bin/bash
# Script de lancement pour le bundle macOS
# Gestion d'Ordonnances - Dr OUNISSI

# Obtenir le répertoire du bundle
BUNDLE_DIR="$(dirname "$0")"
APP_DIR="$(dirname "$BUNDLE_DIR")"
RESOURCES_DIR="$APP_DIR/Contents/Resources"

# Changer vers le répertoire des ressources
cd "$RESOURCES_DIR"

# Vérifier que le fichier CSV existe
if [ ! -f "LISTE_MEDICAMENTS_ORDONNANCE.csv" ]; then
    echo "❌ Fichier CSV manquant!"
    echo "Le fichier LISTE_MEDICAMENTS_ORDONNANCE.csv est requis."
    exit 1
fi

# Lancer l'application avec les arguments
exec "$BUNDLE_DIR/PrescriptionManager" "$@"
'''
    
    launcher_path = macos_dir / "launcher.sh"
    with open(launcher_path, 'w', encoding='utf-8') as f:
        f.write(launcher_script)
    os.chmod(launcher_path, 0o755)
    print("✅ Script de lancement créé")
    
    # Modifier l'Info.plist pour utiliser le script de lancement
    info_plist_content = info_plist_content.replace(
        '<string>PrescriptionManager</string>',
        '<string>launcher.sh</string>'
    )
    
    with open(info_plist_path, 'w', encoding='utf-8') as f:
        f.write(info_plist_content)
    print("✅ Info.plist mis à jour")
    
    # Appliquer l'icône au bundle
    print("\n🎨 Application de l'icône médicale...")
    try:
        # Utiliser fileicon si disponible
        result = subprocess.run(
            ["fileicon", "set", str(bundle_path), str(icon_dst)],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print("✅ Icône appliquée avec fileicon")
        else:
            print("⚠️  fileicon non disponible, icône dans le bundle")
    except FileNotFoundError:
        print("⚠️  fileicon non installé, icône dans le bundle")
    
    print(f"\n🎉 Bundle créé: {bundle_path}")
    print("\n📋 Instructions d'utilisation:")
    print(f"   1. Double-cliquez sur {bundle_name} dans le Finder")
    print("   2. Ou lancez depuis le terminal:")
    print(f"      open {bundle_path}")
    print("   3. L'icône médicale devrait être visible!")
    print("   4. L'application s'ouvrira avec l'interface graphique")
    
    print("\n🎯 Fonctionnalités:")
    print("   ✅ Interface graphique complète")
    print("   ✅ Base de données de 5145 médicaments")
    print("   ✅ Autocomplétion intelligente")
    print("   ✅ Génération PDF professionnelle")
    print("   ✅ Impression directe")
    print("   ✅ Icône médicale professionnelle")
    
    return True

if __name__ == "__main__":
    success = create_final_macos_bundle()
    
    print("\n" + "=" * 50)
    if success:
        print("✅ Bundle macOS final créé avec succès!")
        print("🎉 L'icône médicale devrait maintenant être visible!")
        print("🏥 Application prête pour la gestion d'ordonnances!")
    else:
        print("❌ Échec de la création du bundle")
        exit(1)

