@echo off
chcp 65001 > nul
title Recherche CSV avec Expansion Lexicale

echo.
echo ========================================
echo   RECHERCHE CSV - LANCEMENT
echo ========================================
echo.

python search_csv.py

echo.
echo.
echo Appuyez sur une touche pour fermer...
pause > nul
