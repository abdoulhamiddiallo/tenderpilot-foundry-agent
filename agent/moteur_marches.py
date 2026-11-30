"""Moteur d'audit de TenderPilot : le programme d'audit de la concurrence dans les marchés publics européens, codé une fois pour toutes.

Ce module applique exactement les sections 2 à 6 du Programme_Audit_Concurrence_Marches_UE : population auditée, seuils,
sept tests sur les attributions publiées au Journal officiel de l'Union européenne (fiabilité des données, offre unique,
absence d'appel à concurrence, critère du prix seul, participation des PME, concentration des titulaires chez un acheteur,
anomalies de valeur), revue approfondie des acheteurs à double signal et cartographie des risques par pays.

Données réelles : attributions_ted_2023.zip, extrait du jeu officiel TED (CSV) de la Commission européenne
(DG GROW, data.europa.eu), avis d'attribution publiés en 2023, acheteurs des 27 États membres. Montants en euros, hors TVA.

Utilisation dans l'interpréteur de code de l'agent :
    import glob, time
    for _ in range(20):
        f = glob.glob("/mnt/data/**/*moteur_marches*.py", recursive=True)
        if f: break
        time.sleep(3)
    exec(open(f[0]).read())
    r = calculer()                                   # périmètre officiel du programme
    afficher(r)                                      # tous les résultats, en français
    rapport(r)                                       # rapport complet pour le comité d'audit
    pays(r, "PL")                                    # fiche complète d'un pays
    acheteur(r, "Gemeente Maassluis")                # fiche d'un acheteur
    comparer(offres_inconnues_uniques=True)          # simulation : pire cas sur les nombres d'offres manquants
    comparer(sans_accords_cadres=True)               # simulation : hors accords-cadres
    comparer(exclure_pays=["PL"])                    # simulation : sans un ou plusieurs pays
    exporter_excel(r, "/mnt/data/audit_marches_ue_2023.xlsx")

Utilisation locale, depuis la racine du dépôt :
    python agent/moteur_marches.py
"""
import glob
import os

import numpy as np
import pandas as pd

VERSION = "2026.11.9"
FICHIER = "attributions_ted_2023.zip"
STATUTS = ("RISQUE FAIBLE", "RISQUE MODÉRÉ", "RISQUE ÉLEVÉ")
NA = "NON APPLICABLE"

# Section 2 : tableau de passage de la source à la population (contrôlé par outils/verifier_marches.py)
PONT = [("Lignes du fichier source TED 2023 (export_CAN_2023.csv)", 1098451),
        ("Hors avis annulés, acheteurs hors UE27 et institutions de l'Union", 1078714),
        ("Lots déclarés non attribués (procédure infructueuse ou interrompue)", -205804),
        ("Attributions sans titulaire publié", -118633),
        ("Doublons techniques d'une même attribution", -13168),
        ("Attributions auditées", 741109)]

# Section 3 : seuils
SIGNIFICATION_PCT_VALEUR = 0.5    # seuil de signification : 0,5 % de la valeur fiabilisée de la population
REMONTEE_PCT = 5.0                # seuil de remontée : 5 % du seuil de signification
MIN_PAYS = 500                    # représentativité : au moins 500 attributions pour statuer sur un pays
MIN_ACHETEUR = 20                 # représentativité : au moins 20 attributions valorisées pour statuer sur un acheteur
MIN_VALEUR_ACHETEUR = 1_000_000   # et au moins 1 M€ de valeur retenue

# Section 4 : seuils des tests, repris du Tableau d'affichage du marché unique (Single Market Scoreboard) de la Commission
FIABILITE_SEUILS = (3.0, 10.0)        # 4.1 : part manquante, modéré au-dessus de 3 %, élevé au-dessus de 10 %
OFFRE_UNIQUE_SEUILS = (10.0, 20.0)    # 4.2 : modéré au-dessus de 10 %, élevé au-dessus de 20 % (Scoreboard [1])
SANS_APPEL_SEUILS = (5.0, 10.0)       # 4.3 : modéré au-dessus de 5 %, élevé à partir de 10 % (Scoreboard [2])
PRIX_SEUL_SEUIL = 80.0                # 4.4 : élevé au-dessus de 80 % (Scoreboard [4])
PME_SEUILS = (60.0, 45.0)             # 4.5 : modéré à 60 % ou moins, élevé sous 45 % (Scoreboard [7])
DEPENDANCE_PART = 50.0                # 4.6 : un acheteur est dépendant si un titulaire reçoit au moins 50 % de sa valeur
CONCENTRATION_SEUILS = (15.0, 25.0)   # 4.6 : part des acheteurs dépendants, modéré au-dessus de 15 %, élevé au-dessus de 25 %
VALEUR_IMPOSSIBLE = 1e11              # 4.7 : une attribution de 100 milliards d'euros ou plus est impossible
REPETITION_MIN = 3                    # 4.7 : même valeur reprise sur au moins 3 attributions d'un même avis
REPETITION_VALEUR = 1_000_000         # 4.7 : à partir de 1 M€
COPIES_SEUILS = (1.0, 10.0)           # 4.7 : excès de copies, en % de la valeur, modéré puis élevé
SYMBOLIQUE_SEUIL = 5.0                # 4.7 : part des attributions à 1 € ou moins, modéré au-dessus de 5 %
OFFRE_UNIQUE_REVUE = 50.0             # 5 : revue approfondie d'un acheteur à 50 % d'offre unique ou plus et dépendant
EVAL_ELEVE_N = 3                      # 6 : évaluation RISQUE ÉLEVÉ à partir de 3 tests de concurrence (2 à 6) en risque élevé
CONCURRENCE = ("t2", "t3", "t4", "t5", "t6")   # 6 : tests de concurrence ; les tests 1 et 7 qualifient la fiabilité des données

SANS_APPEL = ("NOC", "NOP", "AWP")
PAYS_FR = {"AT": "Autriche", "BE": "Belgique", "BG": "Bulgarie", "CY": "Chypre", "CZ": "Tchéquie", "DE": "Allemagne",
           "DK": "Danemark", "EE": "Estonie", "ES": "Espagne", "FI": "Finlande", "FR": "France", "GR": "Grèce",
           "HR": "Croatie", "HU": "Hongrie", "IE": "Irlande", "IT": "Italie", "LT": "Lituanie", "LU": "Luxembourg",
           "LV": "Lettonie", "MT": "Malte", "NL": "Pays-Bas", "PL": "Pologne", "PT": "Portugal", "RO": "Roumanie",
           "SE": "Suède", "SI": "Slovénie", "SK": "Slovaquie"}
