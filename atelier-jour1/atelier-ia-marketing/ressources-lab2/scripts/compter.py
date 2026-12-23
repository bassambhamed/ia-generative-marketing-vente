#!/usr/bin/env python3
"""Contrôle un classement d'avis et compte les thèmes et les sentiments.

Usage : python3 compter.py avis.csv classement.csv
  avis.csv        colonnes id_avis, commentaire (et d'autres, ignorées)
  classement.csv  colonnes id_avis, theme, sentiment
Aucune dépendance. Code de sortie 1 si le classement est incomplet ou invalide.
"""
import csv
import re
import sys
from collections import Counter

THEMES = ["texture_absorption", "douceur_hydratation", "parfum", "emballage_pompe",
          "livraison", "prix", "tolerance", "origine_naturalite"]
SENTIMENTS = ["positif", "neutre", "négatif"]
MEDICAL = re.compile(r"gu[ée]ri|ecz[ée]ma|psoriasis|acn[ée]|dermatite", re.I)


def lire(chemin):
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    avis = {r["id_avis"]: r["commentaire"] for r in lire(sys.argv[1])}
    classement = lire(sys.argv[2])

    erreurs = []
    vus = Counter(r["id_avis"] for r in classement)
    erreurs += [f"{i} : classé {n} fois" for i, n in vus.items() if n > 1]
    erreurs += [f"{i} : absent du classement" for i in avis if i not in vus]
    erreurs += [f"{i} : inconnu dans les avis" for i in vus if i not in avis]
    for r in classement:
        if r["theme"] not in THEMES:
            erreurs.append(f"{r['id_avis']} : thème inconnu « {r['theme']} »")
        if r["sentiment"] not in SENTIMENTS:
            erreurs.append(f"{r['id_avis']} : sentiment inconnu « {r['sentiment']} »")
    if erreurs:
        print(f"Contrôle : {len(erreurs)} erreur(s)")
        print("\n".join(erreurs[:20]))
        sys.exit(1)

    print(f"Contrôle : OK ({len(classement)} avis)\n")
    croise = Counter((r["theme"], r["sentiment"]) for r in classement)
    total = Counter(r["theme"] for r in classement)
    print("| Thème | Positif | Neutre | Négatif | Total | Part négative |")
    print("|---|---|---|---|---|---|")
    for t in sorted(total, key=lambda t: -croise[t, "négatif"]):
        p, n, g = (croise[t, s] for s in SENTIMENTS)
        print(f"| {t} | {p} | {n} | {g} | {total[t]} | {g / total[t]:.0%} |".replace("%", " %"))
    s = Counter(r["sentiment"] for r in classement)
    print(f"| **Total** | {s['positif']} | {s['neutre']} | {s['négatif']} | {len(classement)} | "
          f"{s['négatif'] / len(classement):.0%} |".replace("%", " %"))

    a_verifier = [i for i, c in avis.items() if MEDICAL.search(c)]
    print("\nÀ vérifier avant toute citation (vocabulaire médical) :", ", ".join(a_verifier) or "aucun")


if __name__ == "__main__":
    main()
