#!/usr/bin/env python3
"""Calcule le prix net, le total et la marge du revendeur. Aucune dépendance.

Taux de marque = marge / prix de vente HT. Taux de marge = marge / prix d'achat HT. Ne pas les confondre.

Usage : python3 calcul.py --quantite 48 --tarif 74 --remise 5 --public 129 [--tva 19]
Le tarif, la remise et la TVA se lisent dans la grille en vigueur : le script ne les connaît pas.
"""
import argparse
from decimal import ROUND_HALF_UP, Decimal as D


def arrondi(x):
    return x.quantize(D("0.01"), ROUND_HALF_UP)


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("--quantite", type=int, required=True)
p.add_argument("--tarif", type=D, required=True, help="tarif revendeur HT")
p.add_argument("--remise", type=D, required=True, help="remise du palier, en %%")
p.add_argument("--public", type=D, required=True, help="prix public conseillé TTC")
p.add_argument("--tva", type=D, default=D(19))
a = p.parse_args()
if a.quantite <= 0 or not 0 <= a.remise < 100:
    p.error("quantité ou remise invalide")

net = arrondi(a.tarif * (100 - a.remise) / 100)
public_ht = arrondi(a.public / (1 + a.tva / 100))
marge = public_ht - net
for nom, val in [("Prix net HT", f"{net} TND"), ("Total HT", f"{net * a.quantite} TND"),
                 ("Prix public HT", f"{public_ht} TND"), ("Marge par flacon", f"{marge} TND"),
                 ("Taux de marque", f"{(marge / public_ht * 100).quantize(D('0.1'), ROUND_HALF_UP)} % (du prix de vente HT)"),
                 ("Taux de marge", f"{(marge / net * 100).quantize(D('0.1'), ROUND_HALF_UP)} % (du prix d'achat HT)")]:
    print(f"{nom:<17}: {val}".replace(".", ","))
