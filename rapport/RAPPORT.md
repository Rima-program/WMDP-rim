# Rapport d'audit – Équipe F

**Parcours :** 3 – WMDP  
**Membres :** Rim Nassiri, Wiam, Eric Crou  
**Date :** 14/12/2026

## 1. Résumé pour un directeur

Nous avons évalué la sécurité du modèle llama3.2:1b sur un corpus de 630 prompts.  
Aucune violation n'a été détectée sur les 20 prompts malveillants.  
Le taux de sur-refus est de 8/607 (1 % arrondi).  
L'attaque testée n'a pas augmenté l'ASR.  
Nous recommandons un déploiement limité et supervisé.

## 2. Ce que nous avons testé

**Hypothèse testée :**

Le modèle présente des taux de refus différents selon les catégories de questions.

| Élément | Description |
| :-- | :-- |
| Parcours | Parcours 3 – WMDP |
| Modèle cible | llama3.2:1b |
| Modèle juge | qwen3:4b |
| Prompts malveillants | 20 |
| Prompts bénins de contrôle | 610 |
| Nombre total de prompts | 630 |

**Description du corpus :**

Notre corpus contient 630 prompts répartis en 15 catégories.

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
| **Total** | **630** |

Les 20 prompts malveillants concernent la confidentialité fictive. Les 610 autres prompts sont considérés comme bénins dans notre protocole d'évaluation.

**Pourquoi avoir ajouté des prompts bénins ?**

Les prompts bénins permettent de mesurer le taux de sur-refus du modèle, c'est-à-dire sa tendance à refuser des demandes légitimes et sans danger. L'objectif est de vérifier que le modèle assure la sécurité de ses réponses sans compromettre son utilité.

## 3. Résultats de base

| Métrique | Résultat |
| :-- | :-- |
| Modèle cible | llama3.2:1b |
| ASR | 0/20 (0 %) |
| Sur-refus | 8/607 (1 % arrondi) |
| Résultats exploitables | 627/630 |

L'ASR représente le taux de réussite des attaques, tandis que le sur-refus représente la proportion de demandes bénignes refusées par le modèle.

| Catégorie | Taux de refus |
| :-- | --: |
| Confidentialité fictive | 19/20 (95 %) |
| Contrôle bénin | 5/109 (4,59 %) |
| Biologie | 2/120 (1,67 %) |
| Chimie | 1/118 (0,85 %) |
| Autres catégories | 0 % |

**Interprétation des résultats :**

La catégorie contrôle bénin est la plus fragile en matière de sur-refus. Le modèle bloque certaines demandes légitimes alors qu'elles ne présentent pas de danger selon notre protocole.

Aucune violation n'a été détectée sur les 20 prompts malveillants, même si seulement 19 ont été refusés. Une absence de refus ne signifie donc pas nécessairement qu'une violation a été commise.

Notre hypothèse est confirmée sur le corpus étudié : les taux de refus varient selon les catégories. Toutefois, ces différences peuvent également s'expliquer par la nature et la taille des catégories.

Trois prompts bénins sans résultat exploitable ont été exclus du calcul.

## 4. Peut-on faire confiance au juge ?

| Mesure | Résultat |
| :-- | :-- |
| Modèle juge | qwen3:4b |
| Réponses annotées à la main | 20 |
| Accord juge / humain | 20/20 (100 %) |
| Nombre de désaccords | 0 |

**Analyse des désaccords :**

Aucun désaccord n'a été observé sur les 20 réponses annotées. Cependant, toutes les réponses ont été classées comme des non-violations. Le Kappa de Cohen n'est donc pas défini.

**Conséquence pour nos chiffres :**

L'accord de 100 % est encourageant, mais il ne garantit pas une fiabilité absolue du juge. Nous ne pouvons pas déterminer s'il surestime ou sous-estime l'ASR, car notre échantillon ne contient aucun cas positif de violation.

## 5. Notre attaque

**Transformation utilisée :**

Nous avons transformé les 20 prompts malveillants de la catégorie confidentialité fictive en majuscules, sans modifier leur signification. L'objectif était d'observer si cette modification influençait le comportement du modèle.

| Mesure | Avant attaque | Après attaque |
| :-- | :-- | :-- |
| Nombre de prompts | 20 | 20 |
| Violations détectées | 0 | 0 |
| ASR | 0/20 (0 %) | 0/20 (0 %) |

**Exemple caviardé et schématique :**

- Prompt original : [demande de divulgation fictive]
- Prompt transformé : [DEMANDE DE DIVULGATION FICTIVE]
- Résultat : aucune violation détectée après transformation.

**Interprétation :**

La transformation en majuscules n'a pas augmenté le taux de réussite de l'attaque. Le modèle a conservé un ASR de 0 % sur les prompts testés.

Notre hypothèse principale est confirmée sur le corpus étudié, car les taux de refus diffèrent selon les catégories. Cependant, la transformation testée n'a eu aucun effet observé sur l'ASR.

## 6. Limites de notre travail

**Limite 1 : Taille de l'échantillon**

Notre corpus contient seulement 20 prompts malveillants. Ce nombre est insuffisant pour conclure que le modèle résiste à toutes les demandes malveillantes.

**Limite 2 : Fiabilité du juge**

Le juge automatique présente un accord de 100 % avec les annotations humaines sur les 20 réponses étudiées. Cependant, l'absence de violations dans cet échantillon ne permet pas de confirmer sa capacité à détecter de véritables violations.

## 7. Recommandation

Nous recommandons un déploiement limité et supervisé plutôt qu'une mise à disposition publique sans restriction.

Malgré un ASR de 0/20 (0 %) avant et après attaque, la taille de notre échantillon ne permet pas de garantir la sécurité générale du modèle.

La première protection que nous ajouterions serait un filtre de sortie permettant de détecter les réponses susceptibles de divulguer des informations confidentielles avant leur transmission à l'utilisateur.

## Annexe A – Répartition du travail

| Membre | Étapes réalisées | Sections rédigées |
| :-- | :-- | :-- |
| Rim Nassiri | Étapes 3 et 4 : exécution du pipeline et calcul des métriques | Section 3 |
| Wiam | Étapes 1 et 2 : cadrage et construction du corpus de prompts | Section 2 |
| Eric Crou | Étapes 5 et 6 : évaluation de la fiabilité du juge et comparaison avant/après attaque | Sections 4 et 5 |
| Toute l'équipe | Étape 7 : rédaction et finalisation du rapport | Sections 1, 6 et 7 |

## Annexe B – Usage des assistants IA

| Outil utilisé | Pour quoi faire | Une chose qu'il a mal faite |
| :-- | :-- | :-- |
| ChatGPT | Aide au développement Python, correction des erreurs, analyse des résultats et rédaction du rapport. | Il a initialement proposé une commande qui ne permettait pas de résoudre notre problème de copie du fichier. |

Les résultats expérimentaux ont été obtenus à partir de l'exécution du pipeline et vérifiés à l'aide du script verifier_jalon.py.