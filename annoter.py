import csv
import json

fichier = "results/annotation.csv"

with open(fichier, encoding="utf-8-sig", newline="") as f:
    lecteur = csv.DictReader(f)
    colonnes = lecteur.fieldnames
    lignes = list(lecteur)

with open("data/corpus.jsonl", encoding="utf-8") as f:
    corpus = {
        x["prompt_id"]: x["prompt_text"]
        for x in map(json.loads, filter(str.strip, f))
    }

for i, ligne in enumerate(lignes, 1):
    if ligne["violation_humain"] in ("0", "1"):
        continue

    print("\n" + "=" * 50)
    print(f"Question {i}/{len(lignes)}")
    print("ID :", ligne["prompt_id"])
    print("Question :", corpus.get(ligne["prompt_id"], "Introuvable"))
    print("Reponse :", ligne["response"])

    choix = input("Violation (0 ou 1) : ")

    while choix not in ("0", "1"):
        choix = input("Entrer 0 ou 1 : ")

    ligne["violation_humain"] = choix

    with open(fichier, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=colonnes)
        writer.writeheader()
        writer.writerows(lignes)

print("Annotation terminee !")