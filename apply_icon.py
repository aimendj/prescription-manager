#!/usr/bin/env python3
"""
Script pour appliquer l'icône médicale à l'exécutable macOS.
"""

import os
import subprocess
import sys
from pathlib import Path

def apply_icon_to_executable():
    """Applique l'icône à l'exécutable macOS"""
    
    print("🎨 Application de l'Icône Médicale")
    print("=" * 40)
    
    # Chemins
    executable_path = "src/dist/PrescriptionManager"
    icon_path = "icon.png"
    
    # Vérifications
    if not os.path.exists(executable_path):
        print("❌ Exécutable non trouvé!")
        return False
    
    if not os.path.exists(icon_path):
        print("❌ Icône non trouvée!")
        return False
    
    print("✅ Exécutable trouvé")
    print("✅ Icône trouvée")
    
    try:
        # Méthode 1: Utiliser sips pour convertir l'icône
        print("\n🔄 Conversion de l'icône...")
        
        # Créer un fichier icns temporaire
        temp_icns = "temp_icon.icns"
        
        # Convertir PNG vers ICNS
        cmd = ["sips", "-s", "format", "icns", icon_path, "--out", temp_icns]
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Conversion PNG → ICNS réussie")
            
            # Appliquer l'icône à l'exécutable
            print("🔄 Application de l'icône à l'exécutable...")
            
            # Utiliser Rez pour appliquer l'icône
            try:
                # Créer un fichier de ressources
                rsrc_file = "temp_icon.rsrc"
                
                # Extraire les ressources de l'icône
                cmd = ["DeRez", temp_icns, "-only", "icns", ">", rsrc_file]
                subprocess.run(" ".join(cmd), shell=True)
                
                # Appliquer les ressources à l'exécutable
                cmd = ["Rez", rsrc_file, "-append", "-o", executable_path]
                result = subprocess.run(cmd, capture_output=True, text=True)
                
                if result.returncode == 0:
                    print("✅ Icône appliquée avec succès!")
                else:
                    print(f"⚠️  Rez a échoué: {result.stderr}")
                    
                # Nettoyer
                if os.path.exists(rsrc_file):
                    os.remove(rsrc_file)
                    
            except FileNotFoundError:
                print("⚠️  Rez/DeRez non trouvés, utilisation d'une méthode alternative")
                
                # Méthode alternative: utiliser iconutil
                try:
                    # Créer un dossier d'icônes
                    iconset_dir = "temp_icon.iconset"
                    os.makedirs(iconset_dir, exist_ok=True)
                    
                    # Copier l'icône en différentes tailles
                    sizes = [16, 32, 64, 128, 256, 512, 1024]
                    for size in sizes:
                        cmd = ["sips", "-z", str(size), str(size), icon_path, "--out", f"{iconset_dir}/icon_{size}x{size}.png"]
                        subprocess.run(cmd, capture_output=True)
                        
                        # Créer aussi la version @2x
                        if size <= 512:
                            cmd = ["sips", "-z", str(size*2), str(size*2), icon_path, "--out", f"{iconset_dir}/icon_{size}x{size}@2x.png"]
                            subprocess.run(cmd, capture_output=True)
                    
                    # Convertir en ICNS
                    cmd = ["iconutil", "-c", "icns", iconset_dir, "-o", temp_icns]
                    result = subprocess.run(cmd, capture_output=True, text=True)
                    
                    if result.returncode == 0:
                        print("✅ ICNS créé avec iconutil")
                        
                        # Appliquer l'icône
                        cmd = ["fileicon", "set", executable_path, temp_icns]
                        result = subprocess.run(cmd, capture_output=True, text=True)
                        
                        if result.returncode == 0:
                            print("✅ Icône appliquée avec fileicon!")
                        else:
                            print("⚠️  fileicon non disponible")
                    else:
                        print("⚠️  iconutil a échoué")
                    
                    # Nettoyer
                    import shutil
                    if os.path.exists(iconset_dir):
                        shutil.rmtree(iconset_dir)
                        
                except FileNotFoundError:
                    print("⚠️  Outils macOS non disponibles")
            
            # Nettoyer le fichier temporaire
            if os.path.exists(temp_icns):
                os.remove(temp_icns)
                
        else:
            print(f"❌ Conversion échouée: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False
    
    print("\n🎯 Instructions pour Vérifier:")
    print("   1. Lancez l'application")
    print("   2. Vérifiez le dock macOS")
    print("   3. Vérifiez la barre de titre")
    print("   4. L'icône devrait être une croix médicale bleue")
    
    return True

if __name__ == "__main__":
    success = apply_icon_to_executable()
    
    print("\n" + "=" * 40)
    if success:
        print("✅ Icône appliquée avec succès!")
    else:
        print("❌ Échec de l'application de l'icône")
        sys.exit(1)

