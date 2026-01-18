#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de recherche dans les fichiers CSV avec expansion lexicale
Permet de rechercher un mot-clé et ses termes associés dans des fichiers CSV
"""

import csv
import json
import os
from datetime import datetime
from pathlib import Path


def load_lexicon(lexicon_file='lexicon.json'):
    """Charge le fichier lexicon contenant les groupes de mots-clés associés"""
    try:
        with open(lexicon_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"⚠️  Fichier {lexicon_file} non trouvé. Recherche sans expansion lexicale.")
        return {}
    except json.JSONDecodeError:
        print(f"⚠️  Erreur de lecture du fichier {lexicon_file}. Recherche sans expansion lexicale.")
        return {}


def get_search_terms(keyword, lexicon):
    """
    Retourne la liste des termes de recherche (mot-clé + termes associés)
    """
    keyword_lower = keyword.lower()
    search_terms = [keyword_lower]
    
    # Chercher si le mot-clé existe dans le lexicon
    if keyword_lower in lexicon:
        search_terms.extend([term.lower() for term in lexicon[keyword_lower]])
        print(f"✓ Termes associés trouvés dans le lexicon: {', '.join(lexicon[keyword_lower])}")
    else:
        print(f"ℹ️  Aucun terme associé trouvé pour '{keyword}' dans le lexicon.")
        print(f"   Recherche uniquement du mot-clé '{keyword}'")
    
    return search_terms


def search_in_row(row, search_terms, primary_keyword=None):
    """
    Vérifie si au moins un des termes de recherche est présent dans la ligne
    Avec correspondance de mots entiers pour plus de pertinence
    """
    import re
    
    # Convertir toute la ligne en une seule chaîne pour la recherche
    row_text = ' '.join(str(value).lower() for value in row.values())
    
    # Vérifier si au moins un terme est présent (correspondance de mots entiers)
    for term in search_terms:
        # Créer un pattern pour correspondance de mot entier
        # \b assure que c'est un mot complet, pas une partie d'un autre mot
        pattern = r'\b' + re.escape(term) + r'\b'
        
        if re.search(pattern, row_text):
            return True
    
    return False


def search_csv(csv_file, keyword, lexicon, relevance_mode=True):
    """
    Recherche le mot-clé et ses termes associés dans un fichier CSV
    Retourne les lignes correspondantes avec score de pertinence
    """
    search_terms = get_search_terms(keyword, lexicon)
    results = []
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            fieldnames = reader.fieldnames
            
            for row in reader:
                if search_in_row(row, search_terms, keyword.lower()):
                    if relevance_mode:
                        # Calculer un score de pertinence
                        score = calculate_relevance_score(row, keyword.lower(), search_terms)
                        row['_relevance_score'] = score
                    results.append(row)
        
        # Trier par pertinence si activé
        if relevance_mode and results:
            results.sort(key=lambda x: x.get('_relevance_score', 0), reverse=True)
            # Retirer le score avant de retourner
            for row in results:
                row.pop('_relevance_score', None)
        
        return results, fieldnames
    
    except FileNotFoundError:
        print(f"❌ Fichier {csv_file} non trouvé.")
        return [], []
    except Exception as e:
        print(f"❌ Erreur lors de la lecture de {csv_file}: {e}")
        return [], []


def calculate_relevance_score(row, primary_keyword, search_terms):
    """
    Calcule un score de pertinence pour une ligne
    Score plus élevé = plus pertinent
    """
    import re
    
    score = 0
    row_text = ' '.join(str(value).lower() for value in row.values())
    
    # Score pour le mot-clé principal (poids: 10)
    primary_pattern = r'\b' + re.escape(primary_keyword) + r'\b'
    primary_matches = len(re.findall(primary_pattern, row_text))
    score += primary_matches * 10
    
    # Score pour les termes associés (poids: 3)
    for term in search_terms:
        if term != primary_keyword:
            term_pattern = r'\b' + re.escape(term) + r'\b'
            term_matches = len(re.findall(term_pattern, row_text))
            score += term_matches * 3
    
    # Bonus si le mot-clé est dans le titre (poids: 5)
    if 'title' in row and row['title']:
        if re.search(primary_pattern, row['title'].lower()):
            score += 5
    
    # Bonus si le mot-clé est dans l'URL (poids: 3)
    if 'input_url' in row and row['input_url']:
        if re.search(primary_pattern, row['input_url'].lower()):
            score += 3
    
    return score


def save_results(results, fieldnames, keyword, output_file=None):
    """
    Sauvegarde les résultats dans un nouveau fichier CSV
    """
    if not results:
        print("ℹ️  Aucun résultat à sauvegarder.")
        return None
    
    # Générer un nom de fichier si non fourni
    if output_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"resultats_{keyword}_{timestamp}.csv"
    
    try:
        with open(output_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)
        
        print(f"✓ Résultats sauvegardés dans: {output_file}")
        return output_file
    
    except Exception as e:
        print(f"❌ Erreur lors de la sauvegarde: {e}")
        return None


def main():
    """
    Fonction principale
    """
    print("=" * 60)
    print("  RECHERCHE CSV AVEC EXPANSION LEXICALE")
    print("=" * 60)
    print()
    
    # Charger le lexicon
    lexicon = load_lexicon()
    print()
    
    # Demander le mot-clé à rechercher
    keyword = input("🔍 Entrez le mot-clé à rechercher: ").strip()
    
    if not keyword:
        print("❌ Aucun mot-clé fourni. Arrêt du programme.")
        return
    
    print()
    print("-" * 60)
    
    # Lister les fichiers CSV disponibles dans le répertoire courant
    csv_files = list(Path('.').glob('*.csv'))
    
    if not csv_files:
        print("❌ Aucun fichier CSV trouvé dans le répertoire courant.")
        return
    
    print(f"📁 Fichiers CSV trouvés: {len(csv_files)}")
    for i, f in enumerate(csv_files, 1):
        print(f"   {i}. {f.name}")
    print()
    
    # Demander quels fichiers rechercher
    choice = input("Rechercher dans tous les fichiers? (o/n): ").strip().lower()
    
    if choice == 'o' or choice == 'oui':
        files_to_search = csv_files
    else:
        file_choice = input("Entrez le numéro du fichier (ou le nom): ").strip()
        try:
            if file_choice.isdigit():
                idx = int(file_choice) - 1
                if 0 <= idx < len(csv_files):
                    files_to_search = [csv_files[idx]]
                else:
                    print("❌ Numéro invalide.")
                    return
            else:
                files_to_search = [Path(file_choice)]
        except:
            print("❌ Choix invalide.")
            return
    
    print()
    print("-" * 60)
    print(f"🔎 Recherche en cours pour: '{keyword}'")
    print("-" * 60)
    print()
    
    # Rechercher dans les fichiers sélectionnés
    all_results = []
    all_fieldnames = None
    
    for csv_file in files_to_search:
        print(f"📄 Recherche dans: {csv_file.name}...")
        results, fieldnames = search_csv(csv_file, keyword, lexicon)
        
        if results:
            print(f"   ✓ {len(results)} résultat(s) trouvé(s)")
            all_results.extend(results)
            if all_fieldnames is None:
                all_fieldnames = fieldnames
        else:
            print(f"   ℹ️  Aucun résultat")
        print()
    
    # Afficher le résumé
    print("=" * 60)
    print(f"📊 RÉSUMÉ")
    print("=" * 60)
    print(f"Total de résultats trouvés: {len(all_results)}")
    print()
    
    # Sauvegarder les résultats
    if all_results:
        save_results(all_results, all_fieldnames, keyword)
        print()
        print("✅ Recherche terminée avec succès!")
    else:
        print("ℹ️  Aucun résultat à sauvegarder.")
    
    print("=" * 60)


if __name__ == "__main__":
    main()
