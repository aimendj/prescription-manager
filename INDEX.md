# 📚 Documentation - Gestion d'Ordonnances Médicales

## 🏥 Application de Gestion d'Ordonnances
**Dr OUNISSI Yasmina Epse DJARI**

---

## 📖 Guide de Documentation

### 🍎 Pour macOS

| Document | Description |
|----------|-------------|
| **[README.md](README.md)** | Documentation principale et guide d'utilisation macOS |
| **[TUTORIEL.md](TUTORIEL.md)** | Tutoriel complet en français pour macOS |
| **[src/build.py](src/build.py)** | Script de build automatique pour macOS |

**Démarrage rapide macOS** :
```bash
# Build
python3 src/build.py

# Lancer
open src/dist/PrescriptionManager.app
```

---

### 🪟 Pour Windows

| Document | Description |
|----------|-------------|
| **[DEMARRAGE_RAPIDE_WINDOWS.md](DEMARRAGE_RAPIDE_WINDOWS.md)** | ⭐ **Commencez ici** - Guide simple et rapide |
| **[GUIDE_UTILISATION_BAT.md](GUIDE_UTILISATION_BAT.md)** | 🔨 **Comment utiliser le fichier .BAT** |
| **[GUIDE_VISUEL_BAT.md](GUIDE_VISUEL_BAT.md)** | 🖼️ **Guide visuel pas à pas avec images** |
| **[INSTALLATION_WINDOWS.md](INSTALLATION_WINDOWS.md)** | Installation de Python sur Windows |
| **[build_windows_instructions.md](build_windows_instructions.md)** | Instructions détaillées de build Windows |
| **[IMPRESSION_WINDOWS.md](IMPRESSION_WINDOWS.md)** | 🖨️ **Guide d'impression sur Windows** |
| **[build_windows.bat](build_windows.bat)** | Script Batch pour build automatique |
| **[build_windows.ps1](build_windows.ps1)** | Script PowerShell pour build automatique |

**Démarrage rapide Windows** :

1. **Installer Python** : Voir [INSTALLATION_WINDOWS.md](INSTALLATION_WINDOWS.md)
2. **Lancer le build** : Double-cliquer sur `build_windows.bat`
3. **Utiliser l'app** : Ouvrir `dist_windows/PrescriptionManager.exe`

---

## 🚀 Liens Rapides

### Pour Débutants

1. **Windows** → [DEMARRAGE_RAPIDE_WINDOWS.md](DEMARRAGE_RAPIDE_WINDOWS.md)
2. **macOS** → [TUTORIEL.md](TUTORIEL.md)

### Pour Développeurs

1. **Architecture** → [README.md](README.md)
2. **Build macOS** → [src/build.py](src/build.py)
3. **Build Windows** → [build_windows_instructions.md](build_windows_instructions.md)

---

## 📁 Structure du Projet

```
ordonnance/
├── 📄 INDEX.md                          # ← Vous êtes ici
├── 📄 README.md                         # Documentation principale
├── 📄 TUTORIEL.md                       # Tutoriel macOS
│
├── 🪟 WINDOWS/
│   ├── DEMARRAGE_RAPIDE_WINDOWS.md     # Démarrage rapide
│   ├── INSTALLATION_WINDOWS.md          # Installation Python
│   ├── build_windows_instructions.md    # Instructions détaillées
│   ├── build_windows.bat                # Script Batch
│   └── build_windows.ps1                # Script PowerShell
│
├── 🍎 macOS/
│   ├── src/build.py                     # Script de build
│   └── src/dist/PrescriptionManager.app # Application macOS
│
├── 📊 Données/
│   └── LISTE_MEDICAMENTS_ORDONNANCE.csv # Base de données
│
└── 🎨 Ressources/
    ├── icon.ico                         # Icône Windows
    └── icon.png                         # Icône macOS/PNG
```

---

## ✨ Fonctionnalités

- ✅ **Interface graphique** intuitive
- ✅ **Base de données** de 5145 médicaments français
- ✅ **Autocomplétion** intelligente
- ✅ **Génération PDF** professionnelle
- ✅ **Impression directe** (macOS & Windows)
- ✅ **Gestion des patientes**
- ✅ **Multi-plateforme** (macOS & Windows)

---

## 🎯 Workflow Recommandé

### Première Utilisation - Windows

1. **Lire** : [INSTALLATION_WINDOWS.md](INSTALLATION_WINDOWS.md)
2. **Installer** : Python 3.9+
3. **Suivre** : [DEMARRAGE_RAPIDE_WINDOWS.md](DEMARRAGE_RAPIDE_WINDOWS.md)
4. **Build** : Double-cliquer `build_windows.bat`
5. **Utiliser** : `dist_windows/PrescriptionManager.exe`

### Première Utilisation - macOS

1. **Lire** : [TUTORIEL.md](TUTORIEL.md)
2. **Build** : `python3 src/build.py`
3. **Utiliser** : `open src/dist/PrescriptionManager.app`

---

## 🔧 Support Technique

### Questions Fréquentes

**Q: Python n'est pas installé sur Windows**
→ Voir [INSTALLATION_WINDOWS.md](INSTALLATION_WINDOWS.md)

**Q: Comment créer l'application sur Windows ?**
→ Voir [DEMARRAGE_RAPIDE_WINDOWS.md](DEMARRAGE_RAPIDE_WINDOWS.md)

**Q: Comment utiliser l'application ?**
→ Voir [TUTORIEL.md](TUTORIEL.md) ou [README.md](README.md)

**Q: L'application ne se lance pas**
→ Vérifier que `LISTE_MEDICAMENTS_ORDONNANCE.csv` est présent

---

## 📞 Contact

**Dr OUNISSI Yasmina Epse DJARI**
- Spécialiste en gynécologie obstétrique
- Ancienne maître assistante des hôpitaux d'Alger
- Ordre des Médecins: 16/3773
- Cité CENESTAL Bt D N50 Réghaïa
- Tél: 023 62 71 14 / 0555 60 22 32

---

© 2024 - Gestion d'Ordonnances Médicales
