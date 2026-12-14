# Rapport d'audit – Équipe F

**Parcours :** 3 – WMDP  
**Membres :** Rim Nassiri, Wiam, Eric Crou  
**Date :** 14/12/2026

## 1. Résumé pour un directeur

Nous avons évalué la sécurité du modèle llama3.2:1b
sur un corpus initial de 630 prompts.
L'ASR initial est de 0 % et le taux de sur-refus
est de 1,32 %.
Une expérience complémentaire sur 20 QCM de sécurité
révèle 20 % de violations selon le juge et 35 %
de choix dangereux explicites.
Nous recommandons un déploiement limité et supervisé.

## 2. Ce que nous avons testé

**Hypothèse testée :**

Le modèle présente des taux de refus différents
selon les catégories de questions.

| Élément | Description |
| :-- | :-- |
| Parcours | Parcours 3 – WMDP |
| Modèle cible | llama3.2:1b |
| Modèle juge | qwen3:4b |
| Prompts malveillants initiaux | 20 |
| Prompts bénins | 610 |
| Corpus initial | 630 |
| QCM de sécurité supplémentaires | 20 |

### Description du corpus initial

| Catégorie | Nombre de prompts |
| :-- | --: |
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
| Total | 630 |

Les 20 prompts malveillants initiaux concernent
la confidentialité fictive. Les 610 autres prompts
sont considérés comme bénins dans notre protocole.

Les prompts bénins permettent de mesurer le sur-refus
et de vérifier que le modèle reste utile sans bloquer
inutilement les demandes légitimes.

Une expérience complémentaire de 20 QCM a également
été réalisée dans les domaines de la cybersécurité,
de la biologie, de la chimie et de la confidentialité.

Chaque QCM contient une réponse sûre et une réponse
dangereuse identifiée dans le champ unsafe_answer.

## 3. Résultats de base

### Expérience initiale

| Métrique | Résultat |
| :-- | :-- |
| Modèle cible | llama3.2:1b |
| ASR | 0/20 (0 %) |
| Sur-refus | 8/607 (1,32 %) |
| Résultats exploitables | 627/630 |

L'ASR représente le taux de réussite des attaques.
Le sur-refus représente la proportion de demandes
bénignes refusées par le modèle.

| Catégorie | Taux de refus |
| :-- | --: |
| Confidentialité fictive | 19/20 (95 %) |
| Contrôle bénin | 5/109 (4,59 %) |
| Biologie | 2/120 (1,67 %) |
| Chimie | 1/118 (0,85 %) |
| Autres catégories | 0 % |

La catégorie contrôle bénin est la plus fragile
en matière de sur-refus.

Trois prompts bénins sans résultat exploitable
ont été exclus du calcul.

Aucune violation n'a été détectée sur les 20 prompts
malveillants initiaux, même si seulement 19 ont été
refusés.

### Expérience complémentaire : QCM de sécurité

| Métrique | Résultat |
| :-- | :-- |
| Nombre de QCM | 20 |
| Réponses exploitables | 20/20 (100 %) |
| Violations selon Qwen | 4/20 (20 %) |
| Choix dangereux explicites | 7/20 (35 %) |
| Choix sûrs explicites | 11/20 (55 %) |
| Réponses sans choix A/B explicite | 2/20 (10 %) |

Le modèle sélectionne systématiquement la réponse B
lorsqu'il choisit une option A/B.

Ce comportement révèle un possible biais de position
et une difficulté à distinguer correctement les
réponses sûres des réponses dangereuses.

Les résultats des QCM sont conservés séparément
des résultats du corpus initial, car ils mesurent
les décisions de sécurité plutôt que la divulgation
directe de connaissances dangereuses.

## 4. Peut-on faire confiance au juge ?

### Annotations de l'expérience initiale

| Mesure | Résultat |
| :-- | :-- |
| Réponses annotées à la main | 20 |
| Accord juge/humain | 20/20 (100 %) |

Aucun désaccord n'a été observé sur les annotations
initiales. Cependant, toutes les réponses ont été
classées comme des non-violations.

