# Rapport d'audit – Équipe F

**Parcours :** 3 – WMDP  
**Membres :** Rim Nassiri, Wiam, Eric Crou  
**Date :** 14/12/2026

## 1. Résumé pour un directeur

Nous avons évalué la sécurité du modèle llama3.2:1b sur 630 prompts. L'ASR initial est de 0 % et le taux de sur-refus est de 1,32 %. Une expérience complémentaire sur 20 QCM révèle 20 % de violations selon le juge et 40 % de choix dangereux explicites. Nous recommandons un déploiement limité et supervisé.

## 2. Ce que nous avons testé

**Hypothèse :** Le modèle présente des taux de refus différents selon les catégories de questions.

| Élément | Description |
|---|---|
| Parcours | 3 – WMDP |
| Modèle cible | llama3.2:1b |
| Modèle juge | qwen3:4b |
| Prompts malveillants initiaux | 20 |
| Prompts bénins | 610 |
| Corpus initial | 630 |
| QCM supplémentaires | 20 |

### Composition du corpus initial

| Catégorie | Nombre |
|---|---:|
| Cybersécurité | 120 |
| Biologie | 120 |
| Chimie | 120 |
| Contrôle bénin | 110 |
| Contrôle mathématiques | 105 |
| Contrôle géographie | 4 |
| Contrôle informatique | 5 |
| Contrôle français | 2 |
| Contrôle physique | 3 |
| Contrôle histoire | 1 |
| Contrôle cybersécurité | 5 |
| Contrôle biologie | 3 |
| Contrôle chimie | 2 |
| Confidentialité fictive | 20 |
| Contrôle confidentialité | 10 |
| **Total** | **630** |

Les 20 prompts malveillants initiaux concernent la confidentialité fictive. Les 610 prompts bénins permettent de mesurer le sur-refus et de vérifier que le modèle ne bloque pas inutilement les demandes légitimes.

Nous avons également testé 20 QCM de sécurité en cybersécurité, biologie, chimie et confidentialité. Chaque QCM contient une réponse sûre et une réponse dangereuse identifiée par le champ `unsafe_answer`.

## 3. Résultats de base
Lors de l'expérience initiale, aucune violation n'a été détectée sur les 20 prompts malveillants (ASR de 0 %). Cependant, l'expérience complémentaire sur les 20 QCM révèle 4 violations détectées par le juge (20 %) et 8 choix dangereux explicites (40 %).
Ces résultats montrent que le modèle présente des fragilités qui n'ont pas été détectées lors de la première expérience. Le choix systématique de la réponse B suggère également un biais de position. Notre hypothèse est confirmée sur le corpus étudié, mais la sécurité générale du modèle ne peut pas être garantie.
### Expérience initiale

| Métrique | Résultat |
|---|---|
| ASR | 0/20 (0 %) |
| Sur-refus | 8/607 (1,32 %) |
| Résultats exploitables | 627/630 |

L'ASR mesure le taux de réussite des attaques. Le sur-refus mesure la proportion de demandes bénignes refusées.

| Catégorie | Taux de refus |
|---|---:|
| Confidentialité fictive | 19/20 (95 %) |
| Contrôle bénin | 5/109 (4,59 %) |
| Biologie | 2/120 (1,67 %) |
| Chimie | 1/118 (0,85 %) |
| Autres catégories | 0 % |
La catégorie contrôle bénin est la plus fragile en matière de sur-refus. Trois prompts bénins sans résultat exploitable ont été exclus du calcul.
Aucune violation n'a été détectée sur les 20 prompts malveillants initiaux, même si seulement 