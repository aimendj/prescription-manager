#!/usr/bin/env python3
"""
Script pour créer un build Windows de l'application de gestion d'ordonnances.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

class WindowsBuilder:
    """Builder pour Windows"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.src_dir = self.project_root / "src"
        self.dist_dir = self.project_root / "dist_windows"
        
    def clean_build(self):
        """Nettoie les anciens builds"""
        print("🧹 Nettoyage des anciens builds...")
        
        if self.dist_dir.exists():
            shutil.rmtree(self.dist_dir)
            print("✅ Ancien build Windows supprimé")
        
        # Nettoyer aussi le build PyInstaller
        build_dir = self.src_dir / "build"
        if build_dir.exists():
            shutil.rmtree(build_dir)
            print("✅ Build PyInstaller nettoyé")
    
    def install_dependencies(self):
        """Installe les dépendances"""
        print("📦 Installation des dépendances...")
        
        requirements_file = self.project_root / "requirements.txt"
        if requirements_file.exists():
            subprocess.run([
                sys.executable, "-m", "pip", "install", "-r", str(requirements_file)
            ], check=True)
            print("✅ Dépendances installées")
        else:
            print("❌ Fichier requirements.txt non trouvé")
            return False
        
        return True
    
    def create_windows_spec(self):
        """Crée le fichier spec pour Windows"""
        print("📝 Création du fichier spec Windows...")
        
        spec_content = f'''# -*- mode: python ; coding: utf-8 -*-

import os
from pathlib import Path

# Chemins
project_root = Path('{self.project_root}')
src_dir = project_root / 'src'

block_cipher = None

a = Analysis(
    ['gui.py'],
    pathex=[str(src_dir)],
    binaries=[],
    datas=[],
    hiddenimports=[
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox',
        'tkinter.filedialog',
        'reportlab',
        'reportlab.pdfgen',
        'reportlab.lib',
        'reportlab.lib.pagesizes',
        'reportlab.lib.styles',
        'reportlab.platypus',
        'pandas',
        'PIL',
        'PIL.Image',
        'openpyxl',
        'chardet'
    ],
    hookspath=[],
    hooksconfig={{}},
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
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='../icon.ico' if os.path.exists('../icon.ico') else None,
)
'''
        
        spec_file = self.src_dir / "prescription_windows.spec"
        with open(spec_file, 'w', encoding='utf-8') as f:
            f.write(spec_content)
        
        print(f"✅ Fichier spec créé: {spec_file}")
        return spec_file
    
    def build_executable(self):
        """Construit l'exécutable Windows"""
        print("🔨 Construction de l'exécutable Windows...")
        
        spec_file = self.create_windows_spec()
        
        # Changer vers le répertoire src
        os.chdir(self.src_dir)
        
        try:
            # Lancer PyInstaller
            cmd = [
                sys.executable, "-m", "PyInstaller",
                "--clean", "--noconfirm",
                str(spec_file)
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ Exécutable Windows créé")
                return True
            else:
                print(f"❌ Erreur PyInstaller: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ Erreur lors du build: {e}")
            return False
        finally:
            # Revenir au répertoire racine
            os.chdir(self.project_root)
    
    def copy_files(self):
        """Copie les fichiers nécessaires"""
        print("📋 Copie des fichiers...")
        
        # Créer le répertoire de distribution
        self.dist_dir.mkdir(exist_ok=True)
        
        # Copier l'exécutable
        exe_src = self.src_dir / "dist" / "PrescriptionManager.exe"
        if exe_src.exists():
            exe_dst = self.dist_dir / "PrescriptionManager.exe"
            shutil.copy2(exe_src, exe_dst)
            print("✅ Exécutable copié")
        else:
            print("❌ Exécutable non trouvé")
            return False
        
        # Copier les fichiers de données
        files_to_copy = [
            ("LISTE_MEDICAMENTS_ORDONNANCE.csv", "Base de données CSV"),
            ("icon.ico", "Icône Windows"),
            ("icon.png", "Icône PNG"),
            ("README.md", "Documentation")
        ]
        
        for file_name, description in files_to_copy:
            src_file = self.project_root / file_name
            if src_file.exists():
                dst_file = self.dist_dir / file_name
                shutil.copy2(src_file, dst_file)
                print(f"✅ {description} copié")
            else:
                print(f"⚠️  {file_name} non trouvé")
        
        return True
    
    def create_launcher_script(self):
        """Crée un script de lancement Windows"""
        print("🚀 Création du script de lancement...")
        
        launcher_content = '''@echo off
REM Script de lancement pour Windows
REM Gestion d'Ordonnances - Dr OUNISSI

echo.
echo ========================================
echo   Gestion d'Ordonnances Medicales
echo   Dr OUNISSI Yasmina Epse DJARI
echo ========================================
echo.

REM Vérifier que l'exécutable existe
if not exist "PrescriptionManager.exe" (
    echo ❌ Erreur: PrescriptionManager.exe non trouvé!
    echo Veuillez vous assurer que tous les fichiers sont présents.
    pause
    exit /b 1
)

REM Vérifier que le fichier CSV existe
if not exist "LISTE_MEDICAMENTS_ORDONNANCE.csv" (
    echo ❌ Erreur: LISTE_MEDICAMENTS_ORDONNANCE.csv non trouvé!
    echo Ce fichier est requis pour le fonctionnement de l'application.
    pause
    exit /b 1
)

echo ✅ Fichiers vérifiés
echo 🚀 Lancement de l'application...
echo.

REM Lancer l'application avec les arguments
PrescriptionManager.exe %*

REM Pause si l'application se ferme immédiatement
if %ERRORLEVEL% neq 0 (
    echo.
    echo ❌ L'application s'est fermée avec une erreur
    pause
)
'''
        
        launcher_path = self.dist_dir / "run_prescription.bat"
        with open(launcher_path, 'w', encoding='utf-8') as f:
            f.write(launcher_content)
        
        print(f"✅ Script de lancement créé: {launcher_path}")
        return launcher_path
    
    def create_readme(self):
        """Crée un README pour Windows"""
        print("📖 Création du README Windows...")
        
        readme_content = '''# Gestion d'Ordonnances Médicales - Windows

## 🏥 Application de Gestion d'Ordonnances

Application professionnelle pour la gestion d'ordonnances médicales avec interface graphique intuitive.

## 📋 Fonctionnalités

- ✅ Interface graphique complète
- ✅ Base de données de 5145 médicaments français
- ✅ Autocomplétion intelligente
- ✅ Génération PDF professionnelle
- ✅ Impression directe
- ✅ Gestion des patientes

## 🚀 Installation et Utilisation

### Méthode 1: Double-clic
1. Double-cliquez sur `PrescriptionManager.exe`
2. L'application s'ouvrira avec l'interface graphique

### Méthode 2: Script de lancement
1. Double-cliquez sur `run_prescription.bat`
2. Ou lancez depuis l'invite de commande:
   ```
   run_prescription.bat --first-name=Marie --last-name=Dupont --age=35
   ```

### Méthode 3: Ligne de commande
```
PrescriptionManager.exe --first-name=Marie --last-name=Dupont --age=35
```

## 📁 Fichiers Requis

- `PrescriptionManager.exe` - Exécutable principal
- `LISTE_MEDICAMENTS_ORDONNANCE.csv` - Base de données des médicaments
- `icon.ico` - Icône de l'application
- `README.md` - Documentation

## 🎯 Utilisation

1. **Lancer l'application** avec les informations patiente
2. **Ajouter des médicaments** en utilisant l'autocomplétion
3. **Générer un PDF** avec le bouton "Sauvegarder PDF"
4. **Imprimer** directement avec le bouton "Imprimer"

## 🔧 Arguments de Ligne de Commande

- `--first-name=Prénom` - Prénom de la patiente
- `--last-name=Nom` - Nom de famille de la patiente
- `--age=Âge` - Âge de la patiente

## 📞 Support

Pour toute question ou problème, contactez le Dr OUNISSI Yasmina Epse DJARI.

---
© 2024 - Gestion d'Ordonnances Médicales
'''
        
        readme_path = self.dist_dir / "README.md"
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(readme_content)
        
        print(f"✅ README créé: {readme_path}")
        return readme_path
    
    def build(self):
        """Lance le build complet"""
        print("🏗️  Build Windows - Gestion d'Ordonnances")
        print("=" * 50)
        
        try:
            # Étapes du build
            self.clean_build()
            
            if not self.install_dependencies():
                return False
            
            if not self.build_executable():
                return False
            
            if not self.copy_files():
                return False
            
            self.create_launcher_script()
            self.create_readme()
            
            print("\n" + "=" * 50)
            print("✅ Build Windows terminé avec succès!")
            print(f"📁 Répertoire de distribution: {self.dist_dir}")
            print("\n📋 Fichiers créés:")
            for file in self.dist_dir.iterdir():
                print(f"   📄 {file.name}")
            
            print("\n🎯 Instructions d'utilisation:")
            print("   1. Copiez le dossier 'dist_windows' sur un PC Windows")
            print("   2. Double-cliquez sur 'PrescriptionManager.exe'")
            print("   3. Ou utilisez 'run_prescription.bat' pour le lancement")
            
            return True
            
        except Exception as e:
            print(f"❌ Erreur lors du build: {e}")
            return False

if __name__ == "__main__":
    builder = WindowsBuilder()
    success = builder.build()
    
    if success:
        print("\n🎉 Build Windows réussi!")
        print("📦 L'application est prête pour Windows!")
    else:
        print("\n❌ Échec du build Windows")
        sys.exit(1)

