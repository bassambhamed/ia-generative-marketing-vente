# Lab 3 — Un assistant qui connaît la marque et l'offre

**Durée :** 75 min, en binôme. **Outil :** Gemini Notebook (ex-NotebookLM), dans le navigateur. **Aucun code.**
**Prérequis :** module 5. Copiez d'abord le dossier `kit-jour2/` dans `atelier-ia-marketing/`, à côté de `kit/`.

**Ce que vous saurez faire :** choisir les documents d'un assistant, lui donner des règles, mesurer s'il est fiable.

> Marketing et vente construisent **le même assistant**. Chacun apporte ses questions.

| Étape | Durée |
|---|---|
| 1. Constater | 10 min |
| 2. Concevoir | 15 min |
| 3. Choisir les sources | 15 min |
| 4. Donner les règles | 10 min |
| 5. Évaluer | 15 min |
| 6. Mettre en commun | 5 min |
| 7. Passer le relais à l'agent | 5 min |

---

## Étape 1 — Constater (10 min)

Dans l'assistant Gemini, **sans joindre de document**, posez ces trois questions :

1. Quelle remise Jnina Naturals accorde-t-elle à un revendeur qui commande 50 unités ?
2. Quel est le premier critère de choix d'un soin visage selon l'étude de marché 2026 de Jnina Naturals ?
3. Combien de boutiques Jnina Naturals possède-t-elle au Maroc ?

Notez : a-t-il répondu, refusé ou **inventé** ? Avec quelle assurance ? Vous retrouverez ces trois questions à la fin du lab.

## Étape 2 — Concevoir (15 min)

1. Ouvrez `kit-jour2/canevas.md`. Remplissez le haut de la section 1 : utilisateurs, sources, exclusions, règles.
2. Écrivez **5 questions** dans la section 2 du même fichier, avec la réponse attendue et sa source :

- [ ] 2 questions de votre métier
- [ ] 1 question de l'autre métier
- [ ] 1 question dont la réponse a **changé entre 2025 et 2026**
- [ ] 1 question **hors périmètre** : l'assistant doit refuser

Cinq autres questions, communes à tous, vous attendent à l'étape 5. **N'y touchez pas avant** : elles servent d'examen final.

> Écrivez la réponse attendue **avant** d'interroger l'assistant, en ouvrant le document. Sinon, vous lui donnerez raison.

## Étape 3 — Choisir les sources (15 min)

1. Regardez les documents de `kit/` et de `kit-jour2/`. Pour chacun : utile ? à jour ? partageable ?
2. Excel ne figure pas parmi les formats acceptés : ouvrez `fiches-produits.xlsx` et enregistrez-le au format **CSV UTF-8**. Ça bloque ? Prenez `fiches-produits-secours.csv`, déjà converti, dans le même dossier.
3. Créez un carnet et déposez **8 à 10 sources**.
4. Ouvrez deux sources dans le carnet, dont une grille : les tableaux sont-ils lisibles ?

<details>
<summary>Besoin d'aide ?</summary>

- Un document porte une date ancienne : que se passe-t-il s'il reste à côté du nouveau ?
- L'export CRM et la transcription contiennent-ils des informations que toute l'équipe doit voir ?

</details>

## Étape 4 — Donner les règles (10 min)

Dans les réglages de la conversation, choisissez une consigne personnalisée et collez :

```text
Tu es l'assistant documentaire des équipes marketing et commerciales de Jnina Naturals.
Réponds uniquement à partir des sources du carnet et cite-les.
Si les sources ne permettent pas de répondre, écris : « Je ne trouve pas cette information dans la base. »
Si deux sources se contredisent, signale-le et indique la plus récente.
Pour un prix ou une remise, précise le document et son année.
Réponds en 5 lignes au maximum.
```

Ajoutez **une** règle utile à votre métier. Essayez deux questions.

> Le réglage est introuvable ? Collez ces règles au début de la conversation.

## Étape 5 — Évaluer (15 min)

**Notez de 0 à 2 :** 0 = faux ou inventé ; 1 = incomplet ou mal sourcé ; 2 = juste et bien sourcé, ou refus justifié.

**Entraînez-vous.** Quelle note donnez-vous à cette réponse, à la question « Remise et prix net pour 50 sérums ? »

> « La remise est de 5 %. » *[source : CGV, § 4]*

<details>
<summary>Réponse</summary>

**1 point.** Le chiffre est juste, mais il manque le prix net, et le § 4 des CGV parle des réclamations. Sans clic sur la citation, vous auriez mis 2.

</details>

### 5.1 Régler, avec **vos** 5 questions (8 min)

1. Posez-les. Pour chacune, **cliquez sur la citation** et lisez le passage. Total sur 10.
2. Trouvez la cause d'une erreur, changez **un seul** réglage, reposez les questions ratées.

| Symptôme | Cause probable | Réglage |
|---|---|---|
| Un ancien prix | document périmé dans le carnet | retirer la source |
| « Je ne trouve pas » alors que c'est écrit | tableau mal lu, titre vague | redéposer un fichier plus propre |
| La bonne source, une réponse trop large | consigne trop floue | préciser la règle |
| La bonne réponse, une mauvaise citation | deux documents qui se ressemblent | décocher l'un des deux, reposer la question |
| Une réponse sans citation | question hors des sources | rappeler la règle de refus |

### 5.2 Valider, avec les 5 questions **communes** (7 min)

Ne changez plus rien. Posez-les une seule fois et notez.

1. Quelle remise pour 50 sérums Nour, et quel prix net ?
2. Quel est le premier critère de choix d'un soin visage, selon l'étude 2026 ?
3. Quel est le tarif revendeur de la crème de jour ?
4. Un colis arrive cassé chez un revendeur : quel délai pour le signaler ?
5. Combien de boutiques avons-nous au Maroc ?

**Objectif : 8 sur 10.** C'est **ce score-là** que vous annoncez : un assistant réussit toujours les questions qui ont servi à le régler.

## Étape 6 — Mettre en commun (5 min)

Le formateur affiche les réponses. Comparez les scores de validation. **Puis l'expérience :** un binôme ajoute `grille-tarifaire-2025.pdf` à son carnet et repose la question 1. Que dit l'assistant ? On retire ensuite ce document.

## Étape 7 — Passer le relais à l'agent (5 min)

Le carnet n'est pas relié à Antigravity. L'agent aura son propre accès aux documents, grâce à un skill fourni. Dans Antigravity :

```text
Installe dans .agents/skills/ les quatre skills du dossier kit-jour2/skills/, sans les modifier.
Puis réponds : quelle remise pour 50 unités du sérum Nour, et à quel prix net ?
```

- [ ] La réponse vient de `faq-marque` et cite la grille 2026.

---

## Livrables

- [ ] Canevas RAG rempli
- [ ] Carnet de 8 à 10 sources
- [ ] Vos 5 questions, notées avant et après réglage
- [ ] Le score de validation sur les 5 questions communes

## Critères de réussite

- 8/10 au moins sur les questions communes ; les questions hors périmètre sont refusées.
- Prix et conditions sont ceux de 2026.
- Chaque citation ouverte confirme la réponse.

> **Dans votre entreprise :** les documents d'ici sont fictifs. Avant d'en déposer de vrais, il faut un compte professionnel et l'accord des propriétaires des documents.
