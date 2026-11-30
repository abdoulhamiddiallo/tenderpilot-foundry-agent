"""Préparation des données du projet TenderPilot à partir du jeu officiel TED (CSV) de la Commission européenne.

Source : Tenders Electronic Daily (TED), sous-ensemble CSV publié par la DG Marché intérieur, Industrie,
Entrepreneuriat et PME (DG GROW) sur data.europa.eu, fichier « TED - Contract award notices 2023 »
(export_CAN_2023.csv, 1 098 451 lignes) : https://data.europa.eu/data/datasets/ted-csv

Le script délimite la population auditée et garde, pour chaque attribution, les champs utiles à l'audit de la
concurrence, avec des noms de colonnes français. Aucune valeur n'est corrigée : les anomalies restent dans le
fichier, car les détecter fait partie de l'audit (test 7).

Population (section 2 du programme) :
    - avis d'attribution non annulés envoyés en 2023 ;
    - acheteurs des 27 États membres de l'Union européenne ;
    - hors institutions et agences de l'Union (codes 5 et 5A), régies par le règlement financier de l'UE ;
    - attributions effectives, c'est-à-dire avec un titulaire publié ;
    - une ligne par attribution (les doublons techniques d'un même avis et d'une même attribution sont retirés).

Utilisation, depuis la racine du dépôt :
    python outils/preparer_donnees.py chemin/vers/export_CAN_2023.csv
"""
import sys

import pandas as pd

UE27 = ["AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "HR", "HU", "IE", "IT",
        "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"]
COLONNES = ["ID_NOTICE_CAN", "ID_AWARD", "DT_DISPATCH", "CANCELLED", "CAE_NAME", "CAE_NATIONALID", "ISO_COUNTRY_CODE",
            "CAE_TYPE", "TYPE_OF_CONTRACT", "CPV", "B_FRA_AGREEMENT", "B_EU_FUNDS", "TOP_TYPE", "CRIT_CODE",
            "INFO_ON_NON_AWARD", "WIN_NAME", "WIN_NATIONALID", "WIN_COUNTRY_CODE", "B_CONTRACTOR_SME",
            "B_AWARDED_TO_A_GROUP", "NUMBER_OFFERS", "AWARD_VALUE_EURO_FIN_1"]


def premier(serie):
    return serie.str.split("---").str[0]


def preparer(source, cible="donnees/attributions_ted_2023.zip"):
    brut = pd.read_csv(source, dtype=str, usecols=COLONNES, low_memory=False)
    comptes = {"lignes_source": len(brut)}
    d = brut[brut.CANCELLED != "1"]
    d = d[d.ISO_COUNTRY_CODE.isin(UE27)]
    d = d[~d.CAE_TYPE.isin(["5", "5A"])]
    comptes["lignes_population"] = len(d)
    comptes["lots_non_attribues"] = int(d.INFO_ON_NON_AWARD.notna().sum())
    d = d[d.INFO_ON_NON_AWARD.isna()]
    comptes["attributions_sans_titulaire"] = int(d.WIN_NAME.isna().sum())
    d = d[d.WIN_NAME.notna()].drop_duplicates(["ID_NOTICE_CAN", "ID_AWARD"])

    pays_tit = d.WIN_COUNTRY_CODE.fillna("")
    etranger = [any(p and p != pays for p in liste.split("---")) for liste, pays in zip(pays_tit, d.ISO_COUNTRY_CODE)]
    pme = d.B_CONTRACTOR_SME.fillna("")
    sortie = pd.DataFrame({
        "id_avis": d.ID_NOTICE_CAN.astype("int64"),
        "id_attribution": d.ID_AWARD.astype("int64"),
        "mois": pd.to_datetime(d.DT_DISPATCH, format="%d/%m/%y").dt.strftime("%Y-%m"),
        "pays": d.ISO_COUNTRY_CODE,
        "type_acheteur": d.CAE_TYPE,
        "acheteur": d.CAE_NAME.str.strip(),
        "id_acheteur_publie": d.CAE_NATIONALID.notna().astype(int),
        "type_marche": d.TYPE_OF_CONTRACT,
        "division_cpv": d.CPV.str[:2],
        "procedure": d.TOP_TYPE,
        "critere": d.CRIT_CODE,
        "accord_cadre": (d.B_FRA_AGREEMENT == "Y").astype(int),
        "fonds_ue": (d.B_EU_FUNDS == "Y").astype(int),
        "nombre_offres": pd.to_numeric(d.NUMBER_OFFERS, errors="coerce").astype("Int64"),
        "valeur_eur": pd.to_numeric(d.AWARD_VALUE_EURO_FIN_1, errors="coerce"),
        "titulaire": d.WIN_NAME.str.strip(),
        "pays_titulaire": premier(pays_tit).replace("", pd.NA),
        "titulaire_etranger": pd.Series(etranger, index=d.index).astype(int),
        "groupement": d.WIN_NAME.str.contains("---", regex=False).astype(int),
        "pme": pme.map(lambda s: "" if not s else ("O" if "Y" in s.split("---") else "N")),
        "id_titulaire_publie": d.WIN_NATIONALID.notna().astype(int),
    })
    sortie = sortie.sort_values(["pays", "id_avis", "id_attribution"])
    sortie.to_csv(cible, index=False, float_format="%.2f",
                  compression={"method": "zip", "archive_name": "attributions_ted_2023.csv"})
    comptes["attributions"] = len(sortie)
    comptes["avis"] = int(sortie.id_avis.nunique())
    print(f"{cible} : " + " · ".join(f"{k} {v}" for k, v in comptes.items()))
    return comptes


if __name__ == "__main__":
    preparer(sys.argv[1] if len(sys.argv) > 1 else "export_CAN_2023.csv")
