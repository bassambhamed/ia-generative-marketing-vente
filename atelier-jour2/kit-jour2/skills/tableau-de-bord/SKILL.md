---
name: tableau-de-bord
description: Réalise un tableau de bord HTML d'une page, avec filtres et chiffres de contrôle, à partir d'un export CSV (campagnes, CRM, ventes). À utiliser pour « fais-moi un tableau de bord », « un dashboard des campagnes », « visualise le pipeline », « une page pour suivre mes comptes », et pour toute modification d'un tableau de bord existant. Ne pas utiliser pour une simple question chiffrée ni pour un compte-rendu rédigé.
---

# Tableau de bord

L'utilisateur ne code pas : ne lui montrer ni code, ni configuration, ni message d'erreur brut.

## Procédure
1. Vérifier que l'on connaît le lecteur, la décision, 3 à 5 indicateurs avec leur définition. Demander ce qui manque, en une seule fois.
2. Lire l'en-tête et quelques lignes de l'export. Signaler les colonnes vides ou ambiguës.
3. Présenter le plan en français : la question, les indicateurs et leur définition, les filtres, les graphiques, le tableau.
4. Lire `references/configuration.md`, puis écrire `outputs/tableaux-de-bord/<sujet>-config.json`.
5. Construire la page avec le script :
   `python3 .agents/skills/tableau-de-bord/scripts/construire.py --donnees <export.csv> --config <config.json> --modele kit-jour2/modeles/tableau-de-bord.html --sortie outputs/tableaux-de-bord/AAAA-MM-JJ_<sujet>.html`
   En cas d'erreur, corriger la configuration et relancer.
6. Donner les chiffres de contrôle et l'état des données affichés par le script (valeurs manquantes, doublons, divisions par zéro), 3 constats et une limite.
7. Donner la liste des colonnes contenues dans la page et demander si l'une d'elles doit être retirée avant le partage.

## Règles
- Aucun calcul de tête : les chiffres viennent du script ou de la page.
- Un ratio se calcule sur les totaux : la moyenne des CTR donnerait trop de poids aux petites campagnes.
- Ne comparer que ce qui est comparable (même objectif, même type de compte) et le dire dans la définition.
- Un indicateur demandé mais trompeur est réalisé, avec un avertissement clair dans la réponse et dans `alertes`.
- N'afficher que les colonnes utiles à la décision : tout ce que contient la page peut être lu par la personne qui la reçoit. Pas de commentaire libre ni de nom de personne sans demande explicite.
- Une évolution est un constat ; sa cause est une hypothèse.
- Modifier la configuration, jamais les données ni le modèle.

## Checklist
- [ ] 5 indicateurs et 2 filtres au maximum, une définition sous chaque indicateur
- [ ] Source, date des données et limites renseignées
- [ ] Chiffres de contrôle, état des données et colonnes contenues donnés à l'utilisateur

## Format de sortie
Une page `outputs/tableaux-de-bord/AAAA-MM-JJ_<sujet>.html`, qui s'ouvre d'un double-clic, puis un message de 8 lignes au maximum.
