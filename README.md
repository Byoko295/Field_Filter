# Recherche CSV avec Expansion Lexicale

Ce script permet de rechercher un mot-clé dans des fichiers CSV et d'inclure automatiquement les termes lexicalement associés.

## 📋 Description

Lorsque vous recherchez un mot-clé (par exemple "bois"), le script trouvera également toutes les lignes contenant des termes associés comme "charpentier", "menuisier", "ébéniste", etc.

## 🚀 Installation

Aucune installation particulière n'est nécessaire. Le script utilise uniquement des bibliothèques Python standard.

**Prérequis:** Python 3.6 ou supérieur

## 📖 Utilisation

### Méthode 1 : Exécution simple

```bash
python search_csv.py
```

Le script vous guidera interactivement :
1. Entrez le mot-clé à rechercher
2. Choisissez les fichiers CSV à analyser
3. Les résultats seront sauvegardés automatiquement

### Méthode 2 : Depuis l'explorateur de fichiers

Double-cliquez sur `search_csv.py` (si Python est configuré)

## 📁 Structure des fichiers

```
.
├── search_csv.py          # Script principal
├── lexicon.json           # Dictionnaire des termes associés
├── First.csv              # Vos fichiers CSV
├── Second.csv
└── README.md              # Ce fichier
```

## 🔧 Configuration du lexicon

Le fichier `lexicon.json` contient les groupes de mots-clés associés. Vous pouvez facilement l'enrichir :

```json
{
  "bois": ["charpentier", "menuisier", "ébéniste", "scierie"],
  "plomberie": ["plombier", "sanitaire", "chauffage"],
  "votre_mot_clé": ["terme1", "terme2", "terme3"]
}
```

### Ajouter un nouveau groupe de mots-clés

1. Ouvrez `lexicon.json`
2. Ajoutez une nouvelle entrée :
   ```json
   "votre_mot_clé": ["terme_associé1", "terme_associé2", "terme_associé3"]
   ```
3. Sauvegardez le fichier

## 📊 Exemple d'utilisation

```
🔍 Entrez le mot-clé à rechercher: bois

✓ Termes associés trouvés dans le lexicon: charpentier, menuisier, ébéniste, scierie, bûcheron

📁 Fichiers CSV trouvés: 2
   1. First.csv
   2. Second.csv

Rechercher dans tous les fichiers? (o/n): o

🔎 Recherche en cours pour: 'bois'

📄 Recherche dans: First.csv...
   ✓ 45 résultat(s) trouvé(s)

📄 Recherche dans: Second.csv...
   ✓ 38 résultat(s) trouvé(s)

📊 RÉSUMÉ
Total de résultats trouvés: 83

✓ Résultats sauvegardés dans: resultats_bois_20250118_143052.csv
```

## 🎯 Fonctionnalités

- ✅ Recherche insensible à la casse
- ✅ Expansion lexicale automatique
- ✅ Recherche dans toutes les colonnes du CSV
- ✅ Suppression automatique des doublons
- ✅ Fichier de sortie horodaté
- ✅ Statistiques détaillées
- ✅ Interface interactive

## 📝 Format du fichier de sortie

Le fichier de résultats est un CSV avec :
- Le même format que les fichiers d'entrée
- Toutes les colonnes originales
- Uniquement les lignes correspondant à la recherche
- Nom du fichier : `resultats_{mot-clé}_{date}_{heure}.csv`

## 🔍 Groupes de mots-clés disponibles

Le lexicon inclut par défaut les groupes suivants :
- **bois** : charpentier, menuisier, ébéniste, scierie, bûcheron...
- **construction** : maçon, maçonnerie, bâtiment, gros œuvre...
- **plomberie** : plombier, sanitaire, chauffage, tuyauterie...
- **électricité** : électricien, installation électrique, câblage...
- **peinture** : peintre, décoration, revêtement, façade...
- **toiture** : couvreur, couverture, zinguerie, charpente...
- **jardin** : paysagiste, espaces verts, aménagement paysager...
- **immobilier** : agence immobilière, transaction, location...
- **automobile** : garage, mécanique, carrosserie, réparation...
- **santé** : médecin, cabinet médical, soins, thérapie...
- **restaurant** : cuisine, gastronomie, traiteur, chef...
- **coiffure** : coiffeur, salon de coiffure, esthétique...
- **informatique** : développeur, web, site internet, logiciel...
- **assurance** : courtier, mutuelle, prévoyance, assureur...
- **avocat** : cabinet d'avocat, juridique, droit, conseil...

## 💡 Conseils

1. **Recherche large** : Utilisez des mots-clés génériques (ex: "bois") pour obtenir tous les résultats associés
2. **Recherche précise** : Si le mot-clé n'est pas dans le lexicon, seul ce mot exact sera recherché
3. **Enrichir le lexicon** : Ajoutez vos propres groupes de mots-clés selon vos besoins
4. **Vérifier les résultats** : Ouvrez le fichier CSV généré pour vérifier la pertinence des résultats

## ❓ Dépannage

**Problème** : "Aucun fichier CSV trouvé"
- **Solution** : Assurez-vous que les fichiers CSV sont dans le même dossier que le script

**Problème** : "Fichier lexicon.json non trouvé"
- **Solution** : Le script fonctionnera quand même, mais sans expansion lexicale

**Problème** : Erreur d'encodage
- **Solution** : Les fichiers CSV doivent être encodés en UTF-8

## 📧 Support

Pour toute question ou suggestion d'amélioration, n'hésitez pas à demander !

---

**Version** : 1.0  
**Date** : Janvier 2025
