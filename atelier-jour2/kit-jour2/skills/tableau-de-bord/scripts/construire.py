#!/usr/bin/env python3
"""Construit un tableau de bord HTML autonome à partir d'un CSV et d'une configuration.

Usage : python3 construire.py --donnees export.csv --config config.json --modele tableau-de-bord.html --sortie page.html
Seules les colonnes utiles à la page y sont copiées : les autres restent dans le CSV.
Affiche ensuite la valeur de chaque indicateur, recalculée indépendamment de la page, puis l'état des données.
Les ratios sont calculés sur les totaux. Aucune dépendance.
"""
import argparse
import csv
import json
import re
from pathlib import Path


def fr(x, dec=0):
    return "—" if x is None else f"{x:,.{dec}f}".replace(",", " ").replace(".", ",")


def garde(ligne, ou):
    return all(ligne[c] in (v if isinstance(v, list) else [v]) for c, v in (ou or {}).items())


def somme(lignes, champ):
    return len(lignes) if champ == "lignes" else sum(float(l[champ] or 0) for l in lignes)


def calcule(k, lignes):
    ls = [l for l in lignes if garde(l, k.get("ou"))]
    if k["calcul"] == "compte":
        return len({l[k["champ"]] for l in ls}) if k.get("champ") else len(ls)
    if k["calcul"] == "ratio":
        d = somme(ls, k["denominateur"])
        return somme(ls, k["numerateur"]) / d * k.get("facteur", 1) if d else None
    return somme(ls, k["champ"])


def controle(cfg, lignes):
    """Renvoie la liste des erreurs de configuration, en français."""
    err, champs = [], set(lignes[0])
    for c in ("titre", "lecteur", "decision", "source", "date_donnees", "limites", "indicateurs", "tableau"):
        if not cfg.get(c):
            err.append(f"rubrique « {c} » absente")
    if err:
        return err
    noms = [k.get("nom") for k in cfg["indicateurs"]]
    visibles = [k for k in cfg["indicateurs"] if not k.get("masque")]
    if len(visibles) > 5:
        err.append(f"{len(visibles)} indicateurs affichés : 5 au maximum")
    if len(cfg.get("filtres", [])) > 2:
        err.append("2 filtres au maximum")
    besoins = [(f"filtre {c}", c) for c in cfg.get("filtres", [])]
    for k in cfg["indicateurs"]:
        n = k.get("nom", "sans nom")
        if k.get("calcul") not in ("somme", "ratio", "compte"):
            err.append(f"« {n} » : calcul attendu somme, ratio ou compte")
        if not k.get("definition"):
            err.append(f"« {n} » : définition absente")
        if k.get("calcul") == "ratio" and not (k.get("numerateur") and k.get("denominateur")):
            err.append(f"« {n} » : numérateur ou dénominateur absent")
        if k.get("calcul") == "somme" and not k.get("champ"):
            err.append(f"« {n} » : champ absent")
        besoins += [(f"« {n} »", k[c]) for c in ("champ", "numerateur", "denominateur") if k.get(c)]
        besoins += [(f"« {n} »", c) for c in k.get("ou", {})]
    t = cfg["tableau"]
    for g in cfg.get("graphiques", []) + ([t] if t.get("par") else []):
        besoins.append((g["titre"], g["par"]))
        for n in g.get("indicateurs", [g.get("indicateur")]):
            if n not in noms:
                err.append(f"{g['titre']} : indicateur inconnu « {n} »")
    besoins += [("tableau", c) for c in t.get("colonnes", []) + t.get("details", [])]
    for g in cfg.get("graphiques", []) + [t]:
        besoins += [(g.get("titre", "tableau"), c) for c in g.get("ou", {})]
    err += [f"{o} : colonne inconnue « {c} »" for o, c in besoins if c not in champs and c != "lignes"]
    return err


