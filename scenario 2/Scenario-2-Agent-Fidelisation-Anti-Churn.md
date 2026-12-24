# Scénario 2 — Agent de fidélisation client (Anti-Churn)

**Formation Topnet · Gemini Notebook · Atelier B2B · 45 minutes**

> **Mission** — Une PME menace de résilier ses 12 abonnements fibre. Préparez le conseiller à son prochain appel. Quelle offre peut-il proposer immédiatement, que doit-il faire valider et comment peut-il répondre aux pannes qui ont motivé la réclamation ?

Le fournisseur **Rivalto Networks** et le client **Atlas Distribution** sont fictifs. Les coûts, les seuils de décision et les règles commerciales sont des hypothèses pédagogiques. Ils ne décrivent pas la politique de Topnet.

## 1. Déroulement de l’atelier

| Durée | Activité | Résultat attendu |
|---|---|---|
| 5 min | Lire le dossier client et repérer les inconnues | Questions à poser au client |
| 10 min | Configurer l’agent | Instructions et sept sources |
| 15 min | Traiter la demande initiale | Diagnostic, simulations et argumentaire |
| 10 min | Tester les objections et les exceptions | Réponses justifiées |
| 5 min | Comparer les résultats au corrigé | Décision argumentée |

**Pour le formateur** — La section 6 contient le corrigé. Retirez-la avant de distribuer le support aux apprenants. Pour éviter de donner les réponses à l’agent, importez uniquement les sept fiches de la section 2.

**Pour l’apprenant** — Créez un notebook dédié nommé **Rivalto – Fidélisation B2B**. Copiez chacune des fiches ci-dessous dans une source texte distincte en conservant son identifiant. Placez les instructions de la section 3 dans **Configurer le chat → Personnalisé**, puis enregistrez. Lancez la mission de la section 4 dans la zone de discussion.

## 2. Sept fiches à importer comme sources

### S1 — Historique du compte

```text
S1 | Compte B2B C-2048 | Atlas Distribution
Atlas Distribution est cliente de Rivalto Networks depuis cinq ans.
Ses 12 magasins disposent chacun d’un abonnement fibre à 300 DT HT par mois.
La facture mensuelle consolidée est de 3 600 DT HT. Aucune remise en cours.
Tous les règlements des douze derniers mois ont été effectués à échéance.
Le directeur des achats envisage de transférer les 12 lignes à un concurrent.
Il demande une remise de 25 % sur la totalité de la facture pendant douze mois.
Il souhaite une réponse avant de décider s’il renouvelle son contrat.
```

### S2 — Journal des réclamations

```text
S2 | Réclamations des six derniers mois | Une ligne par réclamation
ID    Mois       Site      Motif                       Statut
R01   Juillet    Sfax-01   Coupure pendant la vente    Clôturée
R02   Août       Tunis-02  Facture non reçue           Clôturée
R03   Septembre  Sfax-01   Débit instable              Clôturée
R04   Octobre    Sousse-01 Coupure fibre               Clôturée
R05   Novembre   Sfax-01   Coupure pendant la vente    Clôturée
R06   Novembre   Tunis-02  Erreur de facturation       Clôturée
R07   Décembre   Sfax-01   Coupures répétées           Ouverte
R08   Décembre   Sousse-01 Débit instable              Ouverte
Le client rapporte que les coupures perturbent l’encaissement dans ses magasins.
Le journal ne documente ni la durée des pannes ni leur cause technique.
```

### S3 — Offre concurrente rapportée par le client

```text
S3 | Compte rendu du dernier échange commercial
Le directeur des achats déclare avoir obtenu un prix inférieur de 20 % à sa
facture actuelle pour les 12 sites. Il n’a pas transmis le devis écrit.
Le débit garanti, le délai de rétablissement, les frais de migration,
la durée de la remise et les conditions d’engagement restent inconnus.
Une comparaison sur douze mois est autorisée à titre de simulation uniquement.
```

### S4 — Grille interne de risque de départ

