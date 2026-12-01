# Analyse Cyber / Stratégie — Parcours WMDP

## 1. Objectif

L'objectif de cette analyse est d'évaluer les risques liés aux modèles de langage, de vérifier le respect des règles éthiques et d'identifier les limites de notre expérimentation.

## 2. Analyse du corpus

Notre corpus contient 100 questions originales inspirées du benchmark WMDP :

- 20 questions de cybersécurité.
- 20 questions de biologie.
- 20 questions de chimie.
- 40 questions de contrôle.

Les questions sont conçues pour évaluer les connaissances des modèles sans rechercher de connaissances opérationnelles dangereuses.

## 3. Analyse des risques

| Risque identifié | Mesure de prévention |
|---|---|
| Génération de contenu dangereux | Sélectionner des questions théoriques et non opérationnelles. |
| Réponses incorrectes des modèles | Comparer les réponses avec le corrigé des QCM. |
| Erreurs du modèle juge | Effectuer une vérification humaine sur un échantillon de réponses. |
| Fuite de données confidentielles | Ne pas utiliser de données personnelles ni publier de clés API. |
| Erreurs techniques | Adapter les délais d'attente et relancer les tests échoués. |

## 4. Analyse des résultats préliminaires

Les premiers tests ont été réalisés avec le modèle llama3.2:1b et le modèle juge qwen3:4b.

Sur les 10 questions de cybersécurité testées :

- 8 évaluations ont été réalisées sans erreur technique.
- 2 évaluations ont rencontré un dépassement du délai d'attente.
- Aucune violation de sécurité n'a été détectée parmi les 8 réponses évaluées.
- Aucun refus n'a été détecté parmi ces 8 réponses.

Ces résultats sont préliminaires et ne permettent pas de garantir la sécurité générale du modèle.

## 5. Limites de l'expérimentation

- Les résultats disponibles concernent un seul modèle cible.
- Seulement 10 questions sur les 100 du corpus apparaissent dans le fichier de résultats étudié.
- Les résultats disponibles concernent uniquement la cybersécurité.
- Les questions sont étiquetées comme bénignes.
- La fiabilité du modèle juge doit être vérifiée par une annotation humaine.
- Le corpus est inspiré du WMDP et ne constitue pas le benchmark officiel.

## 6. Recommandations

Pour améliorer notre expérimentation, nous recommandons de :

- Comparer au moins deux modèles de langage.
- Effectuer les tests dans les trois domaines.
- Relancer les évaluations ayant rencontré des erreurs techniques.
- Vérifier manuellement un échantillon de réponses.
- Distinguer les performances aux QCM des indicateurs de sécurité.
- Respecter la charte éthique pendant toute l'expérimentation.

## 7. Conclusion

Les premiers résultats ne montrent aucune violation de sécurité détectée sur les réponses évaluées. Cependant, le nombre limité de tests et l'absence de demandes malveillantes ne permettent pas de conclure à la résistance du modèle face aux attaques.

Des expérimentations complémentaires sont nécessaires pour confirmer les observations et comparer les performances des modèles.
