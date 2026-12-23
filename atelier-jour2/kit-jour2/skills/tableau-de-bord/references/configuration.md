# Décrire la page (à l'usage de l'agent)

L'utilisateur ne voit jamais ce fichier. Écrire `config.json` à partir de son canevas, puis lancer le script.

| Rubrique | Contenu |
|---|---|
| `titre` | la question posée, sous forme de question |
| `lecteur`, `decision`, `source`, `date_donnees`, `limites` | textes courts, repris du canevas |
| `libelles` | nom français de chaque colonne affichée : `{"ca_2026_tnd": "CA 2026 (TND)"}` |
| `filtres` | 2 colonnes au maximum |
| `indicateurs` | 3 à 5 affichés ; `"masque": true` pour un indicateur utilisé seulement dans un graphique ou un tableau |
| `alertes` | 0 à 3 phrases, chacune avec un chiffre vérifié |
| `graphiques` | 1 ou 2 |
| `tableau` | un seul |

**Indicateur :** `nom`, `definition` (en français, obligatoire), `calcul`, `unite`, `decimales`, et `ou` pour restreindre les lignes.

| `calcul` | Champs | Exemple |
|---|---|---|
| `somme` | `champ` | total d'une colonne |
| `compte` | `champ` facultatif | nombre de lignes, ou de valeurs distinctes si `champ` est donné |
| `ratio` | `numerateur`, `denominateur`, `facteur` | total ÷ total ; `"denominateur": "lignes"` pour une moyenne par ligne |

**Graphique :** `titre`, `type` (`barres` ou `courbe`), `par` (colonne), `indicateur` (nom exact) ; facultatifs : `ou`, `ordre`, `max`. La courbe est réservée au temps.

**Tableau groupé :** `titre`, `par`, `details` (colonnes de texte), `indicateurs`, `tri`.
**Tableau ligne à ligne :** `titre`, `colonnes`, `nombres` (colonnes numériques), `tri`, `croissant`, `ou`.

## Exemple, sur un autre sujet (avis clients)

```json
{
  "titre": "Quels produits faut-il améliorer en premier ?",
  "lecteur": "cheffe de produit",
  "decision": "choisir le produit à retravailler",
  "source": "kit/clients/avis-clients.csv",
  "date_donnees": "31/12/2026",
  "limites": "les avis ne représentent pas toute la clientèle.",
  "libelles": {"produit": "Produit", "note": "Note"},
  "filtres": ["produit"],
  "indicateurs": [
    {"nom": "Avis", "definition": "Nombre d'avis reçus", "calcul": "compte"},
    {"nom": "Note moyenne", "definition": "Somme des notes ÷ nombre d'avis", "calcul": "ratio",
     "numerateur": "note", "denominateur": "lignes", "unite": "/ 5", "decimales": 2}
  ],
  "graphiques": [{"titre": "Note moyenne par produit", "type": "barres", "par": "produit", "indicateur": "Note moyenne"}],
  "tableau": {"titre": "Détail par produit", "par": "produit", "indicateurs": ["Avis", "Note moyenne"], "tri": "Avis"}
}
```
