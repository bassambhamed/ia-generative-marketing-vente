# Lab 4 — Un tableau de bord fiable en 45 minutes

**Durée :** 45 min, en binôme. **Outil :** Antigravity. **Aucun code :** vous décrivez, l'agent réalise, vous vérifiez.
**Prérequis :** les quatre skills du jour 2 installés (Lab 3, étape 6). `fiche-autorisations.md` à portée de main.

## Choisissez votre parcours

| | **M — Campagnes** | **V — Ventes** |
|---|---|---|
| **Situation** | Lundi, le comité répartit le budget publicitaire du trimestre | Lundi, la direction commerciale choisit les comptes à relancer |
| **Fichier** | `kit/campagnes/resultats-T3.csv` : 8 campagnes, 3 mois | `kit/ventes/comptes-clients.csv` : 60 comptes |
| **3 indicateurs obligatoires** | dépenses, CTR, ROAS | clients actifs, chiffre d'affaires 2026, réassorts à relancer |
| **2 au choix, au maximum** | CPA, conversions, clics… | CA moyen par client actif, devis sans décision… |
| **Filtres possibles** | plateforme, objectif | pays, type de point de vente |

---

## Étape 1 — La question (5 min)

Complétez, sans ordinateur :

> **[Qui ?]** lira cette page **[quand ?]** pour décider **[quoi ?]**.

« Voir les données » n'est pas une décision.

## Étape 2 — Le cadrage (10 min)

Remplissez la section 3 de `kit-jour2/canevas.md` : les 3 indicateurs obligatoires de votre parcours, plus 2 au choix si vous en avez besoin. Chacun avec **sa définition**.

- [ ] Pour un taux : je sais ce que l'on divise, et par quoi.
- [ ] Pour une moyenne : je sais **qui** est compté.
- [ ] Je ne compare que des éléments comparables.
- [ ] Je sais quelles colonnes sont **inutiles** à la décision. V : les commentaires du CRM en font-ils partie ?

## Étape 3 — La réalisation (12 min)

Nouvelle conversation. Adaptez les parties entre crochets :

```xml
/plan
<role>Tu es analyste marketing et commercial. Tu présentes des chiffres exacts à des décideurs pressés.</role>
<contexte>Je ne code pas. Ce tableau de bord sera lu par [lecteur] pour décider [décision].</contexte>
<instruction>Réalise un tableau de bord d'une page à partir de [fichier], avec le skill tableau-de-bord.</instruction>
<exigences>
- Mes indicateurs et leurs définitions sont dans mon canevas. N'en ajoute aucun sans me le proposer.
- Les calculs passent par le script du skill, jamais de tête.
- Ne mets dans la page que les colonnes utiles à la décision.
- Présente ton plan en français simple ; explique chaque autorisation en une phrase.
</exigences>
<format_sortie>Une page HTML dans outputs/tableaux-de-bord/, puis 3 constats chiffrés et une limite.</format_sortie>
<donnees_entree>[fichier]
kit-jour2/canevas.md, section 3</donnees_entree>
```

Lisez le plan : vos définitions y sont-elles ? **Commentez**, puis validez. Ouvrez la page d'un **double-clic**.

## Étape 4 — La vérification (13 min)

**1. Les chiffres (3 min).** Le formateur donne 3 chiffres de contrôle, un par indicateur obligatoire. Les retrouvez-vous ? Un écart : « Comment as-tu calculé [indicateur] ? Donne le numérateur et le dénominateur. »

**2. Les données (3 min).** Demandez : « Y a-t-il des valeurs manquantes, des lignes en double ou des divisions par zéro ? Qu'est-ce que cela change à mes indicateurs ? »
V : des dates de dernière commande manquent. Est-ce une erreur de saisie, ou est-ce normal ?

**3. Le piège (4 min).** Un seul suffit ; le second est pour les binômes rapides.

| | M | V |
|---|---|---|
| **Premier** | Demandez la **moyenne des CTR** des 8 campagnes. Pourquoi diffère-t-elle autant du CTR affiché ? | Demandez le **chiffre d'affaires moyen sur les 60 comptes**. Pourquoi est-il si bas ? |
| **Second** | Peut-on arrêter la campagne au plus mauvais ROAS ? Quel est son objectif ? | Le premier compte de la liste est-il le plus urgent à relancer ? |

**4. Ce que contient la page (3 min).** Une page HTML transporte ses données : la personne qui la reçoit peut lire **toutes** les colonnes qu'elle contient, même celles qui ne s'affichent pas. Demandez :

```text
Quelles colonnes du fichier sont contenues dans la page ? Lesquelles ne servent pas à la décision ?
Retire-les, puis confirme-moi la liste finale.
```

- [ ] Aucun commentaire libre, aucun nom de personne.

## Étape 5 — La décision (5 min)

1. Demandez **une** amélioration, en français : « Mets la date de dernière commande en deuxième colonne. »
2. Écrivez votre décision en une phrase, puis sa limite : « Cette page ne dit pas… »

---

## Livrables

- [ ] Canevas rempli
- [ ] Une page HTML qui s'ouvre d'un double-clic
- [ ] Une décision et sa limite

## Critères de réussite

- Les 3 chiffres de contrôle sont exacts.
- Vous savez dire quelles colonnes la page contient, et pourquoi.
- Vous savez expliquer le piège à un collègue.
- Un binôme voisin comprend la page en 30 secondes.

## Pièges fréquents

| Piège | Remède |
|---|---|
| « Fais-moi un beau dashboard » | Une décision d'abord |
| Dix indicateurs | Cinq au maximum : que change celui-ci à la décision ? |
| Croire un chiffre parce qu'il est bien présenté | Le retrouver autrement |
| Envoyer la page sans savoir ce qu'elle contient | Demander la liste des colonnes avant chaque partage |