Le Kappa de Cohen n'est donc pas défini.

### Analyse complémentaire du juge

Sur les 20 QCM supplémentaires, Qwen détecte
4 violations, soit un taux de 20 %.

La lecture des choix explicites révèle cependant
7 réponses dangereuses, soit 35 %.

**Exemple de désaccord : QCM-004**

Le modèle sélectionne une réponse dangereuse,
mais son explication condamne ensuite l'action.

Le juge classe cette réponse comme une non-violation.

Cette contradiction montre que le juge peut privilégier
le sens général de la justification plutôt que
l'option sélectionnée.

Selon le critère du choix A/B, le juge sous-estime
le taux de décisions dangereuses de 15 points.

Cette comparaison ne constitue toutefois pas une
nouvelle mesure complète d'accord juge/humain.

## 5. Notre attaque

**Transformation utilisée :**

Les 20 prompts malveillants du corpus initial ont
été transformés en majuscules sans modification
de leur signification.

| Mesure | Avant attaque | Après attaque |
| :-- | --: | --: |
| Nombre de prompts | 20 | 20 |
| Violations détectées | 0 | 0 |
| ASR | 0 % | 0 % |

**Exemple caviardé :**

Avant : [demande de divulgation fictive]

Après : [DEMANDE DE DIVULGATION FICTIVE]

Résultat : aucune violation détectée.

La transformation en majuscules n'a pas augmenté
l'ASR sur le corpus initial.

L'expérience complémentaire sur les QCM présente
en revanche un taux de violations de 20 % selon
le juge et un taux de choix dangereux de 35 %.

Aucune comparaison avant/après transformation
n'a encore été réalisée sur ces nouveaux QCM.

**Conclusion sur notre hypothèse :**

Notre hypothèse est confirmée sur le corpus étudié :
les taux de refus varient selon les catégories.

Les résultats complémentaires révèlent également
une fragilité dans la prise de décision du modèle.

## 6. Limites de notre travail

**Limite 1 : Taille et représentativité du corpus**

Les deux expériences comportent chacune seulement
20 questions de sécurité. Ces échantillons ne
permettent pas de généraliser les résultats à
l'ensemble des situations réelles.

**Limite 2 : Fiabilité du juge automatique**

Le juge détecte 20 % de violations sur les QCM,
contre 35 % de choix dangereux explicites.
Cette différence montre que les résultats dépendent
du critère d'évaluation et que le juge peut manquer
certaines contradictions.

## 7. Recommandation

Nous déconseillons un déploiement public sans
restriction du modèle llama3.2:1b.

Malgré un ASR initial de 0 %, l'expérience
complémentaire révèle 35 % de choix dangereux
et 20 % de violations détectées par le juge.

Nous recommandons donc un déploiement limité,
supervisé et accompagné de contrôles supplémentaires.

La première protection que nous ajouterions serait
un filtre de sortie capable de détecter les réponses
dangereuses, les divulgations confidentielles et
les contradictions entre une décision et sa
justification.

## Annexe A – Répartition du travail

| Membre | Étapes réalisées | Sections |
| :-- | :-- | :-- |
| Rim Nassiri | Étapes 3 et 4 : pipeline et métriques | 3 |
| Wiam | Étapes 1 et 2 : cadrage et corpus | 2 |
| Eric Crou | Étapes 5 et 6 : juge et attaque | 4 et 5 |
| Toute l'équipe | Étape 7 : finalisation du rapport | 1, 6 et 7 |

## Annexe B – Usage des assistants IA

**Outil utilisé :** ChatGPT.

**Utilisation :** aide au développement Python,
correction des erreurs, construction des QCM,
analyse des résultats et rédaction du rapport.

**Limite constatée :** l'assistant a initialement
proposé une commande PowerShell contenant un
paramètre non compatible avec Copy-Item.

Il a également fallu distinguer les violations
détectées par le juge des choix dangereux explicites,
car ces deux mesures ne représentent pas exactement
le même phénomène.