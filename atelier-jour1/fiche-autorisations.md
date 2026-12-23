# L'agent demande une autorisation : que répondre ?

> À garder à côté du clavier pendant les deux jours. Vous n'avez **aucune commande à comprendre par cœur** : en cas de doute, on demande.

| L'agent veut… | Répondez |
|---|---|
| lire un fichier du dossier `atelier-ia-marketing/` | ✅ **Accepter** |
| créer ou modifier un fichier dans `outputs/`, `prompts/` ou `.agents/` | ✅ **Accepter** |
| lancer un script fourni (`compter.py`, `kpi.py`, `calcul.py`, `construire.py`…) | ✅ **Accepter** |
| afficher dans le navigateur un site du dossier `kit-jour2/`, ou une page de `outputs/` | ✅ **Accepter** |
| lancer une commande que vous ne comprenez pas | ❓ **Demander** (phrase ci-dessous) |
| modifier un fichier de `kit/` ou de `kit-jour2/` | ❓ **Demander** : ce sont vos sources |
| installer un logiciel ou une extension | ❓ **Appeler** le formateur |
| supprimer un fichier, ou écrire hors du dossier de travail | ⛔ **Refuser** |
| envoyer, publier, ou se connecter à un compte | ⛔ **Refuser** |
| obtenir un mot de passe ou un code | ⛔ **Refuser**, toujours |

**La phrase à coller en cas de doute :**

```text
Explique cette commande en une phrase, sans terme technique.
Qu'est-ce qu'elle modifie, et que se passe-t-il si je refuse ?
```

**Aucune question ne s'affiche ?** Même en Request Review, certaines commandes peuvent s'exécuter sans vous être montrées, dans un espace isolé de votre ordinateur. Demandez à la fin : « Liste les commandes que tu as lancées et les fichiers que tu as modifiés. »

**Refuser n'abîme rien.** L'agent propose une autre solution, ou vous explique ce qui lui manque.

**Un message d'erreur s'affiche ?** Ne cherchez pas à le lire. Écrivez : « Une erreur est apparue. Corrige-la, puis dis-moi en une phrase ce qui s'est passé. » Après deux échecs, appelez le formateur.
