"""Contrôle indépendant du moteur TenderPilot.

Recalcule les indicateurs clés par un second chemin de calcul, écrit sans pandas : lecture ligne à ligne avec le
module csv et des dictionnaires, puis comparaison avec les résultats du moteur.

1. Depuis le fichier préparé (toujours) : attributions, offre unique, procédures sans appel, prix seul, PME,
   valeurs impossibles, copies répétées, valeur fiabilisée, acheteurs dépendants et revue approfondie.
2. Depuis le fichier source de la Commission (si son chemin est donné) : le tableau de passage de la section 2.

Utilisation, depuis la racine du dépôt :
    python outils/verifier_marches.py
    python outils/verifier_marches.py chemin/vers/export_CAN_2023.csv
"""
import csv
import io
import zipfile
import sys
from collections import defaultdict

sys.path.insert(0, "agent")
UE27 = {"AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "HR", "HU", "IE", "IT",
        "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK"}


def controle_prepare(chemin="donnees/attributions_ted_2023.zip"):
    with zipfile.ZipFile(chemin) as z:
        lignes = list(csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]), encoding="utf-8")))
    n = len(lignes)
    connus = [l for l in lignes if l["nombre_offres"] != ""]
    uniques = sum(1 for l in connus if float(l["nombre_offres"]) == 1)
    avis = {}
    for l in lignes:
        avis.setdefault(l["id_avis"], l["procedure"])
    sans_appel = sum(1 for p in avis.values() if p in ("NOC", "NOP", "AWP"))
    crit = [l["critere"] for l in lignes if l["critere"] != ""]
    pme = [l["pme"] for l in lignes if l["pme"] in ("O", "N")]

    # valeurs : impossibles, copies répétées, symboliques
    valeur = lambda l: float(l["valeur_eur"]) if l["valeur_eur"] != "" else None
    impossibles = [l for l in lignes if valeur(l) is not None and valeur(l) >= 1e11]
    groupes = defaultdict(list)
    for i, l in enumerate(lignes):
        v = valeur(l)
        if v is not None and 1e6 <= v < 1e11:
            groupes[(l["id_avis"], v)].append(i)
    copies = set()
    exces = 0.0
    nb_groupes = 0
    for (a, v), idx in groupes.items():
        if len(idx) >= 3:
            nb_groupes += 1
            exces += v * (len(idx) - 1)
            copies.update(idx[1:])
    retenue = {}
    for i, l in enumerate(lignes):
        v = valeur(l)
        if v is None or v >= 1e11 or v <= 1 or i in copies:
            continue
        retenue[i] = v
    fiable = sum(retenue.values())

    # test 6 et revue : acheteurs significatifs
    val_ach, nb_ach, val_tit = defaultdict(float), defaultdict(int), defaultdict(float)
    un, connu = defaultdict(int), defaultdict(int)
    for i, l in enumerate(lignes):
        cle = (l["pays"], l["acheteur"])
        if l["nombre_offres"] != "":
            connu[cle] += 1
            un[cle] += float(l["nombre_offres"]) == 1
        v = retenue.get(i)
        if v and v > 0:
            val_ach[cle] += v
            nb_ach[cle] += 1
            val_tit[cle + (l["titulaire"],)] += v
    meilleur = defaultdict(float)
    for (p, a, t), v in val_tit.items():
        meilleur[(p, a)] = max(meilleur[(p, a)], v)
    eligibles = [c for c in val_ach if nb_ach[c] >= 20 and val_ach[c] >= 1e6]
    dependants = [c for c in eligibles if meilleur[c] / val_ach[c] * 100 >= 50]
    revue = [c for c in dependants if connu[c] and un[c] / connu[c] * 100 >= 50]
    return {
        "attributions": n,
        "offre_unique": uniques / len(connus) * 100,
        "sans_appel": sans_appel / len(avis) * 100,
        "prix_seul": crit.count("L") / len(crit) * 100,
        "pme": pme.count("O") / len(pme) * 100,
        "impossibles": len(impossibles),
        "groupes_repetes": nb_groupes,
        "excès_copies": exces,
        "valeur_retenue": fiable,
        "acheteurs_eligibles": len(eligibles),
        "acheteurs_dependants": len(dependants),
        "revue": len(revue),
    }


def controle_source(chemin):
    total = population = non_attribues = sans_titulaire = 0
    vus = set()
    doublons = 0
    with open(chemin, encoding="utf-8", newline="") as f:
        for l in csv.DictReader(f):
            total += 1
            if l["CANCELLED"] == "1" or l["ISO_COUNTRY_CODE"] not in UE27 or l["CAE_TYPE"] in ("5", "5A"):
                continue
            population += 1
            if l["INFO_ON_NON_AWARD"]:
                non_attribues += 1
                continue
            if not l["WIN_NAME"]:
                sans_titulaire += 1
                continue
            cle = (l["ID_NOTICE_CAN"], l["ID_AWARD"])
            if cle in vus:
                doublons += 1
            vus.add(cle)
    return [total, population, -non_attribues, -sans_titulaire, -doublons, len(vus)]


if __name__ == "__main__":
    exec(open("agent/moteur_marches.py", encoding="utf-8").read().split("if __name__")[0])
    r = calculer()
    t = r["totaux"]
    moteur = {
        "attributions": t["attributions"], "offre_unique": t["pop_offre_unique"], "sans_appel": t["pop_sans_appel"],
        "prix_seul": t["pop_prix_seul"], "pme": t["pop_pme"], "impossibles": t["impossibles"],
        "groupes_repetes": t["groupes_repetes"], "excès_copies": t["excès_copies"], "valeur_retenue": t["valeur_retenue"],
        "acheteurs_eligibles": t["pop_acheteurs_eligibles"], "acheteurs_dependants": t["pop_acheteurs_dependants_n"],
        "revue": t["revue_n"],
    }
    independant = controle_prepare()
    ok = 0
    for k, v in moteur.items():
        w = independant[k]
        egal = abs(float(v) - float(w)) <= 1e-6 * max(1.0, abs(float(v)))
        ok += egal
        fv = f"{v:,.4f}".replace(",", " ").replace(".", ",") if isinstance(v, float) else f"{v:,}".replace(",", " ")
        fw = f"{w:,.4f}".replace(",", " ").replace(".", ",") if isinstance(w, float) else f"{w:,}".replace(",", " ")
        print(f"{'✓' if egal else '✗'} {k:<22} moteur {fv:<26} contrôle {fw}")
    total = len(moteur)
    if len(sys.argv) > 1:
        print("\nTABLEAU DE PASSAGE, recompté depuis le fichier source de la Commission")
        source = controle_source(sys.argv[1])
        for (lib, attendu), compte in zip(PONT, source):
            egal = attendu == compte
            ok += egal
            total += 1
            fa, fc = f"{attendu:,}".replace(",", " "), f"{compte:,}".replace(",", " ")
            print(f"{'✓' if egal else '✗'} {lib:<70} programme {fa:>10}   source {fc:>10}")
    print(f"\n{ok} indicateurs sur {total} identiques.")