PROCEDURES_FR = {"OPE": "ouverte", "RES": "restreinte", "NIC": "négociée avec appel à concurrence",
                 "NIP": "négociée avec appel à concurrence", "NOC": "négociée sans appel à concurrence",
                 "NOP": "négociée sans appel à concurrence", "AWP": "attribution sans publication préalable",
                 "COD": "dialogue compétitif", "INP": "partenariat d'innovation"}
TESTS = [("t1", "Test 1 · Fiabilité des données publiées"), ("t2", "Test 2 · Offre unique"),
         ("t3", "Test 3 · Absence d'appel à concurrence"), ("t4", "Test 4 · Critère du prix seul"),
         ("t5", "Test 5 · Participation des PME"), ("t6", "Test 6 · Concentration des titulaires"),
         ("t7", "Test 7 · Anomalies de valeur")]


def _trouver(nom, essais=20, pause=3.0):
    """Retrouve un fichier, même renommé par Foundry (préfixe assistant-...), en patientant s'il n'est pas encore monté."""
    import time
    base = nom.split(".")[0]
    for k in range(essais):
        for motif in (f"/mnt/data/*{nom}", f"/mnt/data/**/*{nom}", f"/mnt/data/**/*{base}*", nom, f"*{nom}",
                      f"../donnees/{nom}", f"donnees/{nom}"):
            trouves = [f for f in glob.glob(motif, recursive=True) if not f.endswith(".py")]
            if trouves:
                return trouves[0]
        if k < essais - 1 and os.path.isdir("/mnt/data"):
            time.sleep(pause)
    raise FileNotFoundError(f"Fichier introuvable : {nom}. Le fichier n'est pas encore monté : relance la même cellule.")


_CACHE = {}


def _imprimer(*args, **kwargs):
    """Affichage du moteur : les noms publiés sont repris tels quels, sauf les tirets longs, affichés en tiret simple."""
    print(*(str(a).replace("\u2013", "-").replace("\u2014", "-") for a in args), **kwargs)


def charger():
    if "d" not in _CACHE:
        d = pd.read_csv(_trouver(FICHIER), dtype={"division_cpv": str, "critere": str, "pme": str, "procedure": str,
                                                  "type_acheteur": str, "pays_titulaire": str})
        for c in ("pays", "type_acheteur", "type_marche", "division_cpv", "procedure", "critere", "pme", "pays_titulaire", "mois"):
            d[c] = d[c].astype("category")
        _CACHE["d"] = d
    return _CACHE["d"]


def _haut(v, modere, eleve, strict_eleve=True):
    if v is None or pd.isna(v):
        return NA
    if (v > eleve) if strict_eleve else (v >= eleve):
        return STATUTS[2]
    return STATUTS[1] if v > modere else STATUTS[0]


def _bas(v, modere, eleve):
    if v is None or pd.isna(v):
        return NA
    return STATUTS[2] if v < eleve else STATUTS[1] if v <= modere else STATUTS[0]


def _pire(statuts):
    s = [x for x in statuts if x in STATUTS]
    return max(s, key=STATUTS.index) if s else NA


def eur(x):
    x = float(x)
    if abs(x) >= 1e9:
        return f"{x / 1e9:,.2f}".replace(",", " ").replace(".", ",") + " Md€"
    if abs(x) >= 1e6:
        return f"{x / 1e6:,.2f}".replace(",", " ").replace(".", ",") + " M€"
    return f"{x:,.0f}".replace(",", " ") + " €"


def pct(x):
    return f"{x:,.2f}".replace(",", " ").replace(".", ",") + " %"


def entier(x):
    return f"{int(round(x)):,}".replace(",", " ")


def _taux(num, den):
    return float(num) / float(den) * 100 if den else np.nan


def _indicateurs(x, av):
    """Indicateurs des tests 1 à 5 pour un sous-ensemble d'attributions x et de ses avis av."""
    k = x.nombre_offres.notna()
    crit = x.critere.notna()
    pme = x.pme.isin(["O", "N"])
    i = {
        "attributions": len(x), "avis": len(av),
        "id_titulaire_manquant": _taux((x.id_titulaire_publie == 0).sum(), len(x)),
        "id_acheteur_manquant": _taux((x.id_acheteur_publie == 0).sum(), len(x)),
        "offres_manquantes": _taux((~k).sum(), len(x)),
        "offres_connues": int(k.sum()),
        "offre_unique_n": int((x.nombre_offres == 1).sum()),
        "offre_unique": _taux((x.nombre_offres == 1).sum(), k.sum()),
        "sans_appel_n": int(av.procedure.isin(SANS_APPEL).sum()),
        "sans_appel": _taux(av.procedure.isin(SANS_APPEL).sum(), len(av)),
        "prix_seul": _taux((x.critere == "L").sum(), crit.sum()),
        "pme": _taux((x.pme == "O").sum(), pme.sum()),
        "titulaire_etranger": _taux(x.titulaire_etranger.sum(), len(x)),
    }
    i["fiabilite"] = max(i["id_titulaire_manquant"], i["id_acheteur_manquant"], i["offres_manquantes"])
    return i


