# 🖼️ Guide Visuel - Utilisation du Fichier .BAT

## 📸 Guide Pas à Pas avec Descriptions Visuelles

---

## 🎯 Objectif

Créer l'application Windows en **double-cliquant** sur un fichier `.bat`

---

## 📋 Étape par Étape

### Étape 1: Trouver le Fichier

```
📁 Explorateur Windows
┌─────────────────────────────────────────────────┐
│  ← →  ↻  📁 ordonnance                          │
├─────────────────────────────────────────────────┤
│  📁 src/                                         │
│  📄 build_windows.bat            ← Ici !        │
│  📄 build_windows.ps1                           │
│  📄 DEMARRAGE_RAPIDE_WINDOWS.md                 │
│  📄 INDEX.md                                    │
│  📄 INSTALLATION_WINDOWS.md                     │
│  📄 README.md                                   │
│  📊 LISTE_MEDICAMENTS_ORDONNANCE.csv            │
└─────────────────────────────────────────────────┘
```

**Action**: Double-cliquer sur `build_windows.bat`

---

### Étape 2: Fenêtre qui S'Ouvre

```
┌─────────────────────────────────────────────────┐
│  ⬜ build_windows.bat                       ✖    │
├─────────────────────────────────────────────────┤
│  C:\Users\VotreNom\ordonnance>build_windows.bat │
│                                                  │
│  ========================================        │
│    Build Windows - Gestion d'Ordonnances        │
│    Dr OUNISSI Yasmina Epse DJARI                │
│  ========================================        │
│                                                  │
│  ✅ Python trouvé                               │
│  ✅ PyInstaller trouvé                          │
│                                                  │
│  🧹 Nettoyage des anciens builds...            │
│  ✅ Anciens builds supprimés                    │
│                                                  │
│  📦 Installation des dépendances...             │
│  █████████░░░░░░░ 60%                          │
│                                                  │
└─────────────────────────────────────────────────┘
```

**Action**: **NE RIEN FAIRE** - Laisser travailler

---

### Étape 3: Installation en Cours

```
┌─────────────────────────────────────────────────┐
│  ⬜ build_windows.bat                       ✖    │
├─────────────────────────────────────────────────┤
│  📦 Installation des dépendances...             │
│  Collecting reportlab>=4.0.0                    │
│  Downloading reportlab-4.4.1-cp39-cp39-win_amd64│
│  Installing collected packages: reportlab...    │
│  ✅ Dépendances installées                      │
│                                                  │
│  🔨 Construction de l'exécutable Windows...     │
│  96 INFO: PyInstaller: 6.16.0                   │
│  124 INFO: Python: 3.9.13                       │
│  135 INFO: Platform: Windows-10                 │
│  ...                                             │
│  Building EXE...                                 │
│  ████████████████░░ 85%                        │
│                                                  │
└─────────────────────────────────────────────────┘
```

**Action**: **ATTENDRE** (2-5 minutes)

---

### Étape 4: Build Terminé

```
┌─────────────────────────────────────────────────┐
│  ⬜ build_windows.bat                       ✖    │
├─────────────────────────────────────────────────┤
│  ✅ Exécutable créé                             │
│                                                  │
│  📋 Copie des fichiers...                       │
│  ✅ LISTE_MEDICAMENTS_ORDONNANCE.csv copié      │
│  ✅ icon.ico copié                              │
│  ✅ icon.png copié                              │
│  ✅ README.md copié                             │
│                                                  │
│  ========================================        │
│  ✅ Build Windows terminé avec succès!          │
│  📁 Répertoire: dist_windows                    │
│                                                  │
│  🎉 L'application est prête pour Windows!       │
│                                                  │
│  Appuyez sur une touche pour continuer...       │
└─────────────────────────────────────────────────┘
```

**Action**: Appuyer sur **n'importe quelle touche**

---

### Étape 5: Résultat Final

```
📁 Explorateur Windows
┌─────────────────────────────────────────────────┐
│  ← →  ↻  📁 ordonnance                          │
├─────────────────────────────────────────────────┤
│  📁 src/                                         │
│  📁 dist_windows/                  ← Nouveau !  │
│  │  ├── 🖥️ PrescriptionManager.exe  ← Ici !    │
│  │  ├── 📊 LISTE_MEDICAMENTS_ORDONNANCE.csv     │
│  │  ├── 🎨 icon.ico                             │
│  │  ├── 🎨 icon.png                             │
│  │  ├── 📄 README.md                            │
│  │  └── 🚀 run_prescription.bat                 │
│  📄 build_windows.bat                           │
│  📄 README.md                                   │
└─────────────────────────────────────────────────┘
```

