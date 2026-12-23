# IA générative pour les marketeurs et les commerciaux

![Illustration de la formation : un robot pensif relié à un réseau de neurones, avec le titre « Generative AI »](gai.webp)

**Du prompt à l'agent : prompting, skills, RAG et agents avec Google Antigravity**

Supports et ateliers de la formation intensive de 2 jours (14 heures), animée par **Bassem Ben Hamed**.

| | |
|---|---|
| **Public** | Équipes marketing et commerciales |
| **Niveau** | Débutant à intermédiaire, **aucune compétence en code requise** |
| **Outils** | Google Antigravity, Gemini Notebook (ex-NotebookLM) |
| **Version** | 2.0 — décembre 2026 |

## Sommaire

- [Ce que vous saurez faire](#ce-que-vous-saurez-faire)
- [Programme](#programme)
- [Contenu du dossier](#contenu-du-dossier)
- [Avant la formation](#avant-la-formation)
- [Démarrer](#démarrer)
- [Règles de travail](#règles-de-travail)
- [Après la formation](#après-la-formation)

## Ce que vous saurez faire

1. **Choisir** le bon niveau d'outillage pour un besoin marketing ou commercial : prompt, skill, RAG ou agent.
2. **Rédiger** des prompts structurés avec le Prompt Cadre, puis les améliorer.
3. **Transformer** votre savoir-faire en skills réutilisables et partageables.
4. **Construire** un assistant qui répond d'après vos documents, et mesurer sa fiabilité.
5. **Confier** une mission à un agent, la superviser et contrôler le résultat.
6. **Prioriser** trois cas d'usage pour votre équipe, chiffrés et datés.

## Programme

Un seul cas relie les deux jours : **Jnina Naturals**, une marque fictive de cosmétiques à l'huile d'olive, lance le sérum Nour. Le marketing prépare la campagne ; la vente fait référencer le produit chez les revendeurs.

### Jour 1 — Parler à l'IA et capitaliser son savoir-faire

| Séquence | Durée | Document |
|---|---|---|
| M1 — Comprendre l'IA générative | 60 min | [Slides](slides/jour1.pdf) |
| M2 — Prise en main d'Antigravity | 30 min | [Exercices](atelier-jour1/exercices.md) |
| M3 — Prompting : le cadre et les techniques avancées | 85 min | [Exercices](atelier-jour1/exercices.md) |
| **Lab 1** — Du prompt naïf au prompt de production | 75 min | [Énoncé](atelier-jour1/lab1.md) · [Pas à pas](atelier-jour1/guide-labs-1-2.md) |
| M4 — Concevoir des skills | 30 min | [Slides](slides/jour1.pdf) |
| **Lab 2** — Votre savoir-faire en skills | 75 min | [Énoncé](atelier-jour1/lab2.md) · [Pas à pas](atelier-jour1/guide-labs-1-2.md) |

### Jour 2 — Connecter l'IA à vos documents et la faire agir

| Séquence | Durée | Document |
|---|---|---|
| M5 — Concevoir un système RAG | 45 min | [Slides](slides/jour2.pdf) |
| **Lab 3** — Un assistant qui connaît la marque et l'offre | 75 min | [Énoncé](atelier-jour2/lab3.md) |
| M6 — Concevoir des agents | 45 min | [Slides](slides/jour2.pdf) |
| **Lab 4** — Un tableau de bord fiable | 45 min | [Énoncé](atelier-jour2/lab4.md) |
| **Lab 5** — Confier une mission complète à un agent | 85 min | [Énoncé](atelier-jour2/lab5.md) |
| M7 — Cas d'usage et feuille de route | 50 min | [Feuille de route](atelier-jour2/module7.md) |

Les Labs 1, 2, 4 et 5 proposent un **parcours M (marketing)** et un **parcours V (vente)**. Le Lab 3 est commun.

> [!IMPORTANT]
> Les slides du jour 2 contiennent les réponses des Labs 3 à 5. Ouvrez-les **après** avoir fait ces labs.

## Contenu du dossier

```text
.
├── README.md
├── gai.webp                      illustration de ce README
├── support-cours/
│   └── support-cours.pdf          le cours complet, à lire et à garder
├── slides/
│   ├── jour1.pdf
│   └── jour2.pdf
├── atelier-jour1/
│   ├── exercices.md               modules 2 et 3
│   ├── lab1.md, lab2.md
│   ├── guide-labs-1-2.html        les Labs 1 et 2 pas à pas, à ouvrir d'un double-clic (.md : le même texte)
│   ├── fiche-autorisations.md     que répondre quand l'agent demande une autorisation
│   ├── bilan.md
│   ├── livret-jour1.pdf           les énoncés du jour, à imprimer
│   └── atelier-ia-marketing/      VOTRE DOSSIER DE TRAVAIL, à ouvrir dans Antigravity
│       ├── kit/                   les données de Jnina Naturals
│       ├── ressources-lab2/       modèles et scripts fournis
│       ├── prompts/               votre bibliothèque de prompts
│       └── outputs/               vos livrables
└── atelier-jour2/
    ├── lab3.md, lab4.md, lab5.md
    ├── module7.md                 votre feuille de route
    ├── memo-antigravity.md        l'essentiel sur deux pages
    ├── livret-jour2.pdf           les énoncés du jour, à imprimer
    └── kit-jour2/                 à copier dans atelier-ia-marketing/ le matin du jour 2
```

## Avant la formation

- [ ] Un ordinateur portable (macOS, Windows ou Linux) sur lequel vous pouvez installer des logiciels.
- [ ] [Google Antigravity](https://antigravity.google) et Google Chrome, installés et ouverts une première fois.
- [ ] Python 3.10 ou plus récent. Vous ne l'utiliserez pas vous-même : l'agent s'en sert pour les calculs.
- [ ] Un compte Google qui donne accès à Antigravity et à Gemini Notebook. Les comptes Google Workspace n'incluent pas Antigravity : prévoyez un compte personnel ou une offre adaptée.
- [ ] Trois tâches de votre quotidien que vous aimeriez alléger.

Les offres et les quotas changent souvent : vérifiez-les dans la [documentation d'Antigravity](https://antigravity.google/docs) et l'[aide de Gemini Notebook](https://support.google.com/notebooklm).

## Démarrer

**Jour 1**

1. Copiez tout ce dossier sur votre ordinateur.
2. Dans Antigravity, ouvrez `atelier-jour1/atelier-ia-marketing/` : ce dossier précisément, pas celui qui le contient.
3. Choisissez les permissions **Request Review** : *Settings › General › Global Permissions › Permission Preset*.
4. Suivez [`exercices.md`](atelier-jour1/exercices.md), puis les labs. Pour les Labs 1 et 2, ouvrez `guide-labs-1-2.html` d'un double-clic : chaque étape y est détaillée.

**Jour 2**

1. Copiez `atelier-jour2/kit-jour2/` **dans** `atelier-ia-marketing/`, à côté de `kit/`. Ne remplacez rien.
2. Commencez par [`lab3.md`](atelier-jour2/lab3.md).

## Règles de travail

- **Vous décrivez, l'agent réalise, vous vérifiez.** Vous n'avez aucun code à écrire, à lire ou à corriger.
- **Aucune donnée réelle.** Utilisez uniquement les fichiers fournis, jamais un fichier client ni un document interne.
- **Lisez avant d'autoriser.** En cas de doute, consultez la [fiche des autorisations](atelier-jour1/fiche-autorisations.md).
- **Contrôlez avant de diffuser.** Chiffres, sources et promesses se vérifient dans les documents.

> [!NOTE]
> Jnina Naturals, ses clients, ses concurrents et tous les chiffres des kits sont fictifs. Ne les réutilisez pas comme des données de marché.

## Après la formation

- Relisez le [support de cours](support-cours/support-cours.pdf) et gardez le [mémo Antigravity](atelier-jour2/memo-antigravity.md) à portée de main.
- Conservez votre dossier `atelier-ia-marketing/` en entier, y compris le dossier masqué `.agents/` : il contient vos skills.
- Lancez la première action de votre [feuille de route](atelier-jour2/module7.md) dès la première semaine.
- Avant d'utiliser ces outils avec des données de votre entreprise, faites valider l'outil et le type de compte.

---

**Auteur :** Bassem Ben Hamed. Pour réutiliser ces supports en dehors de la formation, demandez l'accord de l'auteur.
