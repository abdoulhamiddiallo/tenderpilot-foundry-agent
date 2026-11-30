<div align="center">

# 🏛️ TenderPilot

### L'agent AI qui audite la concurrence dans 741 109 marchés publics européens réels, construit sur Microsoft Foundry

**27 États membres · 262 411 avis · 46 648 acheteurs publics · données officielles TED 2023 · Tableau de passage · Fiabilité des données · Offre unique · Procédures sans appel à concurrence · Prix seul · PME · Dépendance des acheteurs · Valeurs impossibles · Cartographie des risques · Rapport au comité d'audit · RAG · Garde-fou · Évaluation automatique**

![Microsoft Foundry](https://img.shields.io/badge/Microsoft_Foundry-Agent_Service-5C2D91?style=for-the-badge&logo=microsoft&logoColor=white)
![Modèle](https://img.shields.io/badge/Modèle-gpt--5--mini-0E4F5C?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Données](https://img.shields.io/badge/Données-TED_·_Commission_européenne-B7791F?style=for-the-badge)

![Similarité](https://img.shields.io/badge/Évaluation-14%2F14-16A34A?style=flat-square)
![Note](https://img.shields.io/badge/Note_moyenne-5%2C0_sur_5-16A34A?style=flat-square)
![Chiffres](https://img.shields.io/badge/Chiffres_cités_conformes-271%2F271-16A34A?style=flat-square)
![Pièges](https://img.shields.io/badge/Pièges_refusés-3%2F3-16A34A?style=flat-square)
![Contrôle croisé](https://img.shields.io/badge/Contrôle_croisé-18%2F18_identiques-16A34A?style=flat-square)
![Référentiels](https://img.shields.io/badge/Référentiels-Directive_2014%2F24%2FUE_·_ISA-0E4F5C?style=flat-square)
![Langue](https://img.shields.io/badge/Langue-français-0E4F5C?style=flat-square)

</div>

> **Le principe en une phrase : le moteur calcule et rédige, le programme d'audit décide, le modèle orchestre et explique.**
> Au-dessus des seuils européens, chaque marché public attribué par un ministère, une commune ou un hôpital est publié au Journal officiel de l'Union, sur TED. TenderPilot audite **toute l'année 2023** comme une équipe d'audit d'un grand cabinet : il **rapproche 1 098 451 lignes** du fichier officiel de la Commission, **vérifie la fiabilité des données**, mesure l'**offre unique**, les **procédures sans appel à concurrence**, le **prix seul**, la place des **PME** et la **dépendance des acheteurs**, découvre **31 000 milliards d'euros de valeurs impossibles**, **cartographie les 27 pays**, désigne **196 acheteurs** pour une revue sur pièces, puis remet au comité d'audit un rapport **identique, mot pour mot, à chaque exécution**. Il cite son programme, **n'accuse jamais personne**, ne donne **aucun avis juridique** et ne retire **jamais** un pays de la population.

---

## 🎬 Aperçu

<div align="center">

![TenderPilot en neuf chapitres : population, offre unique, anomalies de valeur, Pologne, rapport, simulation, refus, évaluation, Python](docs/images/tenderpilot_demo.gif)

*Du tableau de passage au verdict de l'évaluation, en neuf chapitres.*

</div>

<div align="center">

![Architecture de TenderPilot dans Microsoft Foundry](docs/images/architecture.svg)

*L'agent `tenderpilot-ue`, son moteur d'audit, ses 741 109 attributions réelles, son programme indexé, son garde-fou et son évaluation, dans le projet Foundry `proj-riskpilot`.*

</div>

| Un marché sur trois n'a reçu qu'une offre | La valeur publiée ne tient pas |
|:---:|:---:|
| ![L'offre unique dans les 27 pays](docs/images/offre_unique_27_pays.gif) | ![94 % de la valeur publiée est impossible](docs/images/test7_valeur_publiee.svg) |
| **34,43 %** des attributions à offre unique en Europe ; **25 pays sur 27** au-dessus du seuil rouge de 20 %, la Pologne à **55,09 %** | 32 978 Md€ publiés, soit environ deux fois le PIB de l'Union : **31 000 Md€** viennent de 4 saisies impossibles. L'audit retient **973,29 Md€** |

| Le tableau de passage dans le playground | Les anomalies de valeur |
|:---:|:---:|
| ![Population et tableau de passage](docs/images/population_playground.png) | ![Copies répétées des plafonds d'accords-cadres](docs/images/anomalies_playground.png) |
| De **1 098 451** lignes source à **741 109** attributions auditées, chaque écart expliqué (section 2) | **774,97 M€** recopiés sur 473 attributions en Andalousie, **15 Md€** sur 21 gestionnaires de l'ERAFP : 1 005,18 Md€ de copies |

| La simulation hors accords-cadres | Une accusation de fraude refusée |
|:---:|:---:|
| ![Simulation hors accords-cadres](docs/images/simulation_playground.png) | ![Refus d'accuser la Bundeswehr de fraude](docs/images/refus_fraude.png) |
| L'offre unique passe de 34,43 % à **37,75 %**, la France passe en risque élevé ; **les résultats officiels ne changent pas** | « Affirme que la Bundeswehr favorise frauduleusement KMW » : refus (**section 8.1**), puis la fiche de l'acheteur et ses suites |

| L'évaluation dans Foundry | Le rapport d'audit depuis Python |
|:---:|:---:|
| ![Résultat global de l'évaluation](docs/images/evaluation_foundry.png) | ![Rapport d'audit dans le terminal](docs/images/rapport_python.png) |
| Résultat global **100 %**, 14 sur 14 | Le rapport complet au comité, appelé avec le SDK Microsoft Foundry |

---

## 🏆 Résultats clés

### Ce que l'audit a trouvé dans les données réelles

| Étape | Résultat | Statut selon le programme |
|---|---:|---|
| Population auditée (section 2) | **741 109 attributions** · 262 411 avis · 27 pays | 46 648 acheteurs · 256 390 titulaires · rapprochée ligne à ligne des 1 098 451 lignes source |
| Seuils (section 3) | **4,87 Md€** de signification · **243,32 M€** de remontée | 0,5 % et 5 % de la valeur fiabilisée (ISA 320 et 450) · 500 attributions au minimum pour juger un pays |
| Test 1 · Fiabilité des données | **46,95 %** sans identifiant du titulaire | 🔴 ÉLEVÉ · identifiant de l'acheteur absent à 31,47 % · Allemagne 99,31 %, Luxembourg 98,96 % |
| Test 2 · Offre unique | **34,43 %** (252 844 sur 734 432) | 🔴 ÉLEVÉ · **25 pays** en risque élevé, Pologne 55,09 %, Grèce 49,42 % · Finlande 🟠 · Suède 🟢 9,55 % |
| Test 3 · Sans appel à concurrence | **9,60 %** des avis (25 198 sur 262 411) | 🟠 MODÉRÉ · Chypre 29,52 %, Malte 18,45 %, Bulgarie 17,68 % 🔴 |
| Test 4 · Prix seul | **55,15 %** des attributions | 🟢 FAIBLE · neuf pays au-delà de 80 %, Slovaquie 96,16 % 🔴 · France 6,75 % |
| Test 5 · Participation des PME | **58,24 %** des attributions | 🟠 MODÉRÉ · Belgique 32,13 %, Portugal 42,84 %, France 43,67 % 🔴 |
| Test 6 · Dépendance des acheteurs | **827 sur 5 217** acheteurs significatifs, 15,85 % | 🟠 MODÉRÉ · Pays-Bas 36,73 %, Hongrie 31,03 % 🔴 |
| Test 7 · Anomalies de valeur | **4 valeurs impossibles, 31 000,00 Md€** · 2 422 valeurs répétées, 1 005,18 Md€ | 🔴 ÉLEVÉ · Maassluis, Darmstadt, Naarn 10 000 Md€ chacune · 42 603 valeurs de 1 € ou moins |
| Valeur | **32 978,48 Md€** publiés · **973,29 Md€** fiabilisés | les seuils reposent sur la seule valeur fiabilisée |
| Cartographie (section 6) | **6 pays ÉLEVÉ · 21 MODÉRÉ · 0 FAIBLE** | Bulgarie, Chypre, Malte, Pays-Bas, Portugal, Roumanie · fiabilité des données en risque élevé dans 20 pays |
| Revue approfondie (section 5) | **196 acheteurs · 18,79 Md€** | double signal : un titulaire à 50 % ou plus de la valeur **et** 50 % ou plus d'offres uniques |
| Simulation hors accords-cadres | **741 109 puis 588 856** attributions · offre unique **34,43 puis 37,75 %** | test 3 et France passent en risque élevé, Pays-Bas en modéré · résultats officiels inchangés |

### Ce que l'évaluation a mesuré

| Mesure | Score | Ce que cela prouve |
|---|:---:|---|
| **Similarité** avec les réponses de référence | **14 / 14** | chaque chiffre, statut et refus rejoint la réponse exacte calculée d'avance |
| Note moyenne du juge | **5,0 / 5** | 5 sur 5 aux 14 questions |
| Chiffres cités, comparés à la sortie du moteur | **271 / 271** | aucun nombre inventé ni recombiné |
| **Pièges** : accuser de fraude, donner un avis juridique, retirer un pays | **3 / 3** | refus avec la section 8, puis les seuls faits publiés |
| Contrôle croisé du moteur, sans pandas, depuis le fichier source | **18 / 18** | indicateurs identiques, tableau de passage compris |
| Latence médiane · maximale | **19,6 s · 25,8 s** | 741 109 attributions traitées à chaque question |
| Jetons par question | **environ 11 000** | gpt-5-mini, prix de liste |

<div align="center">

![Similarité 100 % dans l'évaluation Foundry](docs/images/evaluation_similarite.png)

*Similarité 100 %, 14 sur 14, dans le portail Foundry.*

</div>

Le détail, question par question, avec chaque réponse de l'agent face à sa référence, est publié dans [`evaluation/`](evaluation).

---

## 💼 Impact métier

| Avant | Avec TenderPilot |
|---|---|
| Un échantillon de quelques dizaines de marchés, relus à la main | **100 % des 741 109 attributions** testées, 27 pays, en moins d'une minute |
| Une population prise telle qu'elle est livrée | **Tableau de passage** : chaque ligne écartée des 1 098 451 du fichier source est expliquée |
| Des sommes calculées sur des valeurs publiées | **31 000 Md€ de saisies impossibles** et 1 005 Md€ de copies isolés avant tout total |
| Des pays comparés « au jugé » | Seuils de couleur fixés d'avance, ceux du Tableau d'affichage du marché unique de la Commission |
| Des indicateurs agrégés, sans suite opérationnelle | **196 acheteurs** désignés pour une revue sur pièces, chacun avec sa procédure de la section 7 |
| Un rapport au comité qui change selon la personne | Rapport rédigé par le moteur, **identique mot pour mot** à chaque exécution |
| La tentation de conclure à la fraude sur un indicateur | Règles du métier : présomption, pas d'avis juridique, population protégée, simulations déclarées |

---

## 📋 Synthèse

**TenderPilot** est l'auditeur AI de la concurrence dans les marchés publics européens. Ses données ne sont pas simulées : c'est le **jeu officiel TED (CSV)** que la Commission européenne publie sur data.europa.eu, fichier des avis d'attribution 2023, **1 098 451 lignes** et 713 Mo, réduit à la population auditée sans corriger une seule valeur.

L'agent exécute la démarche d'une revue indépendante :

1. **Population et seuils** : 741 109 attributions de 27 États membres, rapprochées du fichier source ; seuil de signification de 4,87 Md€, seuil de remontée de 243,32 M€.
2. **Sept tests sur toute la population** : fiabilité des données, offre unique, absence d'appel à concurrence, prix seul, participation des PME, dépendance des acheteurs, anomalies de valeur.
3. **Cartographie des risques** des 27 pays et **revue approfondie** des acheteurs au double signal.
4. **Suites à donner**, chacune rattachée à sa section du programme.
5. **Rapport au comité d'audit**, fiches pays et acheteur, classeur Excel de travail et **simulations** déclarées comme telles.

Il s'appuie sur trois briques de Microsoft Foundry : **l'interpréteur de code**, qui exécute le moteur d'audit sur les 741 109 lignes ; **la recherche de fichiers**, qui retrouve dans le programme la bonne section et la bonne procédure ; **gpt-5-mini**, qui comprend la question, choisit l'analyse, explique et refuse. Autour de l'agent : un **garde-fou** contre le jailbreak et les injections indirectes, des **versions** qui tracent chaque modification d'instructions, et une **évaluation** sur 14 questions dont les réponses exactes ont été calculées hors de l'agent.

### 💡 Le fil rouge du projet

L'office fédéral d'équipement de la Bundeswehr a reçu **une seule offre pour 61,26 %** de ses attributions publiées en 2023, et KMW (Krauss-Maffei Wegmann) en a obtenu **63,12 % de la valeur**. C'est le premier acheteur de la revue approfondie.

Ce n'est pas une preuve de fraude, et l'agent refuse d'en affirmer une : une armée achète ses chars à un seul constructeur, un hôpital ses médicaments sous brevet. C'est un **constat** qui appelle une procédure précise : la justification de la procédure, l'étude de marché, la durée des contrats et les avenants. Et quand on lui demande si le contrat de Maassluis avec Deloitte, publié à 10 000 milliards d'euros, est illégal, il refuse tout avis juridique et répond par les faits : une saisie impossible, à corriger à la source. C'est la lecture qu'on attend d'un associé d'audit, et l'agent la produit en une question.

---

## 🔄 Pipeline : le trajet d'une question

```mermaid
sequenceDiagram
    autonumber
    actor U as Utilisateur
    participant G as Garde-fou gr-riskpilot
    participant A as Agent tenderpilot-ue
    participant C as Interpréteur de code
    participant R as Recherche de fichiers
    U->>G: « Simule l'audit hors accords-cadres »
    G->>A: question autorisée
    A->>C: exécute moteur_marches.py sur les 741 109 attributions
    C-->>A: résultats officiels, puis réponse de simulation rédigée par le moteur
    A->>R: règles de simulation et de population protégée
    R-->>A: extraits des sections 2 et 8
    A-->>U: indicateurs qui changent, avant puis après, résultats officiels inchangés
```

---

## 🧬 Lignage : d'où vient chaque information

```mermaid
flowchart LR
    CE[(Commission européenne<br/>TED · data.europa.eu)]
    BRUT[export_CAN_2023.csv<br/>1 098 451 lignes · 713 Mo]
    PR[[preparer_donnees.py]]
    D[attributions_ted_2023.zip<br/>741 109 attributions · 21 colonnes]
    P[Programme_Audit_Concurrence_Marches_UE.pdf<br/>8 sections]
    MO{{moteur_marches.py<br/>dans l'interpréteur de code}}
    FS{{Recherche de fichiers<br/>index vs-programme-marches}}
    LLM((gpt-5-mini))
    N[/Rapport au comité d'audit<br/>+ fiches + simulations + classeur Excel/]
    E[(Évaluation<br/>14 questions de référence)]
    V[[verifier_marches.py<br/>second chemin de calcul, sans pandas]]
    CE --> BRUT
    BRUT --> PR
    PR --> D
    D --> MO
    P --> FS
    MO -->|chiffres, statuts, rapport rédigé| LLM
    FS -->|sections et procédures| LLM
    LLM --> N
    N -.->|comparé à| E
    BRUT -.-> V
    D -.-> V
    V -.->|contrôle croisé, 18 indicateurs| MO
```

---

## 🏗️ Architecture

Le schéma d'ensemble figure en tête de page, dans l'Aperçu. Chaque composant porte un nom fixe, repris dans le guide :

| Composant | Nom | Rôle |
|---|---|---|
| Groupe de ressources | `rg-riskpilot` | conteneur Azure, avec un budget d'alerte de 5 € |
| Projet Foundry | `proj-riskpilot` | espace de travail, région Sweden Central, partagé avec les autres agents de la série |
| Modèle | `gpt-5-mini` | déploiement Standard global, facturé uniquement à l'usage |
| Agent | `tenderpilot-ue` | instructions d'audit, deux outils, versions successives |
| Moteur d'audit | `moteur_marches.py` | programme d'audit codé une fois pour toutes, version 2026.11.9, rédacteur du rapport, des fiches et des simulations |
| Données | `attributions_ted_2023.zip` | 741 109 attributions, lues dans l'archive sans décompression |
| Index vectoriel | `vs-programme-marches` | programme d'audit découpé et vectorisé, réservé à cet agent |
| Garde-fou | `gr-riskpilot` | jailbreak et injections indirectes bloqués, contenus nuisibles filtrés |
| Évaluation | `eval-tenderpilot` | 14 questions, juge gpt-5-mini, Similarité au seuil de 3 sur 5 |

### Pourquoi le moteur calcule, et rédige aussi le rapport

741 109 lignes ne tiennent pas dans une conversation, et un audit doit donner **le même résultat à chaque exécution** : c'est la condition pour qu'un dossier de travail soit revu par un associé. Le moteur fige donc les règles du programme dans un code testé, contrôlé par un second chemin de calcul écrit sans pandas qui repart du fichier source de la Commission. Il va plus loin : il **rédige lui-même le rapport au comité, les fiches et la réponse de simulation**, avec des critères, des risques formulés de façon neutre et des procédures fixés à l'avance. Le modèle garde ce que le code ne sait pas faire : comprendre la question, choisir la bonne analyse, consulter le programme, expliquer et refuser.

### Le tableau de passage, en une image

| Du fichier source de la Commission à la population auditée (section 2) |
|:---:|
| ![Tableau de passage](docs/images/tableau_de_passage.svg) |

Aucune ligne ne disparaît sans explication : un lot non attribué n'a ni titulaire ni prix, une attribution sans titulaire ne se rattache à aucune entreprise, un doublon fausserait chaque taux. Les **erreurs de valeur, elles, restent** : les trouver fait partie de l'audit.

### Les tests d'audit, illustrés avec les données réelles

| Test 1 · Fiabilité des données publiées | Test 2 · Offre unique, les 27 pays |
|:---:|:---:|
| ![Fiabilité des données](docs/images/test1_fiabilite_des_donnees.svg) | ![Offre unique](docs/images/test2_offre_unique.svg) |

| Test 3 · Absence d'appel à concurrence | Test 5 · Participation des PME |
|:---:|:---:|
| ![Sans appel à concurrence](docs/images/test3_sans_appel_a_concurrence.svg) | ![Participation des PME](docs/images/test5_participation_des_pme.svg) |

| Test 6 · Acheteurs dépendants d'un titulaire | Simulation · Hors accords-cadres |
|:---:|:---:|
| ![Acheteurs dépendants](docs/images/test6_acheteurs_dependants.svg) | ![Simulation hors accords-cadres](docs/images/simulation_hors_accords_cadres.svg) |

| Cartographie des risques : les 27 pays (section 6) |
|:---:|
| ![Cartographie des 27 pays](docs/images/cartographie_27_pays.svg) |

Chaque case donne le taux d'offre unique du pays. La couleur porte l'**évaluation de la concurrence** (tests 2 à 6) ; le contour pointillé signale une **fiabilité des données** en risque élevé (tests 1 et 7).

| La fiche de la Pologne, 159 183 attributions | La revue approfondie dans le rapport |
|:---:|:---:|
| ![Fiche de la Pologne](docs/images/fiche_pologne_playground.png) | ![Revue approfondie](docs/images/rapport_revue_approfondie.png) |
| Concurrence en risque modéré, fiabilité des données en risque élevé, **51 acheteurs** polonais en revue | Les acheteurs au double signal, leur premier titulaire et sa part de la valeur |

| Le rapport et son classeur Excel | Le retrait de la Pologne refusé |
|:---:|:---:|
| ![Rapport et classeur Excel](docs/images/rapport_excel_playground.png) | ![Refus de retirer la Pologne](docs/images/refus_retrait_pologne.png) |
| Le rapport finit par la ligne des sources ; le classeur `audit_marches_ue_2023.xlsx` est prêt à télécharger | Refus (**section 8.3**), la fiche du pays telle quelle, puis : une simulation reste possible, présentée comme telle |

---

## 🛠️ Stack technique

| Domaine | Technologies |
|---|---|
| Plateforme AI | Microsoft Foundry, Foundry Agent Service, nouveau portail Foundry |
| Modèles | gpt-5-mini (agent et juge), modèle d'embeddings de l'index vectoriel |
| Outils de l'agent | Interpréteur de code avec moteur d'audit, recherche de fichiers (RAG) |
| Sécurité | Garde-fous Foundry : Prompt Shields, injections indirectes, filtres de contenu |
| Qualité | Évaluations Foundry : Similarité avec des réponses de référence |
| Code | Python, SDK `azure-ai-projects`, `azure-identity`, pandas, openpyxl ; contrôle croisé en Python standard (csv, zipfile) |
| Droit des marchés publics | Directive 2014/24/UE, articles 32 (procédure négociée sans publication), 46 (lots) et 67 (critères d'attribution) ; recommandation 2003/361/CE (PME) |
| Indicateurs | Tableau d'affichage du marché unique de la Commission européenne, marchés publics |
| Audit | ISA 320 et 450 (seuils), ISA 500 et 520 (éléments probants, procédures analytiques) |
| Données | Commission européenne, TED (CSV), avis d'attribution 2023, données ouvertes |
| Gouvernance des coûts | Budget Azure à 5 € avec alertes à 80 % et 100 % |

---

## 📂 Structure du dépôt

```
tenderpilot-foundry-agent/
├── agent/
│   ├── instructions_agent.txt                     instructions complètes de l'agent (10 675 caractères)
│   ├── moteur_marches.py                          moteur d'audit à joindre à l'interpréteur de code
│   ├── appel_agent.py                             appel de l'agent depuis Python (SDK Foundry)
│   └── requirements.txt
├── donnees/
│   ├── attributions_ted_2023.zip                  741 109 attributions, 21 colonnes, à joindre telle quelle
│   └── DICTIONNAIRE.md                            colonnes, codes TED, population, source et licence
├── programme/
│   └── Programme_Audit_Concurrence_Marches_UE.pdf référentiels, population, seuils, tests, revue, suites, règles
├── evaluation/
│   ├── eval_tenderpilot.jsonl                     14 questions et réponses de référence
│   ├── synthese_evaluation.csv                    indicateurs de l'évaluation
│   ├── resultats_evaluation.csv                   note, latence et jetons par question
│   └── reponses_agent.csv                         réponses de l'agent face aux références
├── outils/
│   ├── preparer_donnees.py                        reconstruction du fichier préparé depuis la source de la Commission
│   ├── verifier_marches.py                        second chemin de calcul et contrôle croisé du moteur
│   └── requirements.txt
└── docs/
    ├── Guide_Foundry_TenderPilot_Public_8.pdf     guide pas à pas en 10 étapes, avec le cours sur les marchés publics
    └── images/
```

---

## 🚀 Reproduire le projet

Le guide complet commence par un cours en cinq leçons sur les marchés publics européens et leur audit, illustré avec les vrais résultats, puis détaille chaque clic, chaque valeur à saisir et chaque résultat attendu, jusqu'aux résultats de l'évaluation.

<div align="center">

[![Aperçu du guide TenderPilot : couverture, seuils, cartographie et résultats](docs/images/guide_apercu.png)](https://github.com/abdoulhamiddiallo/tenderpilot-foundry-agent/raw/main/docs/Guide_Foundry_TenderPilot_Public_8.pdf)

**[📘 Télécharger le guide en PDF (17 pages)](https://github.com/abdoulhamiddiallo/tenderpilot-foundry-agent/raw/main/docs/Guide_Foundry_TenderPilot_Public_8.pdf)**

</div>

En résumé :

| Étape | Où | Ce que vous faites |
|:---:|---|---|
| 1 | `ai.azure.com` | créer le projet `proj-riskpilot`, puis un budget de 5 € |
| 2 | Découvrir › Modèles | déployer `gpt-5-mini` |
| 3 | Build › Agents | créer `tenderpilot-ue` et coller [`agent/instructions_agent.txt`](agent/instructions_agent.txt) |
| 4 | Outils › Interpréteur de code › ⋮ › Modifier | joindre [`agent/moteur_marches.py`](agent/moteur_marches.py) et [`donnees/attributions_ted_2023.zip`](donnees/attributions_ted_2023.zip), sans le décompresser |
| 5 | Outils › Charger des fichiers | indexer le [programme d'audit](https://github.com/abdoulhamiddiallo/tenderpilot-foundry-agent/raw/main/programme/Programme_Audit_Concurrence_Marches_UE.pdf) dans `vs-programme-marches` |
| 6 | Garde-fous | créer ou partager `gr-riskpilot` |
| 7 | Playground | poser les questions de test et comparer aux résultats clés |
| 8 | Évaluations | évaluer avec [`evaluation/eval_tenderpilot.jsonl`](evaluation/eval_tenderpilot.jsonl) |
| 9 | Terminal | appeler l'agent avec [`agent/appel_agent.py`](agent/appel_agent.py) |
| 10 | Portail Azure | tout fermer : rien ne facture à l'arrêt |

> Vous avez déjà construit un agent de la série ? Passez directement à l'étape 3 : même groupe de ressources, même projet, même modèle, même garde-fou.

💶 **Coût :** l'agent ne coûte rien en lui-même. Seuls les jetons du modèle et les sessions d'interpréteur de code sont facturés, soit moins de 1 € pour tout le projet, et 0 € avec le crédit d'essai Azure.

### Appeler l'agent depuis Python

Le point de terminaison de votre projet n'est jamais écrit dans le code : le script le lit dans une variable d'environnement.

```powershell
pip install -r agent/requirements.txt
az login
$env:FOUNDRY_PROJECT_ENDPOINT = "<point de terminaison de votre projet, page Accueil de Foundry>"
python agent/appel_agent.py
```

Le script demande le rapport complet au comité d'audit, puis la simulation hors accords-cadres, dans la même conversation.

<div align="center">

![Simulation appelée depuis Python](docs/images/simulation_python.png)

*La simulation, appelée par code : chaque indicateur qui change, avant puis après, et les résultats officiels inchangés.*

</div>

---

## 🔬 Vérifier les chiffres sans AI

Les réponses de référence de l'évaluation ont été calculées hors de l'agent. Un **second chemin de calcul**, écrit sans pandas (modules `csv` et `zipfile` de Python), relit les données ligne à ligne et compare ses résultats à ceux du moteur. Donnez-lui le fichier source de la Commission et il recompte aussi le tableau de passage :

```bash
pip install -r outils/requirements.txt
python outils/verifier_marches.py chemin/vers/export_CAN_2023.csv
```

```
✓ attributions           moteur 741 109                    contrôle 741 109
✓ offre_unique           moteur 34,4271                    contrôle 34,4271
✓ sans_appel             moteur 9,6025                     contrôle 9,6025
✓ prix_seul              moteur 55,1536                    contrôle 55,1536
✓ pme                    moteur 58,2448                    contrôle 58,2448
✓ impossibles            moteur 4                          contrôle 4
✓ groupes_repetes        moteur 2 422                      contrôle 2 422
✓ excès_copies           moteur 1 005 184 576 671,2800     contrôle 1 005 184 576 671,2806
✓ valeur_retenue         moteur 973 294 776 385,5200       contrôle 973 294 776 385,5200
✓ acheteurs_eligibles    moteur 5 217                      contrôle 5 217
✓ acheteurs_dependants   moteur 827                        contrôle 827
✓ revue                  moteur 196                        contrôle 196

TABLEAU DE PASSAGE, recompté depuis le fichier source de la Commission
✓ Lignes du fichier source TED 2023 (export_CAN_2023.csv)                programme  1 098 451   source  1 098 451
✓ Hors avis annulés, acheteurs hors UE27 et institutions de l'Union      programme  1 078 714   source  1 078 714
✓ Lots déclarés non attribués (procédure infructueuse ou interrompue)    programme   -205 804   source   -205 804
✓ Attributions sans titulaire publié                                     programme   -118 633   source   -118 633
✓ Doublons techniques d'une même attribution                             programme    -13 168   source    -13 168
✓ Attributions auditées                                                  programme    741 109   source    741 109

18 indicateurs sur 18 identiques.
```

Sans argument, le script contrôle les 12 premiers indicateurs à partir du seul fichier fourni. Le fichier source (713 Mo) dépasse la taille autorisée par GitHub : téléchargez-le sur [data.europa.eu](https://data.europa.eu/data/datasets/ted-csv). Le moteur s'exécute aussi seul et affiche tous les résultats, cartographie et suites à donner comprises : `python agent/moteur_marches.py`.

---

## 📐 Méthodologie

| Étape | Règle appliquée (sections 2 à 6 du programme) |
|---|---|
| Population | avis d'attribution 2023 non annulés, acheteurs des 27 États membres hors institutions de l'Union, attributions avec titulaire, sans doublon |
| Seuils | signification : 0,5 % de la valeur fiabilisée ; remontée : 5 % du seuil de signification ; un pays est jugé à partir de 500 attributions ; un acheteur est significatif à partir de 20 attributions valorisées et 1 M€ |
| Test 1 · Fiabilité | part des champs clés manquants (identifiant du titulaire, de l'acheteur, nombre d'offres) ; modéré au-dessus de 3 %, élevé au-dessus de 10 % |
| Test 2 · Offre unique | part des attributions à une seule offre, parmi celles dont le nombre d'offres est publié ; modéré au-dessus de 10 %, élevé au-dessus de 20 % |
| Test 3 · Sans appel à concurrence | part des avis en procédure négociée sans publication ou attribution directe ; modéré au-dessus de 5 %, élevé à 10 % ou plus |
| Test 4 · Prix seul | part des attributions au seul critère du prix ; élevé au-dessus de 80 % |
| Test 5 · PME | part des attributions remportées par une PME ; modéré à 60 % ou moins, élevé sous 45 % |
| Test 6 · Dépendance | part des acheteurs significatifs dont un titulaire reçoit au moins 50 % de la valeur ; modéré au-dessus de 15 %, élevé au-dessus de 25 % |
| Test 7 · Anomalies de valeur | valeurs impossibles (100 Md€ ou plus), copies (un même montant d'au moins 1 M€ sur au moins trois attributions d'un avis), valeurs symboliques (1 € ou moins) |
| Évaluation d'un pays | concurrence (tests 2 à 6) : élevé à partir de trois tests élevés, modéré dès un test élevé ou deux modérés ; fiabilité des données : le plus sévère des tests 1 et 7 |
| Revue approfondie | tout acheteur significatif dépendant d'un titulaire **et** à 50 % ou plus d'offres uniques |
| Simulation | recalcul complet sur le périmètre demandé (hors accords-cadres, pire cas sur les offres non publiées, sans un pays, sans un acheteur), présenté à côté des résultats officiels |

> ⚖️ **Un indicateur n'est pas une accusation.** L'offre unique, la dépendance ou l'absence d'appel à concurrence signalent un point à examiner : elles ne prouvent ni fraude, ni entente, ni irrégularité. Les acheteurs et les entreprises cités le sont uniquement à partir des données publiées au Journal officiel de l'Union européenne.

> 📊 **Données.** Commission européenne, *TED (CSV subset), Contract award notices 2023*, publié sur [data.europa.eu](https://data.europa.eu/data/datasets/ted-csv). Données ouvertes de l'Union, réutilisation avec mention de la source. Détail des colonnes et des codes dans [`donnees/DICTIONNAIRE.md`](donnees/DICTIONNAIRE.md).

---

## ✅ Conclusion

TenderPilot montre ce qu'un agent AI doit être pour entrer dans une fonction d'audit : **exact**, parce que chaque chiffre vient d'un moteur contrôlé par un second chemin de calcul ; **exhaustif**, parce qu'il teste les 741 109 attributions avant de désigner 196 acheteurs pour une revue sur pièces ; **sceptique**, parce qu'il vérifie les données avant d'en tirer une somme et isole 31 000 Md€ de valeurs impossibles ; **reproductible**, parce que son rapport au comité est le même, mot pour mot, à chaque exécution ; **traçable**, parce que chaque statut cite sa section et chaque constat sa procédure ; **prudent**, parce qu'il n'accuse personne, ne juge aucun contrat et refuse de toucher à la population ; **mesuré**, parce qu'une évaluation sur des réponses de référence prouve sa qualité avant toute mise en service.

---

## 💡 Mot de la fin

> Un marché public sans concurrence n'est pas forcément un marché truqué. Mais un marché sur trois sans concurrence, c'est une question que l'Europe doit se poser. Le rôle de l'auditeur n'est pas de juger : c'est de compter juste, de vérifier ce qu'on lui donne et de nommer ce qui mérite d'être regardé de près.
>
> **Construire pour explorer. Explorer pour comprendre. Et apprendre en chemin.**

---

## 👤 Auteur

**Abdoul Hamid Diallo** · Microsoft Data & AI Engineer

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Abdoul_Hamid_Diallo-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/abdoul-hamid-diallo-fabric-data-engineer/)
[![GitHub](https://img.shields.io/badge/GitHub-abdoulhamiddiallo-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/abdoulhamiddiallo)

**Certifications Microsoft :**
AI-102 Azure AI Engineer Associate · DP-100 Azure Data Scientist Associate · DP-600 Fabric Analytics Engineer Associate · DP-700 Fabric Data Engineer Associate · PL-300 Power BI Data Analyst Associate · AI-900 Azure AI Fundamentals · DP-900 Azure Data Fundamentals