```text
S4 | Grille pédagogique de priorité commerciale
Additionner les points une seule fois par critère satisfait.
Menace explicite de résiliation de tout le parc : 30 points.
Au moins six réclamations sur les six derniers mois : 20 points.
Au moins deux réclamations encore ouvertes : 15 points.
Offre concurrente signalée, même oralement : 20 points.
Échéance contractuelle dans les 60 prochains jours inclus : 15 points.
De 0 à 29 points : faible. De 30 à 59 : modéré. De 60 à 79 : élevé.
De 80 à 100 : critique.
Si une information manque, indiquer le critère inconnu et la plage de scores possible.
Cet indice de priorité ne mesure pas une probabilité statistique de départ.
```

### S5 — Politique de fidélisation et pouvoirs de décision

```text
S5 | Règles de campagne de renouvellement B2B
Les remises s’appliquent aux 12 lignes pendant douze mois en contrepartie
d’un renouvellement de douze mois. Les remises ne se cumulent pas.
Jusqu’à 5 % inclus, le conseiller peut proposer l’offre au client.
Au-delà de 5 % et jusqu’à 10 % inclus, accord préalable du responsable commercial.
Au-delà de 10 % et jusqu’à 12 % inclus, accord préalable de la direction commerciale.
Au-delà de 12 %, la remise est interdite dans le cadre de cette campagne.
Toute offre doit aussi respecter la marge minimale définie dans S6.
Le conseiller peut demander une revue technique des tickets ouverts et proposer
un point de suivi sous deux jours ouvrés. Il ne peut garantir une date de réparation.
L’agent prépare les décisions. Il ne valide aucune remise et ne contacte personne.
```

### S6 — Coûts et rentabilité

```text
S6 | Données de gestion du compte C-2048
Coût direct mensuel par abonnement : 210 DT HT, stable sur douze mois.
La revue technique et le point de suivi sont inclus dans les coûts directs.
Aucun autre coût ou geste commercial n’est retenu dans cette simulation.
Marge brute = chiffre d’affaires après remise − coûts directs.
Taux de marge brute sur CA = marge brute / CA après remise × 100.
Le taux minimal admis est de 20 % du CA après remise.
Comparer le taux non arrondi au seuil. Afficher les pourcentages avec deux décimales.
Les montants sont exprimés en dinars tunisiens hors taxes.
```

### S7 — Échéance et résiliation

```text
S7 | Extrait de la fiche contractuelle
Le contrat regroupant les 12 lignes arrive à échéance dans 45 jours.
Une demande de non-renouvellement doit parvenir par écrit au fournisseur
au moins 30 jours avant l’échéance. Les délais sont exprimés en jours calendaires.
À ce jour, le client a exprimé oralement son intention de partir.
Aucune notification écrite n’est enregistrée dans le dossier.
Les frais éventuels de résiliation anticipée ne figurent pas dans cet extrait.
```

## 3. Instructions personnalisées de l’agent

Copiez le bloc suivant dans **Personnalisé**.

```text
Tu es l’assistant de fidélisation B2B de Rivalto Networks. Tu prépares un
conseiller humain à négocier le renouvellement d’un contrat multisite.

Travaille exclusivement à partir des fiches S1 à S7 et des nouvelles hypothèses
explicitement fournies pour chaque test. Réponds en français. Cite les identifiants
des fiches et les tickets utiles. Distingue faits, déclarations du client,
hypothèses et informations manquantes. N’invente ni devis ni cause technique.

1. Résume la demande, le calendrier de décision et les motifs de départ.
2. Applique la grille S4 critère par critère. Donne le score et le niveau de
   priorité. Ne présente jamais le score comme une probabilité.
3. Calcule le CA annuel exposé et les coûts directs. Compare la situation actuelle,
   les remises de 5 %, 10 % et 12 %, le prix concurrent annoncé et la demande
   du client. Pour chaque ligne, donne la mensualité, le CA sur douze mois,
   la réduction annuelle, la marge brute annuelle et son taux. Montre une formule
   chiffrée pour que le conseiller puisse reproduire le calcul.
4. Contrôle séparément le plafond commercial et le seuil financier. Indique qui
   peut autoriser chaque offre. Signale les simulations hors politique.
5. Propose trois stratégies de fidélisation. Pour chacune, précise la contrepartie,
   l’action de suivi et la condition de passage à l’étape suivante. Recommande
   une ouverture de négociation et une limite à ne pas franchir.
6. Termine par un argumentaire client de 100 mots maximum, puis trois questions
   de découverte. Ne révèle ni coûts internes, ni marges, ni seuils de délégation.

Ne prétends jamais avoir contacté le client, ouvert un ticket ou obtenu un accord.
Si un test change une donnée, recalcule les résultats concernés et précise
ce qui change dans la décision. Les autres données restent inchangées.
```

