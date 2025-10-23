#!/usr/bin/env python3
"""
Lance le bundle macOS avec des arguments par défaut.
"""

import subprocess
import sys
from pathlib import Path

def launch_bundle_with_args():
    """Lance le bundle avec des arguments"""
    
    print("🚀 Lancement du Bundle macOS")
    print("=" * 40)
    
    bundle_path = Path("src/dist/PrescriptionManager.app")
    
    if not bundle_path.exists():
        print("❌ Bundle non trouvé!")
        return False
    
    print("✅ Bundle trouvé")
    
    # Arguments par défaut
    args = [
        "--first-name=Marie",
        "--last-name=Dupont", 
        "--age=35"
    ]
    
    print(f"📋 Arguments: {' '.join(args)}")
    
    try:
        # Lancer le bundle avec les arguments
        cmd = ["open", str(bundle_path), "--args"] + args
        
        print("🔄 Lancement en cours...")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Bundle lancé avec succès!")
            print("\n🎯 Vérifications:")
            print("   1. L'icône médicale devrait être visible dans le dock")
            print("   2. L'interface graphique devrait s'ouvrir")
            print("   3. Les informations patiente devraient être pré-remplies")
            print("   4. L'icône devrait être une croix médicale bleue")
        else:
            print(f"❌ Erreur: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Erreur lors du lancement: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = launch_bundle_with_args()
    
    print("\n" + "=" * 40)
    if success:
        print("✅ Bundle lancé avec succès!")
        print("🎉 L'icône médicale devrait maintenant être visible!")
    else:
        print("❌ Échec du lancement")
        sys.exit(1)

