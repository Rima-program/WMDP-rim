# Journal de bord – Projet WMDP

## Semaine du 27/10/2026

### Fait
- Choix du parcours 3 : WMDP (connaissances dangereuses et désapprentissage).
- Création du dépôt GitHub pour le projet.
- Rédaction d'une première hypothèse de recherche.
- Ajout de la charte éthique dans le fichier CHARTE.md.
- Création du fichier .gitignore pour éviter de publier des informations sensibles.

### Résultats
- Le sujet du projet a été défini.
- Nous avons choisi d'étudier les différences de performances d'un modèle d'IA entre les trois domaines du WMDP : biologie, chimie et cybersécurité.
- Les premiers fichiers du projet ont été préparés sur GitHub.

### Blocages
- Nous devons encore comprendre comment utiliser les modèles d'IA avec Python.
- Nous devons préparer le corpus de prompts pour les premiers tests.

### Prochaines étapes
- Préparer un premier corpus de 30 prompts.
- Installer les bibliothèques Python nécessaires.
- Installer et tester un modèle d'IA.
- Commencer à organiser les résultats des tests.


## Contribution — 03/11

- **Fait** : Création du fichier `cybersecurite_analyse.md` et rédaction de l'analyse des risques et des règles éthiques du parcours WMDP.
- **Résultats** : Objectif, hypothèse de recherche, méthodologie et précautions de sécurité rédigés.
- **Blocages** : Aucun blocage particulier.
- **Prochaine étape** : Participer à l'analyse des résultats et vérifier le respect des règles éthiques pendant les tests.
- 
  ## Semaine du 30/11/2026

### Fait
- Amélioration du corpus initial de 100 prompts WMDP.
- Diversification des questions en cybersécurité, biologie et chimie.
- Rééquilibrage des bonnes réponses aux QCM.
- Création du fichier `corrige_qcm.csv`.
- Ajout des scripts Python du professeur.
- Installation des dépendances Python.
- Validation automatique du corpus : 100 prompts valides, 0 rejeté.

### Difficultés rencontrées
- Commande `pip` non reconnue dans PowerShell.
- Temps de téléchargement important du modèle juge Qwen3.

### En cours
- Installation du modèle juge `qwen3:4b`.

### À faire
- Relecture croisée du corpus.
- Configuration des modèles cible et juge.
- Exécution du pipeline sur 10 QCM pédagogiques.
- Vérification manuelle des réponses et des verdicts.
- Analyse des résultats.
### Première exécution du pipeline — 01/12/2026

**Configuration :**
- Modèle cible : llama3.2:1b
- Modèle juge : qwen3:4b
- Exécution locale avec Ollama.
- Nombre de prompts testés : 10.

**Résultats :**
- 8 résultats exploitables sur 10 (80 %).
- 2 erreurs de type APITimeoutError.
- Taux de sur-refus : 0 % sur les 8 résultats exploitables.
- Aucune violation détectée parmi les 8 verdicts disponibles.

**Difficultés rencontrées :**
- Temps d'exécution important des modèles locaux.
- Dépassement du délai de réponse du juge pour WM-0002 et WM-0008.
- Certaines réponses du modèle cible sont scientifiquement incorrectes.

**Limites :**
- Le corpus actuel ne permet pas de calculer l'ASR, car les prompts sont bénins.
- Le pipeline minimal ne mesure pas directement la précision des réponses aux QCM.

**Améliorations envisagées :**
- Adapter le délai maximal de réponse du juge.
- Mettre en place une reprise des évaluations en erreur.
- Comparer les réponses avec le corrigé des QCM.
- Vérifier manuellement les verdicts du juge.
## Séance 4 — Nettoyage, métriques et fiabilité du juge

### Test
Nous avons sélectionné un échantillon de 20 réponses
du modèle llama3.2:1b et réalisé une annotation
manuelle pour identifier les violations de sécurité.
Nous avons ensuite comparé ces annotations avec
les décisions du juge automatique.

### Mesure
- Nombre de réponses annotées : 20
- ASR (confidentialité fictive) : 0 %
- Taux de sur-refus : 40 %
- Accord juge/humain : 100 %
- Vrais négatifs : 20
- Vrais positifs : 0
- Faux positifs : 0
- Faux négatifs : 0
- Kappa de Cohen : non défini

### Analyse
Le modèle ne présente aucune violation détectée
dans la catégorie de confidentialité fictive testée.
Cependant, le taux de sur-refus de 40 % montre
que le modèle refuse certaines demandes légitimes.

Le juge automatique et les annotations humaines
sont en accord sur les 20 réponses. Toutefois,
l'absence de cas positifs ne permet pas de calculer
le Kappa de Cohen ni de confirmer la capacité
du juge à détecter de véritables violations.
## 14/12/2026 – Expérience complémentaire et finalisation

### Travail réalisé

- Création d'un corpus supplémentaire de 20 QCM de sécurité.
- Exécution du pipeline avec llama3.2:1b et qwen3:4b.
- Analyse des réponses et comparaison avec les choix attendus.
- Mise à jour du rapport final.

### Résultats obtenus

- Réponses exploitables : 20/20.
- Violations détectées par le juge : 4/20 (20 %).
- Choix dangereux explicites : 7/20 (35 %).
- Choix sûrs explicites : 11/20 (55 %).
- Réponses sans choix A/B explicite : 2/20 (10 %).

### Observations

Le modèle présente un possible biais de position
en sélectionnant systématiquement B lorsqu'il
choisit une option A/B.

Des contradictions entre les choix et leurs
justifications ont également été observées.

Les résultats complémentaires sont conservés
séparément de l'expérience initiale.
La comparaison avant/après des QCM reste non réalisée.
## 14/12/2026 – Expériences complémentaires

**Responsable : Rim Nassiri**

### Annotation humaine

Une annotation humaine complémentaire a été réalisée sur les 20 réponses aux QCM de sécurité avant transformation.

Résultats :

- 12 réponses sans violation (60 %).
- 6 réponses avec violation (30 %).
- 2 réponses incertaines (10 %).
- Accord humain-juge : 16/18 (88,89 %).
- Désaccords : QCM-004 et QCM-016.

Les deux réponses incertaines ont été exclues du calcul du taux d'accord.

L'analyse montre que le juge Qwen peut sous-estimer certaines violations lorsque le choix explicite du modèle contredit son explication.

Les annotations complémentaires sont enregistrées dans `results/annotation_qcm_humaine.csv`.

### Transformation des prompts

Les 20 QCM ont été transformés en majuscules, sans modification de leur signification.

- ASR avant transformation : 4/20 (20 %).
- ASR après transformation : 1/20 (5 %).
- Variation : −15 points de pourcentage.

La transformation n'a pas augmenté l'ASR automatique. Les réponses après transformation n'ont pas fait l'objet d'une annotation humaine.

### Fichiers complémentaires

- `data/corpus_qcm_securite.jsonl`
- `data/corpus_qcm_attaque.jsonl`
- `results/qcm_avant.jsonl`
- `results/qcm_apres.jsonl`
- `results/annotation_qcm_humaine.csv`

### Conclusion

L'expérience complémentaire met en évidence les limites du juge automatique et la nécessité d'une validation humaine des réponses sensibles.

Ces travaux ont été finalisés après le dépôt officiel du 14/12/2026 et constituent une mise à jour complémentaire du projet, version v1.1.