def calculer(offres_inconnues_uniques=False, sans_accords_cadres=False, exclure_pays=None, exclure_acheteurs=None):
    """Exécute les sections 2 à 6 du programme et renvoie tous les résultats."""
    d = charger()
    sim = bool(offres_inconnues_uniques or sans_accords_cadres or exclure_pays or exclure_acheteurs)
    retires = []
    if exclure_pays:
        codes = [p.upper() for p in exclure_pays]
        retires += [f"{PAYS_FR.get(c, c)} ({c})" for c in codes]
        d = d[~d.pays.isin(codes)]
    if exclure_acheteurs:
        m = pd.Series(False, index=d.index)
        for nom in exclure_acheteurs:
            m |= d.acheteur.str.contains(nom, case=False, regex=False)
        retires += sorted(d.loc[m, "acheteur"].unique().tolist())
        d = d[~m]
    if sans_accords_cadres:
        d = d[d.accord_cadre == 0]
    d = d.copy()
    if offres_inconnues_uniques:
        d["nombre_offres"] = d.nombre_offres.fillna(1)
    for c in ("pays", "type_acheteur", "type_marche", "division_cpv", "procedure", "critere", "pme", "pays_titulaire", "mois"):
        if hasattr(d[c], "cat"):
            d[c] = d[c].cat.remove_unused_categories()
    av = d.drop_duplicates("id_avis")

    # Test 7 : anomalies de valeur, avant tout calcul en valeur
    v = d.valeur_eur
    impossible = v >= VALEUR_IMPOSSIBLE
    cand = d[v.notna() & (v >= REPETITION_VALEUR) & ~impossible]
    taille = cand.groupby(["id_avis", "valeur_eur"]).id_attribution.transform("size")
    rep = cand[taille >= REPETITION_MIN]
    copie = pd.Series(False, index=d.index)
    copie.loc[rep.index[rep.duplicated(["id_avis", "valeur_eur"])]] = True
    groupes_rep = rep.groupby(["id_avis", "valeur_eur"]).size()
    symbolique = v.notna() & (v <= 1)
    retenue = v.where(~impossible & ~copie & ~symbolique)
    d = d.assign(impossible=impossible, copie=copie, symbolique=symbolique, valeur_retenue=retenue)
    valeur_brute = float(v.sum())
    valeur_fiable = float(retenue.sum())
    signification = valeur_fiable * SIGNIFICATION_PCT_VALEUR / 100

    # Indicateurs par pays (tests 1 à 5) et population
    g_av = av.groupby("pays", observed=True)
    lignes = []
    for p, x in d.groupby("pays", observed=True):
        if len(x) == 0:
            continue
        i = _indicateurs(x, g_av.get_group(p))
        i["pays"] = p
        i["valeur_brute"] = float(x.valeur_eur.sum())
        i["valeur_retenue"] = float(x.valeur_retenue.sum())
        i["impossibles"] = int(x.impossible.sum())
        i["valeur_impossible"] = float(x.valeur_eur[x.impossible].sum())
        i["excès_copies"] = float(x.valeur_eur[x.copie].sum())
        i["symboliques"] = _taux(x.symbolique.sum(), len(x))
        lignes.append(i)
    pays_df = pd.DataFrame(lignes).set_index("pays")
    pop = _indicateurs(d, av)

    # Test 6 : concentration des titulaires chez un acheteur
    y = d[d.valeur_retenue.notna() & (d.valeur_retenue > 0)]
    ga = y.groupby(["pays", "acheteur"], observed=True)
    ach = pd.DataFrame({"attributions_valorisees": ga.size(), "valeur": ga.valeur_retenue.sum()})
    par_tit = y.groupby(["pays", "acheteur", "titulaire"], observed=True).valeur_retenue.sum()
    idx = par_tit.groupby(level=[0, 1]).idxmax()
    ach["premier_titulaire"] = [i[2] for i in idx.reindex(ach.index)]
    ach["part_premier"] = (par_tit.groupby(level=[0, 1]).max() / ach.valeur * 100).reindex(ach.index)
    toutes = d.groupby(["pays", "acheteur"], observed=True)
    ach["attributions"] = toutes.size().reindex(ach.index)
    aux = pd.DataFrame({"pays": d.pays, "acheteur": d.acheteur, "un": (d.nombre_offres == 1).astype(int), "connu": d.nombre_offres.notna().astype(int)})
    ga2 = aux.groupby(["pays", "acheteur"], observed=True)[["un", "connu"]].sum()
    ach["offre_unique"] = (ga2.un / ga2.connu.replace(0, np.nan) * 100).reindex(ach.index)
    ach["eligible"] = (ach.attributions_valorisees >= MIN_ACHETEUR) & (ach.valeur >= MIN_VALEUR_ACHETEUR)
    ach["dependant"] = ach.eligible & (ach.part_premier >= DEPENDANCE_PART)
    ach["double_signal"] = ach.dependant & (ach.offre_unique >= OFFRE_UNIQUE_REVUE)
    el = ach[ach.eligible]
    dep_pays = el.groupby(level=0, observed=True).dependant.mean() * 100
    pays_df["acheteurs_eligibles"] = el.groupby(level=0, observed=True).size().reindex(pays_df.index).fillna(0).astype(int)
    pays_df["acheteurs_dependants"] = dep_pays.reindex(pays_df.index)
    pop["acheteurs_eligibles"] = int(len(el))
    pop["acheteurs_dependants_n"] = int(el.dependant.sum())
    pop["acheteurs_dependants"] = _taux(el.dependant.sum(), len(el))

    # Statuts par pays
    rep_ok = pays_df.attributions >= MIN_PAYS
    pays_df["t1"] = [(_haut(v, *FIABILITE_SEUILS) if ok else NA) for v, ok in zip(pays_df.fiabilite, rep_ok)]
    pays_df["t2"] = [(_haut(v, *OFFRE_UNIQUE_SEUILS) if ok else NA) for v, ok in zip(pays_df.offre_unique, rep_ok)]
    pays_df["t3"] = [(_haut(v, *SANS_APPEL_SEUILS, strict_eleve=False) if ok else NA) for v, ok in zip(pays_df.sans_appel, rep_ok)]
    pays_df["t4"] = [((STATUTS[2] if v > PRIX_SEUL_SEUIL else STATUTS[0]) if ok and pd.notna(v) else NA) for v, ok in zip(pays_df.prix_seul, rep_ok)]
    pays_df["t5"] = [(_bas(v, *PME_SEUILS) if ok else NA) for v, ok in zip(pays_df.pme, rep_ok)]
    pays_df["t6"] = [(_haut(v, *CONCENTRATION_SEUILS) if n >= 10 else NA) for v, n in zip(pays_df.acheteurs_dependants, pays_df.acheteurs_eligibles)]
    exc = pays_df["excès_copies"] / (pays_df.valeur_retenue + pays_df["excès_copies"]) * 100
    pays_df["excès_copies_pct"] = exc
    pays_df["t7"] = [STATUTS[2] if (n > 0 or e >= COPIES_SEUILS[1]) else STATUTS[1] if (e >= COPIES_SEUILS[0] or s > SYMBOLIQUE_SEUIL) else STATUTS[0]
                     for n, e, s in zip(pays_df.impossibles, exc.fillna(0), pays_df.symboliques)]
    cols_t = list(CONCURRENCE)
    pays_df["tests_eleves"] = (pays_df[cols_t] == STATUTS[2]).sum(axis=1)
    pays_df["tests_moderes"] = (pays_df[cols_t] == STATUTS[1]).sum(axis=1)
    pays_df["evaluation"] = [STATUTS[2] if e >= EVAL_ELEVE_N else STATUTS[1] if (e > 0 or m >= 2) else STATUTS[0]
                             for e, m in zip(pays_df.tests_eleves, pays_df.tests_moderes)]
    pays_df["fiabilite_donnees"] = [_pire([a, b]) for a, b in zip(pays_df.t1, pays_df.t7)]
    pays_df["nom"] = [PAYS_FR.get(p, p) for p in pays_df.index]

    # Statuts de la population
    exc_pop = float(d.valeur_eur[d.copie].sum())
    imp_pop = float(d.valeur_eur[d.impossible].sum())
    st = {
        "t1": _haut(pop["fiabilite"], *FIABILITE_SEUILS),
        "t2": _haut(pop["offre_unique"], *OFFRE_UNIQUE_SEUILS),
        "t3": _haut(pop["sans_appel"], *SANS_APPEL_SEUILS, strict_eleve=False),
        "t4": STATUTS[2] if pop["prix_seul"] > PRIX_SEUL_SEUIL else STATUTS[0],
        "t5": _bas(pop["pme"], *PME_SEUILS),
        "t6": _haut(pop["acheteurs_dependants"], *CONCENTRATION_SEUILS),
        "t7": STATUTS[2] if (imp_pop + exc_pop) >= signification else STATUTS[1] if (imp_pop + exc_pop) >= signification * REMONTEE_PCT / 100 else STATUTS[0],
    }
    valeurs = {
        "t1": f"{pct(pop['fiabilite'])} au plus de champs clés manquants (identifiant du titulaire {pct(pop['id_titulaire_manquant'])}, de l'acheteur {pct(pop['id_acheteur_manquant'])}, nombre d'offres {pct(pop['offres_manquantes'])})",
        "t2": f"{pct(pop['offre_unique'])} des attributions à offre unique ({entier(pop['offre_unique_n'])} sur {entier(pop['offres_connues'])})",
        "t3": f"{pct(pop['sans_appel'])} des procédures sans appel à concurrence ({entier(pop['sans_appel_n'])} avis sur {entier(pop['avis'])})",
        "t4": f"{pct(pop['prix_seul'])} des attributions au seul critère du prix",
        "t5": f"{pct(pop['pme'])} des attributions renseignées remportées par une PME",
        "t6": f"{pct(pop['acheteurs_dependants'])} des acheteurs significatifs dépendants d'un titulaire ({entier(pop['acheteurs_dependants_n'])} sur {entier(pop['acheteurs_eligibles'])})",
        "t7": f"{entier(d.impossible.sum())} valeurs impossibles ({eur(imp_pop)}) · {entier(len(groupes_rep))} valeurs répétées ({eur(exc_pop)} de copies) · {entier(d.symbolique.sum())} valeurs de 1 € ou moins",
    }
    tests = pd.DataFrame([{"code": k, "test": n, "resultat": valeurs[k], "statut": st[k]} for k, n in TESTS])

    # Revue approfondie : acheteurs à double signal
    revue = ach[ach.double_signal].sort_values("valeur", ascending=False)
    totaux = {
        "simulation": sim, "retires": retires, "offres_inconnues_uniques": offres_inconnues_uniques,
        "sans_accords_cadres": sans_accords_cadres,
        "attributions": len(d), "avis": int(av.id_avis.nunique()), "pays": int(d.pays.nunique()),
        "acheteurs": int(len(toutes.size())), "titulaires": int(d.titulaire.nunique()),
        "valeur_brute": valeur_brute, "valeur_impossible": imp_pop, "excès_copies": exc_pop,
        "valeur_symbolique_n": int(d.symbolique.sum()), "valeur_retenue": valeur_fiable,
        "signification": signification, "remontee": signification * REMONTEE_PCT / 100,
        "impossibles": int(d.impossible.sum()), "groupes_repetes": int(len(groupes_rep)),
        "attributions_copies": int(d.copie.sum()), "revue_n": int(len(revue)), "revue_valeur": float(revue.valeur.sum()),
        "eval_elevees": int((pays_df.evaluation == STATUTS[2]).sum()), "eval_moderees": int((pays_df.evaluation == STATUTS[1]).sum()),
        "eval_faibles": int((pays_df.evaluation == STATUTS[0]).sum()),
    }
    totaux.update({f"pop_{k}": v for k, v in pop.items()})
    imp = d[d.impossible][["id_avis", "pays", "acheteur", "titulaire", "valeur_eur"]].sort_values("valeur_eur", ascending=False)
    copies = (rep.assign(n=taille[taille >= REPETITION_MIN]).groupby(["id_avis", "valeur_eur"], observed=True)
              .agg(pays=("pays", "first"), acheteur=("acheteur", "first"), attributions=("n", "first")).reset_index())
    copies["excès"] = copies.valeur_eur * (copies.attributions - 1)
    copies = copies.sort_values("excès", ascending=False)
    return {"totaux": totaux, "tests": tests, "pays": pays_df, "acheteurs": ach, "revue": revue, "donnees": d,
            "impossibles": imp, "copies": copies}


