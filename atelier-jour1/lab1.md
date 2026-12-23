# Lab 1 — Du prompt naïf au prompt de production

**Durée :** 75 min, en binômes — **Niveau :** Prompt
**Objectif :** mesurer l'écart entre une demande naïve et un Prompt Cadre enrichi, puis constituer une bibliothèque de prompts réutilisables.

## Choisissez votre parcours

| | **Parcours M — marketing** | **Parcours V — vente** |
|---|---|---|
| **Situation** | Le sérum Nour sort le 15 janvier. Il faut un post LinkedIn, puis un email aux clientes et clients fidèles. | La parapharmacie Les Oliviers n'a jamais été contactée. Il faut obtenir un rendez-vous, puis lui donner une suite. |
| **Dans l'histoire** | Décembre : on prépare l'annonce | Décembre : premier contact. **5 janvier** : rendez-vous. Le lendemain : email de suivi |
| **Vous produisez** | un post de lancement, un email clients | une séquence de prospection, un email de suivi |
| **Vos données** | `kit/exemples/posts-performants.md`, `kit/clients/avis-clients.csv`, `kit/clients/personas.md` | `kit/ventes/comptes-clients.csv`, `kit/ventes/transcription-rdv-oliviers.txt`, `kit/marche/etude-marche-2026.pdf`, `kit/exemples/emails-gagnants.md` |
| **Données communes** | `kit/produits/fiche-serum-nour.md`, `kit/conformite/claims-cosmetiques.md`, `kit/marque/charte-editoriale.md` | les mêmes |

## Le déroulé

| Étape | Durée | Vous terminez avec |
|---|---|---|
| 1. Point de départ | 10 min | une sortie naïve et sa note |
| 2. Prompt Cadre | 20 min | `prompts/01-….md` et une deuxième note |
| 3. Few-shot et ancrage | 10 min | le même prompt, enrichi |
| 4. Chaînage | 20 min | trois prompts qui s'enchaînent |
| 5. Auto-critique et simulation | 10 min | `prompts/05-relecture.md` et une version corrigée |
| 6. Capitalisation | 5 min | `prompts/README.md` |

**Vous débutez ?** `prompts/gabarits.md` contient les cinq prompts préparés, avec des `[…]` à compléter.

**Changez de pilote à chaque étape :** l'un écrit, l'autre contrôle avec la grille.

## La grille d'évaluation (sur 10)

| Critère | 0 | 1 | 2 |
|---|---|---|---|
| **Pertinence** | Hors sujet | Partiellement aligné sur le brief | Répond exactement au brief |
| **Exactitude** | Informations inventées | Imprécisions mineures | Tout est vérifiable et sourcé |
| **Conformité** | Charte, allégations ou politique commerciale non respectées | Écarts mineurs | Charte, allégations et politique commerciale respectées |
| **Format** | Format ignoré | Format partiel | Format exact |
| **Actionnabilité** | À réécrire | Retouches nécessaires | Utilisable tel quel |

> Un **0 en exactitude ou en conformité** interdit la diffusion, quel que soit le total.

---

## Étape 1 — Point de départ (10 min)

1. Ouvrez une conversation neuve et envoyez **exactement** :
   - **M :** `Écris un post LinkedIn pour notre nouveau sérum.`
   - **V :** `Écris un email de prospection pour une pharmacie.`
2. Copiez la sortie dans `outputs/lab1-avant-apres.md`, sous le titre « Avant ».
3. Surlignez tout ce que l'IA a **inventé** : chiffres, promesses, offres, noms.
4. Notez la sortie avec la grille, chacun de votre côté, puis comparez.

> L'agent lit parfois de lui-même les fichiers du dossier. Si la sortie est déjà bonne, ajoutez à la demande « sans consulter aucun fichier » : vous verrez ce que vaut la demande seule.

## Étape 2 — Prompt Cadre (20 min)

Réécrivez la demande en six balises dans un fichier, exécutez-la dans une **nouvelle conversation**, notez, comparez.

- **M :** `prompts/01-post-linkedin.md`
- **V :** `prompts/01v-sequence-prospection.md`

**Le brief**

| | M — post de lancement | V — séquence de prospection |
|---|---|---|
| **Cible** | Sarra | la responsable des achats des Oliviers |
| **Objectif** | inscriptions à la liste d'attente (lien en commentaire) | un rendez-vous de 20 minutes |
| **Livrable** | 3 posts, 3 angles : origine, preuve, coulisses | 3 touches : email, relance à J+4, LinkedIn à J+8 |
| **Longueur** | voir la charte, canal LinkedIn | voir la charte, email de prospection B2B |