**Action**: Ouvrir le dossier `dist_windows/`

---

### Étape 6: Lancer l'Application

```
📁 dist_windows/
┌─────────────────────────────────────────────────┐
│  ← →  ↻  📁 dist_windows                        │
├─────────────────────────────────────────────────┤
│  🖥️ PrescriptionManager.exe      ← Double-clic !│
│  📊 LISTE_MEDICAMENTS_ORDONNANCE.csv             │
│  🎨 icon.ico                                     │
│  🎨 icon.png                                     │
│  📄 README.md                                   │
│  🚀 run_prescription.bat                        │
└─────────────────────────────────────────────────┘
```

**Action**: Double-cliquer sur `PrescriptionManager.exe`

---

### Étape 7: Application Lancée !

```
┌─────────────────────────────────────────────────┐
│  Gestion d'Ordonnances - Dr OUNISSI        _ ◻ ✖│
├─────────────────────────────────────────────────┤
│                                                  │
│  Gestion d'Ordonnances Médicales                │
│  [Nouvelle Ordonnance]                          │
│                                                  │
│  ┌─ Informations Patiente ──────────────────┐  │
│  │  Prénom:  [Marie            ]            │  │
│  │  Nom:     [Dupont           ]            │  │
│  │  Âge:     [35               ]            │  │
│  └──────────────────────────────────────────┘  │
│                                                  │
│  ┌─ Ajouter un Médicament ──────────────────┐  │
│  │  Médicament: [Par________]               │  │
│  │              ↓ Paracetamol                │  │
│  │                Paroxétine                 │  │
│  │                                           │  │
│  │  [Ajouter]                                │  │
│  └──────────────────────────────────────────┘  │
│                                                  │
│  [Sauvegarder PDF] [Imprimer]                   │
└─────────────────────────────────────────────────┘
```

**Résultat**: L'application fonctionne ! ✅

---

## 🎨 Icônes et Symboles Expliqués

| Symbole | Signification |
|---------|---------------|
| 📁 | Dossier / Répertoire |
| 📄 | Fichier document |
| 🖥️ | Exécutable (.exe) |
| 🚀 | Script de lancement |
| 📊 | Fichier de données |
| 🎨 | Fichier image/icône |
| ✅ | Opération réussie |
| ❌ | Erreur |
| ⚠️ | Avertissement |
| 🔨 | Construction en cours |
| 📦 | Installation |
| 🧹 | Nettoyage |

---

## ⏱️ Temps Estimés

```
┌─────────────────────────────────────┐
│  Étape              │  Durée        │
├────────────────────┼───────────────┤
│  Trouver .bat      │  10 secondes  │
│  Double-clic       │  1 seconde    │
│  Vérifications     │  5 secondes   │
│  Nettoyage         │  5 secondes   │
│  Installation      │  1-2 minutes  │
│  Build             │  1-3 minutes  │
│  Copie fichiers    │  5 secondes   │
├────────────────────┼───────────────┤
│  TOTAL             │  2-5 minutes  │
└─────────────────────────────────────┘
```

---

## 🚨 Si Quelque Chose Ne Va Pas

### Python Non Trouvé

```
┌─────────────────────────────────────────────────┐
│  ⬜ build_windows.bat                       ✖    │
├─────────────────────────────────────────────────┤
│  ❌ Python non trouvé!                          │
│                                                  │
│  📥 Pour installer Python:                      │
│     1. Allez sur https://www.python.org         │
│     2. Téléchargez Python 3.9+                  │
│     3. Installez en cochant "Add Python..."     │
│     4. Relancez ce script                       │
│                                                  │
│  Appuyez sur une touche pour continuer...       │
└─────────────────────────────────────────────────┘
```

**Solution**: Suivre les instructions → Installer Python → Relancer

---

## 📞 Aide Rapide

```
┌─────────────────────────────────────────────────┐
│  Problème ?                                      │
├─────────────────────────────────────────────────┤
│  1. Lire GUIDE_UTILISATION_BAT.md               │
│  2. Consulter INSTALLATION_WINDOWS.md           │
│  3. Vérifier INDEX.md                           │
│  4. Lire DEMARRAGE_RAPIDE_WINDOWS.md            │
└─────────────────────────────────────────────────┘
```

---

## ✨ Résumé en 5 Secondes

```
1. 📁 Ouvrir ordonnance/
2. 🖱️ Double-clic sur build_windows.bat
3. ⏱️ Attendre 2-5 minutes
4. 📁 Ouvrir dist_windows/
5. 🖱️ Double-clic sur PrescriptionManager.exe
6. 🎉 Terminé !
```

---

© 2024 - Gestion d'Ordonnances Médicales - Dr OUNISSI