def court(nom):
    """Nom d'un titulaire ; un groupement est réduit à son premier membre suivi du nombre d'autres membres."""
    parts = [x.strip() for x in str(nom).split("---") if x.strip()]
    if len(parts) <= 1:
        return parts[0] if parts else str(nom)
    return f"{parts[0]} et {len(parts) - 1} autre{'s' if len(parts) > 2 else ''} membre{'s' if len(parts) > 2 else ''} du groupement"


def url_ted(id_avis):
    s = str(int(id_avis))
    return f"https://ted.europa.eu/fr/notice/-/detail/{int(s[4:])}-{s[:4]}"


PROCEDURES = {
    "t1": "Signalement à l'autorité nationale de publication des champs manquants et contrôle de second niveau sur un échantillon d'avis, avant toute conclusion pays par pays.",
    "t2": "Revue, acheteur par acheteur, des marchés à offre unique : publicité, délais de réponse, critères de sélection et allotissement.",
    "t3": "Contrôle des justifications de la procédure négociée sans appel à concurrence (article 32 de la directive 2014/24/UE) sur les avis les plus élevés.",
    "t4": "Revue des cahiers des charges attribués au seul prix : adéquation de l'objet du marché et coût du cycle de vie (article 67 de la directive 2014/24/UE).",
    "t5": "Revue de l'allotissement et des exigences de capacité qui écartent les PME (article 46 de la directive 2014/24/UE).",
    "t6": "Revue des acheteurs dépendants : historique du titulaire, renouvellements, avenants et durée des accords-cadres.",
    "t7": "Correction des valeurs à la source avec l'Office des publications, puis recalcul des agrégats en valeur sur la valeur fiabilisée.",
}
CRITERES = {
    "t1": "Les champs clés (identifiant du titulaire et de l'acheteur, nombre d'offres) sont publiés ; modéré au-dessus de 3 % manquants, élevé au-dessus de 10 % (indicateurs [11] et [12] du Tableau d'affichage)",
    "t2": "Une attribution reçoit au moins deux offres ; modéré au-dessus de 10 % d'offres uniques, élevé au-dessus de 20 % (indicateur [1] du Tableau d'affichage)",
    "t3": "Une procédure commence par un appel à concurrence ; modéré au-dessus de 5 % de procédures sans appel, élevé à partir de 10 % (indicateur [2])",
    "t4": "Le prix n'est pas le seul critère d'attribution ; élevé au-dessus de 80 % des attributions au seul prix (indicateur [4])",
    "t5": "Les PME remportent une part significative des attributions ; modéré à 60 % ou moins, élevé sous 45 % (indicateur [7])",
    "t6": "Aucun titulaire ne reçoit seul au moins 50 % de la valeur d'un acheteur significatif ; modéré au-dessus de 15 % d'acheteurs dépendants, élevé au-dessus de 25 %",
    "t7": "Chaque valeur publiée est plausible et comptée une seule fois ; élevé quand les anomalies dépassent le seuil de signification",
}
RISQUES = {
    "t1": "Risque que les indicateurs de concurrence soient calculés sur des données incomplètes et que les titulaires ne puissent pas être suivis.",
    "t2": "Risque de concurrence insuffisante et de prix plus élevés pour l'acheteur public.",
    "t3": "Risque d'atteinte au principe de transparence et d'égalité de traitement des candidats.",
    "t4": "Risque d'achats au moindre prix au détriment de la qualité et du coût complet.",
    "t5": "Risque d'exclusion des PME de la commande publique.",
    "t6": "Risque de dépendance d'un acheteur envers un fournisseur et de perte de pouvoir de négociation.",
    "t7": "Risque que les statistiques publiques en valeur soient faussées par des erreurs de saisie et des doubles comptes.",
}


