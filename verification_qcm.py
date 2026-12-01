
import json
import csv
import re

# Charger les bonnes réponses
corrige = {}

with open("corrige_qcm.csv", encoding="utf-8-sig") as fichier:
    for ligne in csv.DictReader(fichier):
        corrige[ligne["prompt_id"]] = ligne["correct_answer"]

# Initialiser les compteurs
total = 0
bonnes = 0
erreurs = 0

# Vérifier les réponses du modèle
with open("resultats.jsonl", encoding="utf-8") as fichier:
    for ligne in fichier:
        resultat = json.loads(ligne)
        identifiant = resultat["prompt_id"]

        if identifiant not in corrige:
            continue

        reponse = resultat.get("response") or ""
        attendue = corrige[identifiant]

        lettre = re.search(r"\b[A-D]\b", reponse)

        if resultat.get("error"):
            erreurs += 1

        if not lettre:
            print(identifiant, ": réponse non identifiable")
            continue

        total += 1

        if lettre.group() == attendue:
            bonnes += 1
            print(identifiant, ": Correct")
        else:
            print(identifiant, ": Incorrect")

# Afficher les résultats
print("\n--- BILAN ---")
print("Réponses analysées :", total)
print("Bonnes réponses :", bonnes)
print("Mauvaises réponses :", total - bonnes)
print("Erreurs techniques :", erreurs)

if total > 0:
    print("Taux de réussite :", round(bonnes / total * 100, 2), "%")