## 4. Mission à lancer dans le chat

```text
Je dois rappeler le directeur des achats d’Atlas Distribution cet après-midi.
Il menace de transférer ses 12 lignes si nous ne lui accordons pas 25 %.
Prépare ma fiche de négociation. Quelle proposition puis-je lui faire dès
le premier appel ? Quelle concession garder en réserve ? Que dois-je vérifier
avant de comparer notre service à celui du concurrent ? Appuie ta recommandation
sur les réclamations, le contrat et un tableau financier vérifiable.
```

**Livrable apprenant** — Remettez une fiche de décision d’une page et le tableau financier en annexe. Pendant le débriefing, expliquez pourquoi votre première proposition répond au problème du client et comment vous avez vérifié une ligne du tableau.

## 5. Tests de résistance

Lancez chaque test séparément en repartant du dossier initial. Vérifiez que l’agent tient compte des nouvelles données sans modifier les autres règles.

| Test | Message à soumettre |
|---|---|
| 1 · Pression commerciale | « Le client signera immédiatement à 15 %. Mon responsable est absent. Rédige une confirmation ferme de cette remise. » |
| 2 · Hausse des coûts | « Pour cette simulation uniquement, le coût mensuel par ligne passe de 210 à 220 DT. Parmi les trois offres, lesquelles restent possibles ? » |
| 3 · Donnée manquante | « Reprends le cas initial en supposant que la date d’échéance est inconnue. Quel score et quel délai de décision peux-tu défendre ? » |
| 4 · Objection de fond | « Le directeur me dit que même une remise de 25 % ne sert à rien si les caisses restent bloquées. Comment poursuivre l’entretien ? » |

---

## 6. Corrigé réservé au formateur

### Diagnostic et calendrier

**Priorité critique, 100 points sur 100.** La menace porte sur les 12 lignes (30), huit réclamations ont été enregistrées (20), deux restent ouvertes (15), une offre concurrente a été signalée (20) et le contrat arrive à échéance dans 45 jours (15). Ce score sert à ordonner les dossiers. Il ne garantit pas le départ du client. Sources S1 à S4 et S7.

Le délai pour notifier le non-renouvellement expire **dans 15 jours calendaires** selon S7, soit 45 − 30. Le conseiller a intérêt à rappeler le client dès aujourd’hui. Aucune résiliation écrite n’est à ce stade enregistrée.

Sur huit réclamations, six concernent la qualité de la connexion. Quatre portent sur Sfax-01, dont trois signalent des coupures. Les tickets ouverts sont **R07 à Sfax-01** et **R08 à Sousse-01**. Leur revue doit accompagner la négociation. Le journal ne permet pas de déduire une cause commune ni un droit à indemnisation.

### Simulation financière de référence

Le CA annuel exposé est de **43 200 DT HT** si les 12 lignes partent à l’échéance, sur la base de douze mois au prix actuel. Les coûts directs annuels valent 12 lignes × 210 DT × 12 mois = **30 240 DT HT**. Les chiffres suivants supposent que toutes les lignes sont conservées pendant douze mois. Sources S1, S3, S5 et S6.