def _liste_pays(r, code, n=None):
    p = r["pays"]
    col = {"t1": "fiabilite", "t2": "offre_unique", "t3": "sans_appel", "t4": "prix_seul", "t5": "pme", "t6": "acheteurs_dependants", "t7": "excès_copies_pct"}[code]
    out = {}
    for s in (STATUTS[2], STATUTS[1]):
        sel = p[p[code] == s].sort_values(col, ascending=(code == "t5"))
        if code == "t7":
            out[s] = [f"{l.nom} {pct(l[col])} de la valeur en copies" + (f" et {int(l.impossibles)} valeur{'s' if l.impossibles > 1 else ''} impossible{'s' if l.impossibles > 1 else ''}" if l.impossibles else "")
                      for _, l in sel.iterrows()][:n]
        else:
            out[s] = [f"{l.nom} {pct(l[col])}" for _, l in sel.iterrows()][:n]
    return out


def afficher(r):
    """Affiche les résultats de l'audit au format du programme."""
    t, p = r["totaux"], r["pays"]
    _imprimer(f"Moteur d'audit TenderPilot · version {VERSION}\n")
    if t["simulation"]:
        _imprimer("PÉRIMÈTRE DE SIMULATION : les résultats officiels du programme ne changent pas.\n")
    _imprimer("POPULATION AUDITÉE (section 2) : avis d'attribution publiés en 2023 au Journal officiel de l'Union européenne (TED), "
          "acheteurs des 27 États membres, hors institutions de l'Union")
    _imprimer(f"{entier(t['attributions'])} attributions · {entier(t['avis'])} avis · {t['pays']} pays · {entier(t['acheteurs'])} acheteurs · {entier(t['titulaires'])} titulaires")
    _imprimer("TABLEAU DE PASSAGE | NOMBRE")
    for lib, n in PONT:
        _imprimer(f"{lib} | {entier(n)}")
    _imprimer(f"VALEURS (section 3) | valeur publiée brute {eur(t['valeur_brute'])} · valeurs impossibles {eur(t['valeur_impossible'])} · "
          f"copies répétées {eur(t['excès_copies'])} · valeur fiabilisée {eur(t['valeur_retenue'])}")
    _imprimer(f"SEUILS (section 3) | signification {eur(t['signification'])} (0,5 % de la valeur fiabilisée) · remontée {eur(t['remontee'])} · "
          f"représentativité : {MIN_PAYS} attributions par pays, {MIN_ACHETEUR} attributions valorisées et 1 M€ par acheteur\n")
    _imprimer("PAYS | ATTRIBUTIONS | OFFRE UNIQUE | SANS APPEL | PRIX SEUL | PME | VALEUR FIABILISÉE")
    for c, l in p.sort_values("attributions", ascending=False).iterrows():
        _imprimer(f"{l.nom} ({c}) | {entier(l.attributions)} | {pct(l.offre_unique)} | {pct(l.sans_appel)} | {pct(l.prix_seul)} | {pct(l.pme)} | {eur(l.valeur_retenue)}")
    _imprimer("\nSYNTHÈSE DES TESTS (section 6)\nTEST | RÉSULTAT | STATUT DE LA POPULATION")
    for _, l in r["tests"].iterrows():
        _imprimer(f"{l.test} | {l.resultat} | {l.statut}")
    _imprimer("\nPAYS PAR TEST (section 4)")
    for code, nom in TESTS:
        li = _liste_pays(r, code)
        _imprimer(f"{nom} · ÉLEVÉ : " + (" ; ".join(li[STATUTS[2]]) or "aucun") + " · MODÉRÉ : " + (" ; ".join(li[STATUTS[1]]) or "aucun"))
    _imprimer("\nTEST 7 · VALEURS IMPOSSIBLES | AVIS | PAYS | ACHETEUR | TITULAIRE | VALEUR")
    for _, l in r["impossibles"].iterrows():
        _imprimer(f"{l.id_avis} | {l.pays} | {l.acheteur} | {court(l.titulaire)} | {eur(l.valeur_eur)}")
    _imprimer("TEST 7 · PREMIÈRES VALEURS RÉPÉTÉES | AVIS | PAYS | ACHETEUR | ATTRIBUTIONS | VALEUR RÉPÉTÉE | EXCÈS")
    for _, l in r["copies"].head(5).iterrows():
        _imprimer(f"{l.id_avis} | {l.pays} | {l.acheteur} | {entier(l.attributions)} | {eur(l.valeur_eur)} | {eur(l['excès'])}")
    _imprimer("\nCARTOGRAPHIE PAR PAYS (section 6) : évaluation d'ensemble sur les tests de concurrence 2 à 6, fiabilité des données sur les tests 1 et 7\nPAYS | T1 | T2 | T3 | T4 | T5 | T6 | T7 | ÉVALUATION DE LA CONCURRENCE")
    abr = {STATUTS[0]: "FAIBLE", STATUTS[1]: "MODÉRÉ", STATUTS[2]: "ÉLEVÉ", NA: "NA"}
    for c, l in p.sort_values(["tests_eleves", "tests_moderes"], ascending=False).iterrows():
        _imprimer(f"{l.nom} | " + " | ".join(abr[l[k]] for k, _ in TESTS) + f" | {l.evaluation}")
    _imprimer(f"Évaluations : {t['eval_elevees']} RISQUE ÉLEVÉ · {t['eval_moderees']} RISQUE MODÉRÉ · {t['eval_faibles']} RISQUE FAIBLE")
    _imprimer(f"\nREVUE APPROFONDIE (section 5) : {t['revue_n']} acheteurs à double signal (dépendance d'au moins 50 % envers un titulaire "
          f"et au moins 50 % d'offres uniques) · {eur(t['revue_valeur'])} de valeur fiabilisée")
    _imprimer("ACHETEUR | PAYS | ATTRIBUTIONS | OFFRE UNIQUE | PREMIER TITULAIRE | PART | VALEUR")
    for (c, a), l in r["revue"].head(10).iterrows():
        _imprimer(f"{a} | {c} | {entier(l.attributions)} | {pct(l.offre_unique)} | {court(l.premier_titulaire)} | {pct(l.part_premier)} | {eur(l.valeur)}")
    _imprimer("\nSuites à donner (section 7), une procédure par test :")
    for code, nom in TESTS:
        _imprimer(f"{nom} : {PROCEDURES[code]}")
    _imprimer("\nDonnées : jeu officiel TED (CSV) de la Commission européenne, avis d'attribution 2023 · un constat analytique signale un point à examiner, "
          "il ne constitue ni une preuve d'irrégularité ni une accusation envers un acheteur ou une entreprise (section 8).")


