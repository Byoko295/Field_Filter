#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de test automatique pour search_csv.py
"""

import csv
import json
import os
from pathlib import Path
from search_csv import load_lexicon, get_search_terms, search_csv, save_results


def test_lexicon_loading():
    """Test 1: Chargement du lexicon"""
    print("=" * 60)
    print("TEST 1: Chargement du lexicon")
    print("=" * 60)
    
    lexicon = load_lexicon()
    
    if lexicon:
        print(f"✓ Lexicon chargé avec succès")
        print(f"✓ Nombre de groupes de mots-clés: {len(lexicon)}")
        print(f"✓ Groupes disponibles: {', '.join(list(lexicon.keys())[:5])}...")
        return True
    else:
        print("❌ Échec du chargement du lexicon")
        return False


def test_search_terms_expansion():
    """Test 2: Expansion des termes de recherche"""
    print("\n" + "=" * 60)
    print("TEST 2: Expansion des termes de recherche")
    print("=" * 60)
    
    lexicon = load_lexicon()
    
    # Test avec un mot-clé dans le lexicon
    print("\n📝 Test avec 'bois' (dans le lexicon):")
    terms = get_search_terms("bois", lexicon)
    print(f"   Termes trouvés: {len(terms)}")
    print(f"   Liste: {', '.join(terms[:5])}...")
    
    # Test avec un mot-clé hors lexicon
    print("\n📝 Test avec 'pizza' (hors lexicon):")
    terms = get_search_terms("pizza", lexicon)
    print(f"   Termes trouvés: {len(terms)}")
    print(f"   Liste: {', '.join(terms)}")
    
    return True


def test_csv_search():
    """Test 3: Recherche dans les fichiers CSV"""
    print("\n" + "=" * 60)
    print("TEST 3: Recherche dans les fichiers CSV")
    print("=" * 60)
    
    lexicon = load_lexicon()
    csv_files = list(Path('.').glob('*.csv'))
    
    if not csv_files:
        print("❌ Aucun fichier CSV trouvé")
        return False
    
    print(f"\n✓ {len(csv_files)} fichier(s) CSV trouvé(s)")
    
    # Test recherche "bois"
    print("\n📝 Test recherche 'bois':")
    total_results = 0
    
    for csv_file in csv_files:
        results, fieldnames = search_csv(csv_file, "bois", lexicon)
        print(f"   {csv_file.name}: {len(results)} résultat(s)")
        total_results += len(results)
    
    print(f"\n✓ Total: {total_results} résultat(s) trouvé(s)")
    
    # Test recherche "plomberie"
    print("\n📝 Test recherche 'plomberie':")
    total_results = 0
    
    for csv_file in csv_files:
        results, fieldnames = search_csv(csv_file, "plomberie", lexicon)
        print(f"   {csv_file.name}: {len(results)} résultat(s)")
        total_results += len(results)
    
    print(f"\n✓ Total: {total_results} résultat(s) trouvé(s)")
    
    return True


def test_output_file():
    """Test 4: Création du fichier de sortie"""
    print("\n" + "=" * 60)
    print("TEST 4: Création du fichier de sortie")
    print("=" * 60)
    
    lexicon = load_lexicon()
    csv_files = list(Path('.').glob('*.csv'))
    
    if not csv_files:
        print("❌ Aucun fichier CSV trouvé")
        return False
    
    # Rechercher et sauvegarder
    print("\n📝 Test avec 'bois':")
    results, fieldnames = search_csv(csv_files[0], "bois", lexicon)
    
    if results:
        output_file = save_results(results, fieldnames, "bois", "test_resultats_bois.csv")
        
        if output_file and os.path.exists(output_file):
            print(f"✓ Fichier créé: {output_file}")
            
            # Vérifier le contenu
            with open(output_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                print(f"✓ Nombre de lignes dans le fichier: {len(rows)}")
                
                # Afficher un exemple
                if rows:
                    print(f"\n📄 Exemple de résultat (première ligne):")
                    first_row = rows[0]
                    for key in list(first_row.keys())[:3]:
                        value = first_row[key][:50] if first_row[key] else ""
                        print(f"   {key}: {value}...")
            
            # Nettoyer
            os.remove(output_file)
            print(f"\n✓ Fichier de test supprimé")
            
            return True
        else:
            print("❌ Échec de la création du fichier")
            return False
    else:
        print("ℹ️  Aucun résultat trouvé pour créer le fichier de test")
        return True


def test_edge_cases():
    """Test 5: Cas limites"""
    print("\n" + "=" * 60)
    print("TEST 5: Cas limites")
    print("=" * 60)
    
    lexicon = load_lexicon()
    csv_files = list(Path('.').glob('*.csv'))
    
    if not csv_files:
        print("❌ Aucun fichier CSV trouvé")
        return False
    
    # Test avec mot-clé vide
    print("\n📝 Test avec mot-clé vide:")
    terms = get_search_terms("", lexicon)
    print(f"   Termes: {terms}")
    
    # Test avec caractères spéciaux
    print("\n📝 Test avec caractères spéciaux:")
    results, _ = search_csv(csv_files[0], "café", lexicon)
    print(f"   Résultats pour 'café': {len(results)}")
    
    # Test avec majuscules
    print("\n📝 Test insensibilité à la casse:")
    results1, _ = search_csv(csv_files[0], "BOIS", lexicon)
    results2, _ = search_csv(csv_files[0], "bois", lexicon)
    print(f"   'BOIS': {len(results1)} résultats")
    print(f"   'bois': {len(results2)} résultats")
    if len(results1) == len(results2):
        print("   ✓ Recherche insensible à la casse confirmée")
    
    return True


def main():
    """Exécuter tous les tests"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "TESTS AUTOMATIQUES - SEARCH_CSV.PY" + " " * 13 + "║")
    print("╚" + "=" * 58 + "╝")
    print()
    
    tests = [
        test_lexicon_loading,
        test_search_terms_expansion,
        test_csv_search,
        test_output_file,
        test_edge_cases
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"\n❌ Erreur lors du test: {e}")
            results.append(False)
    
    # Résumé
    print("\n" + "=" * 60)
    print("RÉSUMÉ DES TESTS")
    print("=" * 60)
    
    passed = sum(results)
    total = len(results)
    
    print(f"\n✓ Tests réussis: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 Tous les tests sont passés avec succès!")
    else:
        print(f"\n⚠️  {total - passed} test(s) ont échoué")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
