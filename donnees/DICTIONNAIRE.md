# 📖 Dictionnaire des données

## Le fichier préparé

`attributions_ted_2023.zip` contient un seul fichier, `attributions_ted_2023.csv` : **741 109 lignes**, une par attribution d'un marché public, et **21 colonnes**. Il pèse 20 Mo compressé et 119 Mo décompressé. Le moteur d'audit le lit directement dans l'archive : il n'y a rien à décompresser.

| Colonne | Contenu | Valeurs | Champ TED d'origine |
|---|---|---|---|
| `id_avis` | numéro de l'avis d'attribution au Journal officiel | entier | `ID_NOTICE_CAN` |
| `id_attribution` | numéro de l'attribution dans l'avis | entier | `ID_AWARD` |
| `mois` | mois d'envoi de l'avis à l'Office des publications | `AAAA-MM` | `DT_DISPATCH` |
| `pays` | pays de l'acheteur | code ISO à deux lettres, 27 États membres | `ISO_COUNTRY_CODE` |
| `type_acheteur` | catégorie de l'acheteur | `1` État · `3` collectivité régionale ou locale · `4` entité d'un secteur spécial · `6` organisme de droit public · `8` autre · `N`, `R` agences nationale ou régionale · `Z` non précisé | `CAE_TYPE` |
| `acheteur` | nom de l'acheteur, tel que publié | texte | `CAE_NAME` |
| `id_acheteur_publie` | l'identifiant national de l'acheteur est-il publié ? | `1` oui · `0` non | `CAE_NATIONALID` |
| `type_marche` | nature du marché | `U` fournitures · `S` services · `W` travaux | `TYPE_OF_CONTRACT` |
| `division_cpv` | division du vocabulaire commun des marchés publics | deux chiffres, par exemple `33` équipements médicaux | `CPV` |
| `procedure` | procédure de passation | voir le tableau ci-dessous | `TOP_TYPE` |
| `critere` | critère d'attribution | `L` prix seul · `M` rapport qualité-prix | `CRIT_CODE` |
| `accord_cadre` | l'attribution est-elle un accord-cadre ? | `1` oui · `0` non | `B_FRA_AGREEMENT` |
| `fonds_ue` | le marché est-il financé par des fonds de l'Union ? | `1` oui · `0` non | `B_EU_FUNDS` |
| `nombre_offres` | nombre d'offres reçues | entier, vide si non publié | `NUMBER_OFFERS` |
| `valeur_eur` | valeur de l'attribution en euros | décimal, vide si non publiée, **jamais corrigée** | `AWARD_VALUE_EURO_FIN_1` |
| `titulaire` | entreprise retenue ; plusieurs noms séparés par `---` pour un groupement | texte | `WIN_NAME` |
| `pays_titulaire` | pays du titulaire (premier membre d'un groupement) | code ISO | `WIN_COUNTRY_CODE` |
| `titulaire_etranger` | un membre du titulaire vient-il d'un autre pays que l'acheteur ? | `1` oui · `0` non | `WIN_COUNTRY_CODE` |
| `groupement` | l'attribution va-t-elle à un groupement d'entreprises ? | `1` oui · `0` non | `WIN_NAME` |
| `pme` | le titulaire est-il une PME ? | `O` oui · `N` non · vide si non renseigné | `B_CONTRACTOR_SME` |
| `id_titulaire_publie` | l'identifiant national du titulaire est-il publié ? | `1` oui · `0` non | `WIN_NATIONALID` |

### Les procédures

| Code | Procédure | Compte au test 3 (sans appel à concurrence) |
|---|---|:---:|
| `OPE` | ouverte | non |
| `RES` | restreinte | non |
| `NIC`, `NIP` | négociée avec appel à concurrence | non |
| `COD` | dialogue compétitif | non |
| `INP` | partenariat d'innovation | non |
| `NOC`, `NOP` | négociée sans appel à concurrence | **oui** |
| `AWP` | attribution sans publication préalable | **oui** |

## La population : du fichier source au fichier préparé

Le script [`outils/preparer_donnees.py`](../outils/preparer_donnees.py) délimite la population de la section 2 du programme d'audit. Aucune valeur n'est corrigée : les erreurs restent dans le fichier, car les trouver fait partie de l'audit (test 7).

| Étape | Lignes |
|---|---:|
| Lignes du fichier source TED 2023 (`export_CAN_2023.csv`) | 1 098 451 |
| Hors avis annulés, acheteurs hors UE27 et institutions de l'Union | 1 078 714 |
| Lots déclarés non attribués (procédure infructueuse ou interrompue) | -205 804 |
| Attributions sans titulaire publié | -118 633 |
| Doublons techniques d'une même attribution | -13 168 |
| **Attributions auditées** | **741 109** |

Ces 741 109 attributions viennent de 262 411 avis, publiés par 46 648 acheteurs et attribués à 256 390 titulaires. Les institutions et agences de l'Union (types d'acheteur `5` et `5A`) sont exclues : elles relèvent du règlement financier de l'Union, pas de la directive 2014/24/UE. Quelques avis datés de décembre 2022 appartiennent au jeu 2023 de la Commission, car ils ont été publiés en 2023.

## Reconstruire le fichier depuis la source

Le fichier source (713 Mo, 111 Mo compressé) dépasse la taille autorisée par GitHub : il n'est pas dans ce dépôt. Téléchargez-le sur data.europa.eu, puis :

```bash
pip install -r outils/requirements.txt
python outils/preparer_donnees.py chemin/vers/export_CAN_2023.csv
python outils/verifier_marches.py chemin/vers/export_CAN_2023.csv
```

Le second script recompte aussi le tableau de passage depuis le fichier source, ligne par ligne.

## Source et licence

| | |
|---|---|
| **Producteur** | Commission européenne, DG Marché intérieur, Industrie, Entrepreneuriat et PME (DG GROW), d'après les avis publiés sur Tenders Electronic Daily (TED), supplément au Journal officiel de l'Union européenne |
| **Jeu de données** | TED (CSV subset), *Contract award notices 2023* |
| **Accès** | [data.europa.eu/data/datasets/ted-csv](https://data.europa.eu/data/datasets/ted-csv) |
| **Documentation** | guide des champs de la Commission (*TED CSV codebook*, version 3.5) |
| **Licence** | données ouvertes de l'Union européenne, réutilisation autorisée avec mention de la source (décision 2011/833/UE) |

## Limites connues

- Les valeurs et le nombre d'offres sont déclarés par les acheteurs : le test 7 montre ce qu'il faut en penser avant toute somme.
- Les formulaires eForms, obligatoires depuis le 25 octobre 2023, ne sont pas tous repris dans le jeu CSV de 2023 : la fin de l'année est moins couverte.
- La Commission recommande la prudence sur le statut PME en Roumanie.
- Un même titulaire peut être publié sous plusieurs orthographes : sans identifiant national (test 1), il n'est pas regroupé.