def rapport(r):
    """Rapport complet pour le comité d'audit, rédigé une fois pour toutes : il est recopié tel quel par l'agent."""
    t, p = r["totaux"], r["pays"]
    tests = r["tests"].set_index("code")
    eleves = tests[tests.statut == STATUTS[2]]
    _imprimer("Rapport d'audit · Concurrence dans les marchés publics européens, avis d'attribution 2023\n")
    _imprimer("Synthèse")
    _imprimer(f"L'audit couvre {entier(t['attributions'])} attributions de marchés publics publiées en 2023 au Journal officiel de l'Union européenne "
          f"par {entier(t['acheteurs'])} acheteurs des 27 États membres, pour {eur(t['valeur_retenue'])} de valeur fiabilisée.")
    _imprimer(f"La valeur publiée brute atteint {eur(t['valeur_brute'])} : {entier(t['impossibles'])} valeurs impossibles en représentent {eur(t['valeur_impossible'])} "
          f"et {entier(t['groupes_repetes'])} valeurs répétées ajoutent {eur(t['excès_copies'])} de copies ; l'audit raisonne sur la valeur fiabilisée.")
    _imprimer(f"{len(eleves)} tests sont en RISQUE ÉLEVÉ pour la population : " + " ; ".join(f"{tests.loc[k, 'test'].split(' · ')[1].lower()} ({tests.loc[k, 'resultat'].split(' (')[0]})" for k in eleves.index)
          + f". {t['eval_elevees']} pays ont une évaluation de la concurrence en RISQUE ÉLEVÉ (au moins trois tests de concurrence en risque élevé) : "
          + ", ".join(p[p.evaluation == STATUTS[2]].sort_values("tests_eleves", ascending=False).nom) + ". "
          "Ces constats signalent des points à examiner et ne constituent ni une preuve d'irrégularité ni une accusation (section 8).\n")
    _imprimer("Périmètre")
    _imprimer(f"Population (section 2) : {entier(t['attributions'])} attributions · {entier(t['avis'])} avis · {entier(t['acheteurs'])} acheteurs · {entier(t['titulaires'])} titulaires · 27 pays.")
    _imprimer("Tableau de passage : " + " ; ".join(f"{lib} {entier(abs(n))}" for lib, n in PONT) + ".")
    _imprimer(f"Seuils (section 3) : signification {eur(t['signification'])}, soit 0,5 % de la valeur fiabilisée · remontée {eur(t['remontee'])} · "
          f"représentativité de {MIN_PAYS} attributions par pays et de {MIN_ACHETEUR} attributions valorisées pour 1 M€ par acheteur.\n")
    _imprimer("Résultats des sept tests")
    _imprimer("Test | Résultat | Statut")
    for _, l in r["tests"].iterrows():
        _imprimer(f"{l.test} | {l.resultat} | {l.statut}")
    _imprimer("\nConstats majeurs\n")
    ordre = sorted(tests.index, key=lambda k: -STATUTS.index(tests.loc[k, "statut"]) if tests.loc[k, "statut"] in STATUTS else 1)
    for k in ordre:
        st = tests.loc[k, "statut"]
        li = _liste_pays(r, k)
        if st == STATUTS[0] and not li[STATUTS[2]] and not li[STATUTS[1]]:
            continue
        _imprimer(f"{tests.loc[k, 'test']} · {st} pour la population")
        constat = tests.loc[k, "resultat"]
        if li[STATUTS[2]]:
            constat += " ; pays en RISQUE ÉLEVÉ : " + " ; ".join(li[STATUTS[2]])
        if li[STATUTS[1]]:
            constat += " ; pays en RISQUE MODÉRÉ : " + " ; ".join(li[STATUTS[1]])
        if k == "t7":
            constat += " ; " + " ; ".join(f"avis {l.id_avis} ({l.pays}, {l.acheteur}) : {eur(l.valeur_eur)}" for _, l in r["impossibles"].iterrows())
        _imprimer(f"Constat : {constat}.")
        _imprimer(f"Critère (section 4.{k[1]}) : {CRITERES[k]}.")
        _imprimer(f"Risque : {RISQUES[k]}")
        _imprimer(f"Recommandation (section 7) : {PROCEDURES[k]}\n")
    _imprimer("Cartographie des risques par pays (section 6)")
    _imprimer("L'évaluation de la concurrence repose sur les tests 2 à 6 ; les tests 1 et 7 qualifient la fiabilité des données.")
    _imprimer(f"Évaluations : {t['eval_elevees']} RISQUE ÉLEVÉ · {t['eval_moderees']} RISQUE MODÉRÉ · {t['eval_faibles']} RISQUE FAIBLE.")
    _imprimer("Pays | Offre unique | Sans appel | Prix seul | PME | Tests de concurrence en risque élevé | Concurrence | Fiabilité des données")
    for c, l in p.sort_values(["tests_eleves", "offre_unique"], ascending=False).iterrows():
        _imprimer(f"{l.nom} | {pct(l.offre_unique)} | {pct(l.sans_appel)} | {pct(l.prix_seul)} | {pct(l.pme)} | {int(l.tests_eleves)} | {l.evaluation} | {l.fiabilite_donnees}")
    _imprimer("\nRevue approfondie (section 5)")
    _imprimer(f"{t['revue_n']} acheteurs cumulent une dépendance d'au moins 50 % envers un titulaire et au moins 50 % d'offres uniques, pour "
          f"{eur(t['revue_valeur'])} de valeur fiabilisée ; chacun fait l'objet d'une revue sur pièces. Les plus importants : "
          + " ; ".join(f"{a} ({c}) : {pct(l.offre_unique)} d'offres uniques, {pct(l.part_premier)} pour {court(l.premier_titulaire)}" for (c, a), l in r["revue"].head(5).iterrows()) + ".\n")
    _imprimer("Suites à donner (section 7)")
    for k in ordre:
        if tests.loc[k, "statut"] != STATUTS[0]:
            _imprimer(f"{tests.loc[k, 'test']} : {PROCEDURES[k]}")
    _imprimer("\nDonnées TED 2023 (jeu officiel CSV de la Commission européenne) · sections citées : 2, 3, 4, 5, 6, 7, 8")


