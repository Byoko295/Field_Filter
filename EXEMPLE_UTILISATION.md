# 📚 Guide d'Utilisation - Exemples Pratiques

## Exemple 1 : Recherche simple avec "bois"

### Lancement du script
```bash
python3 search_csv.py
```

### Interaction
```
🔍 Entrez le mot-clé à rechercher: bois

✓ Termes associés trouvés dans le lexicon: charpentier, menuisier, ébéniste, scierie, bûcheron, charpente, menuiserie, boiserie, parquet, lambris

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

### Résultat
Un nouveau fichier CSV `resultats_bois_20250118_143052.csv` est créé contenant :
- Toutes les lignes avec le mot "bois"
- Toutes les lignes avec "charpentier"
- Toutes les lignes avec "menuisier"
- Toutes les lignes avec "ébéniste"
- etc.

---

## Exemple 2 : Recherche dans un seul fichier

```
🔍 Entrez le mot-clé à rechercher: plomberie

✓ Termes associés trouvés dans le lexicon: plombier, sanitaire, chauffage, tuyauterie, robinetterie, installation sanitaire

📁 Fichiers CSV trouvés: 2
   1. First.csv
   2. Second.csv

Rechercher dans tous les fichiers? (o/n): n

Entrez le numéro du fichier (ou le nom): 1

🔎 Recherche en cours pour: 'plomberie'

📄 Recherche dans: First.csv...
   ✓ 23 résultat(s) trouvé(s)

📊 RÉSUMÉ
Total de résultats trouvés: 23

✓ Résultats sauvegardés dans: resultats_plomberie_20250118_143215.csv
```

---

## Exemple 3 : Recherche d'un mot non présent dans le lexicon

```
🔍 Entrez le mot-clé à rechercher: pizza

ℹ️  Aucun terme associé trouvé pour 'pizza' dans le lexicon.
   Recherche uniquement du mot-clé 'pizza'

📁 Fichiers CSV trouvés: 2
   1. First.csv
   2. Second.csv

Rechercher dans tous les fichiers? (o/n): o

🔎 Recherche en cours pour: 'pizza'

📄 Recherche dans: First.csv...
   ✓ 12 résultat(s) trouvé(s)

📄 Recherche dans: Second.csv...
   ✓ 8 résultat(s) trouvé(s)

📊 RÉSUMÉ
Total de résultats trouvés: 20

✓ Résultats sauvegardés dans: resultats_pizza_20250118_143330.csv
```

**Note** : Même sans termes associés, le script fonctionne et recherche uniquement le mot exact.

---

## Exemple 4 : Ajouter vos propres termes au lexicon

### Situation
Vous voulez rechercher "pizza" et inclure automatiquement "pizzeria", "restaurant italien", "traiteur italien".

### Solution
1. Ouvrez `lexicon.json`
2. Ajoutez cette ligne (n'oubliez pas la virgule après la ligne précédente) :
```json
{
  "bois": ["charpentier", "menuisier", "ébéniste", "scierie", "bûcheron", "charpente", "menuiserie", "boiserie", "parquet", "lambris"],
  "pizza": ["pizzeria", "restaurant italien", "traiteur italien", "pizzaiolo", "four à pizza"]
}
```
3. Sauvegardez le fichier
4. Relancez le script

### Résultat
```
🔍 Entrez le mot-clé à rechercher: pizza

✓ Termes associés trouvés dans le lexicon: pizzeria, restaurant italien, traiteur italien, pizzaiolo, four à pizza

[... recherche avec tous ces termes ...]
```

---

## Cas d'usage pratiques

### 🏗️ Trouver tous les artisans du bâtiment
**Mot-clé** : `construction`
**Trouvera** : maçon, maçonnerie, bâtiment, gros œuvre, béton, ciment, fondation, terrassement

### 🚗 Trouver tous les garages et mécaniciens
**Mot-clé** : `automobile`
**Trouvera** : garage, mécanique, carrosserie, réparation auto, entretien véhicule, pneu

### 🏥 Trouver tous les professionnels de santé
**Mot-clé** : `santé`
**Trouvera** : médecin, cabinet médical, soins, thérapie, kinésithérapeute, ostéopathe, infirmier

### 🏠 Trouver toutes les agences immobilières
**Mot-clé** : `immobilier`
**Trouvera** : agence immobilière, transaction, location, vente, estimation, gestion locative

### 💻 Trouver tous les développeurs et informaticiens
**Mot-clé** : `informatique`
**Trouvera** : développeur, web, site internet, logiciel, maintenance informatique, réseau

---

## Astuces avancées

### 1. Recherche multiple
Pour rechercher plusieurs mots-clés, lancez le script plusieurs fois et combinez les résultats.

### 2. Affiner le lexicon
Si vous obtenez trop de résultats non pertinents, retirez certains termes du lexicon.

### 3. Créer des groupes spécifiques
Créez des groupes très spécifiques pour vos besoins :
```json
"renovation_maison": ["rénovation", "réhabilitation", "restauration", "travaux", "second œuvre"]
```

### 4. Utiliser des termes techniques
Ajoutez des termes techniques spécifiques à votre domaine :
```json
"electricite_industrielle": ["armoire électrique", "automate", "variateur", "onduleur", "transformateur"]
```

---

## ⚠️ Points importants

1. **La recherche est insensible à la casse** : "Bois", "bois", "BOIS" donneront les mêmes résultats
2. **Les résultats incluent toutes les colonnes** : le mot peut être dans l'URL, le titre, la description, etc.
3. **Pas de doublons** : si une ligne correspond à plusieurs termes, elle n'apparaît qu'une fois
4. **Fichiers horodatés** : chaque recherche crée un nouveau fichier avec date et heure

---

## 🎯 Prochaines étapes

1. **Testez avec vos données** : Lancez une recherche sur vos fichiers CSV
2. **Enrichissez le lexicon** : Ajoutez les groupes de mots-clés qui vous intéressent
3. **Analysez les résultats** : Ouvrez les fichiers CSV générés dans Excel ou LibreOffice
4. **Affinez** : Modifiez le lexicon selon la pertinence des résultats

---

**Besoin d'aide ?** N'hésitez pas à demander !