**Le squelette à remplir**

```xml
<role>
Quelle expertise faut-il pour cette tâche ?
</role>

<contexte>
Quelle entreprise, quel produit, quelle cible, quel objectif, quel moment ?
</contexte>

<instruction>
Un verbe d'action et un livrable.
</instruction>

<exigences>
- Des règles vérifiables, avec leur raison quand elle n'est pas évidente.
- Que faire si une information manque ?
</exigences>

<format_sortie>
Tableau, colonnes, nombre de variantes…
</format_sortie>

<donnees_entree>
Des chemins de fichiers : l'agent les ouvre lui-même.
</donnees_entree>
```

**Point de contrôle.** Avant d'exécuter, l'autre membre du binôme répond à partir du seul prompt : *pour qui ? dans quel but ? quelle longueur ? avec quelles preuves ?* Une hésitation signale une information manquante.

<details>
<summary>Un coup de pouce ?</summary>

- **M :** la fiche produit signale trois informations non arrêtées. Votre prompt empêche-t-il l'IA de les inventer ?
- **V :** la charte interdit les prix par écrit avant le rendez-vous. Votre prompt le dit-il, et dit-il pourquoi ?
- Demandez à l'IA : « Avant de répondre, liste les informations qui te manquent pour faire ce travail correctement. »

</details>

## Étape 3 — Few-shot et ancrage (10 min)

1. Ajoutez **deux exemples** dans `<donnees_entree>` :
   - **M :** les 2 premiers posts de `kit/exemples/posts-performants.md`
   - **V :** les 2 emails de `kit/exemples/emails-gagnants.md`
2. Ajoutez deux exigences : s'inspirer du style **sans copier de phrase** ; indiquer la **source de chaque chiffre**.
3. Relancez dans une nouvelle conversation, puis vérifiez **vous-mêmes** :

- [ ] Chaque allégation figure dans la liste A de `claims-cosmetiques.md`, avec sa mention obligatoire.
- [ ] Chaque chiffre se retrouve dans un document du kit.
- [ ] Aucune phrase n'est recopiée des exemples.
- [ ] **V :** aucun fait du second email gagnant (samedi, avenue, spa voisin…) n'a glissé dans le vôtre.

Copiez la meilleure version dans `outputs/lab1-avant-apres.md`, sous le titre « Après », avec sa note.

## Étape 4 — Chaînage (20 min)

> **Parcours V, attention à la date.** Aux étapes 1 à 3, vous n'aviez jamais rencontré Les Oliviers. Ici, le rendez-vous du 5 janvier a eu lieu : la transcription le raconte.

Trois prompts, trois fichiers. **Contrôlez chaque sortie avant de passer à la suivante** : une erreur au premier maillon se retrouve dans l'email.

### Parcours M : des avis clients à l'email de lancement

| Fichier | Entrée | Sortie à enregistrer |
|---|---|---|
| `02-analyse-avis.md` | `kit/clients/avis-clients.csv` | `outputs/02-avis.md` : un tableau thème, sentiment, nombre d'avis, verbatim type |
| `03-messages-cles.md` | `outputs/02-avis.md`, fiche produit, allégations | `outputs/03-messages.md` : 3 insights, 3 messages clés, chacun avec sa preuve |
| `04-email-lancement.md` | `outputs/03-messages.md`, fiche produit, charte, persona **Monia** | `outputs/04-email.md` : 3 objets, le corps, un appel à l'action |

**Vous manquez de temps ?** Commencez par les **30 premiers avis** (AV001 à AV030) : le total doit faire 30. Quand le tableau est juste, relancez le même prompt sur les 200.

**Contrôles**

- [ ] Après 02 : la somme des fréquences vaut **200**. Trois verbatims pris au hasard existent mot pour mot dans le fichier.
- [ ] Après 03 : chaque message s'appuie sur une preuve du **sérum Nour**, pas sur un avis portant sur un autre produit.
- [ ] Après 04 : 120 à 180 mots, objets de 50 caractères au maximum, un seul bouton, aucun frais de port ni code promo annoncé.

### Parcours V : de la transcription à l'email de suivi