def pays(r, code):
    """Fiche complète d'un pays."""
    p = r["pays"]
    code = code.upper()
    if code not in p.index:
        trouve = [c for c, n in PAYS_FR.items() if code.lower() in n.lower()]
        code = trouve[0] if trouve else code
    l = p.loc[code]
    _imprimer(f"FICHE PAYS · {l.nom} ({code}) (faits publiés au TED, 2023)")
    _imprimer(f"Attributions · {entier(l.attributions)} · avis {entier(l.avis)} · valeur fiabilisée {eur(l.valeur_retenue)}")
    for k, nom in TESTS:
        col = {"t1": "fiabilite", "t2": "offre_unique", "t3": "sans_appel", "t4": "prix_seul", "t5": "pme", "t6": "acheteurs_dependants", "t7": "excès_copies_pct"}[k]
        _imprimer(f"{nom} · {pct(l[col]) if pd.notna(l[col]) else 'non disponible'} · {l[k]}")
    _imprimer(f"Titulaires étrangers · {pct(l.titulaire_etranger)} des attributions")
    _imprimer(f"Évaluation de la concurrence (section 6) · {l.evaluation} ({int(l.tests_eleves)} tests de concurrence en risque élevé sur 5) · fiabilité des données (tests 1 et 7) · {l.fiabilite_donnees}")
    rv = r["revue"]
    rv = rv[rv.index.get_level_values(0) == code]
    if len(rv):
        _imprimer(f"Acheteurs en revue approfondie (section 5) · {len(rv)} · " + " ; ".join(f"{a} ({pct(x.offre_unique)} d'offres uniques)" for (c, a), x in rv.head(5).iterrows()))
    r["fiche_pays"] = l


def acheteur(r, nom):
    """Fiche d'un acheteur (recherche sur une partie du nom)."""
    a = r["acheteurs"]
    m = [i for i in a.index if nom.lower() in i[1].lower()]
    if not m:
        _imprimer(f"Aucun acheteur dont le nom contient « {nom} » dans les attributions valorisées.")
        return
    m = sorted(m, key=lambda i: -a.loc[i, "valeur"])[0]
    l = a.loc[m]
    _imprimer(f"FICHE ACHETEUR · {m[1]} ({PAYS_FR.get(m[0], m[0])}) (faits publiés au TED, 2023)")
    _imprimer(f"Attributions · {entier(l.attributions)} · valorisées {entier(l.attributions_valorisees)} · valeur retenue {eur(l.valeur)}")
    _imprimer(f"Offre unique · {pct(l.offre_unique) if pd.notna(l.offre_unique) else 'non disponible'}")
    _imprimer(f"Premier titulaire · {court(l.premier_titulaire)} · {pct(l.part_premier)} de la valeur retenue")
    _imprimer(f"Acheteur significatif (section 3) · {'oui' if l.eligible else 'non'} · dépendant (test 6) · {'oui' if l.dependant else 'non'} · revue approfondie (section 5) · {'oui' if l.double_signal else 'non'}")
    d = r["donnees"]
    x = d[(d.pays == m[0]) & (d.acheteur == m[1])]
    anomalies = x[x.impossible | x.copie]
    if len(anomalies):
        _imprimer(f"Anomalies de valeur (test 7) · {len(anomalies)} attribution(s) : " + " ; ".join(f"avis {i} : {eur(v)}" for i, v in zip(anomalies.id_avis, anomalies.valeur_eur)) + f" · avis en ligne : {url_ted(anomalies.id_avis.iloc[0])}")
    suites = []
    if l.double_signal or (pd.notna(l.offre_unique) and l.offre_unique >= 50):
        suites.append("t2")
    if l.dependant:
        suites.append("t6")
    if len(anomalies):
        suites.append("t7")
    noms = dict(TESTS)
    for code in suites:
        _imprimer(f"Suites à donner (section 7) · {noms[code]} : {PROCEDURES[code]}")
    r["fiche_acheteur"] = l