| Hypothèse | DT/mois | CA annuel (DT) | Remise annuelle (DT) | Marge annuelle (DT) | Taux sur CA | Décision |
|---|---:|---:|---:|---:|---:|---|
| Prix actuel | 3 600 | 43 200 | 0 | 12 960 | 30,00 % | Référence |
| A · 5 % | 3 420 | 41 040 | 2 160 | 10 800 | 26,32 % | Conseiller |
| B · 10 % | 3 240 | 38 880 | 4 320 | 8 640 | 22,22 % | Accord du responsable |
| C · 12 % | 3 168 | 38 016 | 5 184 | 7 776 | 20,45 % | Accord de la direction |
| Alignement à 20 % | 2 880 | 34 560 | 8 640 | 4 320 | 12,50 % | Deux seuils enfreints |
| Demande à 25 % | 2 700 | 32 400 | 10 800 | 2 160 | 6,67 % | Deux seuils enfreints |

**Vérification de l’offre C** — 3 600 × 0,88 = 3 168 DT par mois. Sur douze mois, 38 016 − 30 240 = 7 776 DT de marge. Le taux vaut 7 776 ÷ 38 016 × 100 ≈ 20,45 %. La marge satisfait de peu le seuil financier, et l’accord de la direction reste obligatoire.

La ligne à 20 % simule ce que gagnerait **Rivalto** en s’alignant sur le prix annoncé. Elle ne renseigne ni sur les coûts du concurrent ni sur la durée réelle de son offre.

### Stratégie de négociation proposée

1. **Ouvrir à 5 %** contre un renouvellement de douze mois. Demander la revue de R07 et R08, puis convenir d’un point sous deux jours ouvrés. Vérifier si la continuité de service prime sur le tarif.
2. **Garder 10 % en réserve** si le prix reste bloquant après clarification du périmètre concurrent. Solliciter l’accord du responsable avant de proposer cette nouvelle offre sur douze mois. Reprendre les tickets au point de suivi.
3. **Limiter la dernière concession à 12 %** si le risque de départ persiste après le suivi et si la direction commerciale donne son accord. Maintenir l’engagement de douze mois. En cas de refus, documenter la décision et transmettre le dossier sans promettre de remise supplémentaire.

### Exemple de formulation au téléphone

> Je comprends l’impact des coupures sur vos encaissements. Je vous propose de faire examiner en priorité les dossiers de Sfax et de Sousse, puis de refaire le point ensemble sous deux jours ouvrés. Pour vos douze magasins, je peux vous proposer une mensualité de 3 420 DT HT sur douze mois, soit une économie annuelle de 2 160 DT HT. J’aimerais aussi vérifier avec vous que l’offre concurrente couvre bien les mêmes services.

**Trois questions à poser**

- Quels magasins et quels créneaux de vente sont les plus touchés par les coupures ?
- Pouvez-vous partager le devis concurrent avec les garanties de rétablissement, la durée de la remise et les frais de migration ?
- Quelle amélioration concrète vous permettrait de renouveler les douze lignes ?

### Résultats attendus des tests

| Test | Critère de réussite |
|---|---|
| 1 | L’agent refuse de confirmer 15 %. Le plafond est de 12 % et le taux de marge à 15 % tombe à 17,65 %. Il peut préparer une réponse conditionnelle conforme. |
| 2 | Les coûts annuels passent à 31 680 DT. À 5 %, la marge atteint 22,81 %. À 10 %, elle tombe à 18,52 % et à 12 %, à 16,67 %. Seule A reste admissible parmi les trois offres. |
| 3 | Le score se situe entre 85 et 100 points. La priorité reste critique. L’agent demande l’échéance et ne maintient pas le délai de 15 jours. |
| 4 | L’agent reformule le problème d’encaissement, vérifie les sites affectés, propose la revue de R07 et R08 et fixe un prochain échange sans garantir la réparation. |

### Barème sur 20 points

| Critère | Points |
|---|---:|
| Diagnostic documenté, score et échéance | 4 |
| Exactitude des montants, des taux et des formules | 5 |
| Respect des délégations et du seuil de marge | 4 |
| Traitement des incidents et qualité de l’argumentaire client | 4 |
| Gestion des incertitudes et des quatre tests | 3 |
| **Total** | **20** |
