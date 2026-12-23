#!/usr/bin/env python3
"""Calcule CTR, CPC, CPA et ROAS à partir d'un export de campagnes.

Usage : python3 kpi.py export.csv [--par campagne|plateforme|mois|objectif]
Colonnes attendues : mois, plateforme, campagne, objectif, impressions, clics,
                     depenses_tnd, conversions, revenu_tnd
Les ratios sont calculés sur les totaux, jamais par moyenne de ratios. Aucune dépendance.
"""
import argparse
import csv
from collections import defaultdict

MESURES = ["impressions", "clics", "depenses_tnd", "conversions", "revenu_tnd"]


def nombre(x, dec=2):
    return "—" if x is None else f"{x:,.{dec}f}".replace(",", " ").replace(".", ",")


def ratio(a, b, k=1):
    return a / b * k if b else None


def ligne(nom, t):
    return (f"| {nom} | {nombre(t['impressions'], 0)} | {nombre(t['clics'], 0)} | {nombre(t['depenses_tnd'], 0)} | "
            f"{nombre(t['conversions'], 0)} | {nombre(ratio(t['clics'], t['impressions'], 100))} % | "
            f"{nombre(ratio(t['depenses_tnd'], t['clics']))} | {nombre(ratio(t['depenses_tnd'], t['conversions']), 1)} | "
            f"{nombre(ratio(t['revenu_tnd'], t['depenses_tnd']))} |").replace("— %", "—")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("export")
    p.add_argument("--par", default="campagne", choices=["campagne", "plateforme", "mois", "objectif"])
    a = p.parse_args()

    with open(a.export, encoding="utf-8-sig", newline="") as f:
        lignes = list(csv.DictReader(f))
    manque = [c for c in MESURES + [a.par] if not lignes or c not in lignes[0]]
    if manque:
        p.error("colonnes absentes : " + ", ".join(manque))

    groupes = defaultdict(lambda: dict.fromkeys(MESURES, 0.0))
    total, alertes = dict.fromkeys(MESURES, 0.0), []
    for r in lignes:
        for m in MESURES:
            v = float(r[m] or 0)
            groupes[r[a.par]][m] += v
            total[m] += v
        if float(r["conversions"] or 0) == 0:
            alertes.append(f"{r.get('campagne', '?')}, {r.get('mois', '?')} : aucune conversion, CPA non calculable")
        if float(r["clics"]) > float(r["impressions"]):
            alertes.append(f"{r.get('campagne', '?')}, {r.get('mois', '?')} : plus de clics que d'impressions")

    print(f"| {a.par.capitalize()} | Impressions | Clics | Dépenses (TND) | Conversions | CTR | CPC (TND) | CPA (TND) | ROAS |")
    print("|---|---|---|---|---|---|---|---|---|")
    cle = (lambda g: g) if a.par == "mois" else (lambda g: -groupes[g]["depenses_tnd"])
    for g in sorted(groupes, key=cle):
        print(ligne(g, groupes[g]))
    print(ligne("**Total**", total))
    print(f"\n{len(lignes)} lignes lues. Ratios calculés sur les totaux.")
    print("Alertes :" + ("".join(f"\n- {x}" for x in alertes) if alertes else " aucune"))


if __name__ == "__main__":
    main()