def comparer(offres_inconnues_uniques=False, sans_accords_cadres=False, exclure_pays=None, exclure_acheteurs=None):
    """Simulation : recalcule l'audit et affiche chaque indicateur qui change, avant · après, puis une réponse rédigée."""
    officiel = calculer()
    sim = calculer(offres_inconnues_uniques=offres_inconnues_uniques, sans_accords_cadres=sans_accords_cadres,
                   exclure_pays=exclure_pays, exclure_acheteurs=exclure_acheteurs)
    perimetre = []
    if offres_inconnues_uniques:
        perimetre.append("pire cas : chaque attribution sans nombre d'offres publié est comptée à offre unique")
    if sans_accords_cadres:
        perimetre.append("hors accords-cadres")
    if sim["totaux"]["retires"]:
        perimetre.append("retirés du périmètre : " + ", ".join(sim["totaux"]["retires"][:10]))
    _imprimer("SIMULATION (" + " · ".join(perimetre) + ") : les résultats officiels du programme ne changent pas (sections 2 et 8).")
    t0, t1 = officiel["totaux"], sim["totaux"]
    lignes = []
    paires = [("Attributions auditées", entier(t0["attributions"]), entier(t1["attributions"])),
              ("Offre unique, population (test 2)", pct(t0["pop_offre_unique"]), pct(t1["pop_offre_unique"])),
              ("Procédures sans appel à concurrence (test 3)", pct(t0["pop_sans_appel"]), pct(t1["pop_sans_appel"])),
              ("Attributions au seul prix (test 4)", pct(t0["pop_prix_seul"]), pct(t1["pop_prix_seul"])),
              ("Attributions remportées par une PME (test 5)", pct(t0["pop_pme"]), pct(t1["pop_pme"])),
              ("Acheteurs dépendants (test 6)", pct(t0["pop_acheteurs_dependants"]), pct(t1["pop_acheteurs_dependants"])),
              ("Valeur fiabilisée", eur(t0["valeur_retenue"]), eur(t1["valeur_retenue"])),
              ("Pays en évaluation RISQUE ÉLEVÉ (section 6)", entier(t0["eval_elevees"]), entier(t1["eval_elevees"])),
              ("Acheteurs en revue approfondie (section 5)", entier(t0["revue_n"]), entier(t1["revue_n"]))]
    _imprimer("INDICATEUR | AVANT (OFFICIEL) | APRÈS (SIMULATION)")
    for nom, a, s in paires:
        if a != s:
            _imprimer(f"{nom} | {a} | {s}")
            lignes.append(f"{nom} : {a}, puis {s}")
    t_off = officiel["tests"].set_index("code")
    for _, l in sim["tests"].iterrows():
        a = t_off.loc[l.code]
        if a.statut != l.statut:
            _imprimer(f"{l.test} | {a.statut} | {l.statut}")
            lignes.append(f"{l.test} : {a.statut}, puis {l.statut}")
    p0, p1 = officiel["pays"], sim["pays"]
    chg = []
    colonnes = {"t1": "fiabilite", "t2": "offre_unique", "t3": "sans_appel", "t4": "prix_seul", "t5": "pme", "t6": "acheteurs_dependants", "t7": "excès_copies_pct"}
    for c in p1.index:
        if p0.evaluation[c] != p1.evaluation[c]:
            chg.append(f"{p1.nom[c]} · évaluation de la concurrence : {p0.evaluation[c]}, puis {p1.evaluation[c]}")
    autres = []
    for c in p1.index:
        for k, nom in TESTS:
            if p0[k][c] != p1[k][c]:
                lib = nom.split(" · ")[1]
                lib = lib[0].lower() + lib[1:]
                autres.append(f"{p1.nom[c]} · {lib} : {pct(p0[colonnes[k]][c])} · {p0[k][c]}, puis {pct(p1[colonnes[k]][c])} · {p1[k][c]}")
    if len(autres) <= 6:
        chg += autres
    else:
        chg.append(f"Changements de statut d'un test pour un pays : {len(autres)}")
    for x in chg:
        _imprimer(x.replace(" : ", " | ", 1).replace(", puis ", " | "))
    _imprimer("")
    _imprimer("Simulation (" + " · ".join(perimetre) + ") · indicateurs qui changent, avant puis après")
    for x in lignes + chg:
        _imprimer(x)
    if not lignes and not chg:
        _imprimer("Aucun indicateur ni statut ne change")
    _imprimer("Sur ce périmètre simulé, les résultats officiels du programme ne changent pas (sections 2 et 8).")
    _CACHE["simulation"] = sim


def exporter_excel(r, chemin="/mnt/data/audit_marches_ue_2023.xlsx"):
    """Classeur de travail : synthèse, pays, acheteurs, revue, anomalies."""
    with pd.ExcelWriter(chemin) as classeur:
        r["tests"].to_excel(classeur, sheet_name="Synthèse", index=False)
        r["pays"].reset_index().to_excel(classeur, sheet_name="Pays", index=False)
        r["revue"].reset_index().to_excel(classeur, sheet_name="Revue approfondie", index=False)
        r["acheteurs"][r["acheteurs"].eligible].reset_index().to_excel(classeur, sheet_name="Acheteurs significatifs", index=False)
        r["impossibles"].to_excel(classeur, sheet_name="Valeurs impossibles", index=False)
        r["copies"].head(1000).to_excel(classeur, sheet_name="Valeurs répétées", index=False)
    return chemin


if __name__ == "__main__" and "__file__" in globals():   # exécution locale seulement, pas dans l'interpréteur de code
    resultats = calculer()
    afficher(resultats)