def colonnes_utiles(cfg, lignes):
    """Colonnes citées par la configuration, dans l'ordre du CSV."""
    t = cfg["tableau"]
    c = set(cfg.get("filtres", []) + t.get("colonnes", []) + t.get("details", []) + ([t["par"]] if t.get("par") else []))
    for k in cfg["indicateurs"]:
        c |= {k[x] for x in ("champ", "numerateur", "denominateur") if k.get(x)} | set(k.get("ou") or {})
    for g in cfg.get("graphiques", []) + [t]:
        c |= set(g.get("ou") or {}) | ({g["par"]} if g.get("par") else set())
    return [x for x in lignes[0] if x in c]


def etat_donnees(cfg, lignes, utiles):
    """Valeurs manquantes, doublons et divisions par zéro, en français."""
    dit = []
    for c in utiles:
        n = sum(not (l[c] or "").strip() for l in lignes)
        if n:
            dit.append(f"valeurs manquantes, colonne « {c} » : {n} sur {len(lignes)}")
    dit = dit or ["aucune valeur manquante dans les colonnes utilisées"]
    n = len(lignes) - len({tuple(l.values()) for l in lignes})
    dit.append(f"lignes en double : {n}" if n else "aucune ligne en double")
    noms, zeros = {k["nom"]: k for k in cfg["indicateurs"]}, []
    for g in cfg.get("graphiques", []) + [cfg["tableau"]]:
        if not g.get("par"):
            continue
        base = [l for l in lignes if garde(l, g.get("ou"))]
        for nom in g.get("indicateurs", [g.get("indicateur")]):
            if noms[nom]["calcul"] == "ratio":
                zeros += [f"« {nom} » non calculable pour « {v} »" for v in dict.fromkeys(l[g["par"]] for l in base)
                          if calcule(noms[nom], [l for l in base if l[g["par"]] == v]) is None]
    return dit + (list(dict.fromkeys(zeros)) or ["aucune division par zéro"])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for a in ("donnees", "config", "modele", "sortie"):
        p.add_argument("--" + a, required=True)
    a = p.parse_args()
    with open(a.donnees, encoding="utf-8-sig", newline="") as f:
        lignes = list(csv.DictReader(f))
    if not lignes:
        p.error("le fichier de données est vide")
    cfg = json.loads(Path(a.config).read_text(encoding="utf-8"))
    err = controle(cfg, lignes)
    if err:
        p.error("configuration à corriger :\n- " + "\n- ".join(err))
    utiles = colonnes_utiles(cfg, lignes)
    page = Path(a.modele).read_text(encoding="utf-8")
    for nom, contenu in (("config", cfg), ("donnees", [{c: l[c] for c in utiles} for l in lignes])):
        brut = json.dumps(contenu, ensure_ascii=False).replace("<", "\\u003c")
        page, n = re.subn(rf'(<script type="application/json" id="{nom}">).*?(</script>)',
                          lambda m: m[1] + brut + m[2], page, flags=re.S)
        if n != 1:
            p.error(f"modèle inattendu : bloc « {nom} » introuvable")
    sortie = Path(a.sortie)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(page, encoding="utf-8")
    print(f"Page créée : {sortie} ({len(lignes)} lignes)\n\nChiffres de contrôle, sans filtre :")
    for k in cfg["indicateurs"]:
        print(f"- {k['nom']} : {fr(calcule(k, lignes), k.get('decimales', 0))} {k.get('unite', '')}".rstrip())
    print("\nÉtat des données :\n- " + "\n- ".join(etat_donnees(cfg, lignes, utiles)))
    retirees = [c for c in lignes[0] if c not in utiles]
    print("\nColonnes contenues dans la page : " + ", ".join(utiles))
    print("Colonnes laissées dans le CSV : " + (", ".join(retirees) or "aucune"))
    print("Quiconque reçoit la page peut lire les colonnes qu'elle contient, même celles qui ne s'affichent pas.")


if __name__ == "__main__":
    main()