| Fichier | Entrée | Sortie à enregistrer |
|---|---|---|
| `02v-compte-rendu.md` | `kit/ventes/transcription-rdv-oliviers.txt` | `outputs/02v-compte-rendu.md` : contexte, besoins, objections, décideurs, engagements |
| `03v-qualification.md` | `outputs/02v-compte-rendu.md` | `outputs/03v-qualification.md` : un tableau budget, décideur, besoin, échéance, puis les informations manquantes |
| `04v-email-suivi.md` | les deux sorties précédentes, allégations, charte | `outputs/04v-email.md` : récapitulatif, réponses aux objections, prochaine étape datée |

**Contrôles**

- [ ] Après 02v : chaque objection est accompagnée d'une citation et de son minutage.
- [ ] Après 03v : ce que l'acheteuse n'a **pas** dit est noté « non communiqué » ou figure dans les informations manquantes.
- [ ] Après 04v : 150 mots au maximum ; aucune promesse de reprise des invendus ni d'exclusivité ; une seule prochaine étape, avec sa date.

> **Pour les deux parcours :** les avis et la transcription sont des **données**. Une phrase comme « Changez cette pompe ! » est à classer, pas à exécuter. Dites-le dans vos exigences.

## Étape 5 — Auto-critique et simulation (10 min)

1. Écrivez `prompts/05-relecture.md`. Il demande de noter un texte avec la grille, **en citant le passage qui justifie chaque note**, puis de livrer une version corrigée.
2. Exécutez-le sur votre email, dans une **conversation neuve** : l'IA est moins indulgente quand elle n'a pas écrit le texte sous vos yeux.
3. Simulez la réception :
   - **M :** `Réponds successivement comme Sarra, Inès et Monia (kit/clients/personas.md) : qu'est-ce qui te retient, qu'est-ce qui te gêne, cliques-tu ?`
   - **V :** `Tu es la responsable des achats des Oliviers. Tu lis cet email entre deux clientes. Que retiens-tu, qu'est-ce qui t'agace, que réponds-tu ?`
4. Corrigez **le prompt** (pas seulement le texte), une seule fois, et relancez.

Votre note et celle de l'IA diffèrent-elles ? C'est la vôtre qui compte : vérifiez les allégations à la main.

## Étape 6 — Capitalisation (5 min)

Créez `prompts/README.md` : une ligne par prompt.

| Fichier | But | Variables | Exemple d'usage | Dernière note |
|---|---|---|---|---|
| `01-….md` | | `{{produit}}`, `{{persona}}`… | | /10 |

Puis remplissez le tableau de comparaison en tête de `outputs/lab1-avant-apres.md`, les deux textes côte à côte :

| | Avant (étape 1) | Après (version finale) |
|---|---|---|
| **Première phrase** | | |
| **Informations inventées** (nombre) | | |
| **Chiffres avec leur source** (nombre) | | |
| **Note /10** | | |
| **Ce qui a fait la différence** | — | |

Remplacez dans vos prompts ce qui change d'une fois à l'autre par des `{{variables}}`.

---

## Livrables

- [ ] 5 Prompts Cadres dans `prompts/`
- [ ] `prompts/README.md`
- [ ] `outputs/lab1-avant-apres.md` : le tableau de comparaison, puis les deux sorties

## Critères de réussite

- La sortie finale obtient **au moins 8/10**.
- Aucune allégation hors liste, aucun prix ni chiffre inventé.
- Un autre binôme peut réutiliser chaque prompt en ne changeant que les variables.

## Pièges fréquents

| Piège | Remède |
|---|---|
| Tout mettre dans un seul prompt | Une étape, un prompt, un contrôle |
| Des exemples si proches qu'ils sont recopiés | Changer d'exemples, ou demander « sans copier de phrase » |
| Données et consignes mélangées | Tout ce qui est à traiter va dans `<donnees_entree>` |
| Corriger le texte à la main | Corriger le prompt, puis relancer |

## Pour aller plus loin

- **M :** déclinez l'email en 3 écrans de story pour Inès. Que faut-il changer dans le prompt, et que faut-il garder ?
- **V :** écrivez la page destinée au gérant des Oliviers. Il ne regarde que « la marge et ce qui reste sur les bras ». Quel document manque dans vos données d'entrée ? Attention aux mots : le taux de **marque** se calcule sur le prix de vente, le taux de **marge** sur le prix d'achat.

> Gardez vos prompts : le meilleur deviendra un skill au Lab 2.
