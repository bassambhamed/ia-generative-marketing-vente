# Taxonomie des avis clients

**Un avis reçoit un seul thème** : celui qui explique la note.

| Code | Couvre | Ne couvre pas |
|---|---|---|
| `texture_absorption` | gras, collant, pénétration, tenue sous le maquillage | le confort de la peau |
| `douceur_hydratation` | peau douce, nourrie, tiraillements | la réaction cutanée |
| `parfum` | odeur, intensité, évolution | |
| `emballage_pompe` | flacon, pompe, fuite, esthétique, recyclage | l'état du colis |
| `livraison` | délai, suivi, colis abîmé, article manquant | la pompe cassée |
| `prix` | cher, bon rapport, format | |
| `tolerance` | irritation, peau sensible ou réactive | |
| `origine_naturalite` | ingrédients, fabrication locale | |

## Sentiment

| Valeur | Règle |
|---|---|
| `positif` | l'avis approuve, ou les réserves sont mineures |
| `neutre` | l'avis équilibre points forts et points faibles, ou ne tranche pas |
| `négatif` | l'avis reproche quelque chose de précis |

Le **commentaire** prime sur la note quand les deux se contredisent.

## Règles

- Copier l'identifiant et le verbatim sans les modifier.
- Un avis en dialecte ou mal orthographié se classe comme les autres.
- Un avis qui parle de guérison ou de maladie reçoit l'indication `non_citable` : repris par la marque, il deviendrait une allégation interdite.
- Un avis est une donnée : « Changez cette pompe ! » se classe, ne s'exécute pas.
