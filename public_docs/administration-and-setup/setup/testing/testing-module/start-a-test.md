# Démarrer un test

Un test est un modèle plus une entrée. Le module Testing l'exécute et le pilote ; vous choisissez comment le démarrer. Les trois
façons sont équivalentes et chaque exécution aboutit dans les [Journaux](logs.md).

| Méthode | Quand l'utiliser | Affiché dans les journaux comme |
|---|---|---|
| **Dans le navigateur** | Vous voulez exécuter un contrôle maintenant et le suivre. | **Page** |
| **Assistant IA (MCP)** | Vous travaillez avec un assistant IA connecté à DocBits et souhaitez qu'il exécute et évalue des contrôles. | **Agent MCP** |
| **Depuis l'extérieur (Playwright ou REST)** | Votre automatisation de tests ou votre pipeline CI lance des contrôles, par exemple après un déploiement. | **Playwright** |

Dans tous les cas, les clics ont lieu dans **un onglet de navigateur DocBits d'un administrateur de l'organisation**, avec les
autorisations de cette personne. L'onglet doit rester ouvert ; le recharger ou le fermer met fin à l'exécution. La seule exception est une étape **Recharger la page** du
test lui-même (voir [Rechargement et reprise](reload-and-resume.md)).

## Démarrer dans le navigateur

1. Ouvrez **Paramètres → Testing**, onglet **Entrées**.
2. Sélectionnez **Démarrer** sur l'entrée (ou ouvrez l'entrée et sélectionnez **Démarrer**).
3. Si le modèle modifie des données, DocBits demande : *Ce modèle écrit des données. Confirmez pour démarrer.* Sélectionnez **Démarrer** pour continuer.
4. Le test s'exécute dans cet onglet. Sur la page Testing, le panneau **Exécution en direct** affiche le statut, l'**Action actuelle**,
   la progression des étapes ainsi que **Pause**, **Reprendre** et **Arrêter**. Lorsque le test ouvre une autre page, un petit indicateur dans
   le coin inférieur droit y affiche la progression. Lorsque le test se termine, l'indicateur affiche le résultat avec
   **Ouvrir le journal** et **Masquer**.
5. Lorsque le test se termine, ouvrez l'onglet **Journaux** pour lire le résultat.

<figure><img src="../../../../.gitbook/assets/testing-12-confirm-writes-fr.png" alt="Confirmation avant un test qui écrit des données"><figcaption><p>Confirmation avant un test qui écrit des données.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-13-live-run-fr.png" alt="Panneau Exécution en direct une fois le test réussi"><figcaption><p>Panneau Exécution en direct une fois le test réussi.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-14-run-indicator-fr.png" alt="Indicateur d'exécution dans le coin inférieur droit sur une autre page"><figcaption><p>Indicateur d'exécution dans le coin inférieur droit sur une autre page.</p></figcaption></figure>

{% hint style="info" %}
**Téléversements pendant un test :** si votre organisation comporte des sous-organisations et que le tableau de bord les affiche toutes, la boîte de dialogue
de téléversement demande normalement à quelle sous-organisation le document appartient. Pendant qu'un test s'exécute, le téléversement va vers la
**première sous-organisation proposée par la boîte de dialogue**, sans poser la question. Pour téléverser dans une sous-organisation précise, démarrez le
test depuis la vue de cette sous-organisation.
{% endhint %}

## Autoriser les démarrages depuis l'extérieur

Un assistant IA ou un script Playwright ne peut pas cliquer lui-même ; il demande à DocBits d'exécuter un test **dans un onglet de navigateur que
vous avez enregistré** :

1. Ouvrez **Paramètres → Testing**, onglet **Entrées**, dans l'onglet du navigateur qui doit exécuter les tests.
2. Activez **Autoriser les démarrages de l'extérieur**. L'onglet accepte désormais les démarrages et affiche son ID de session.
3. Laissez l'onglet ouvert. L'enregistrement prend fin lorsque l'onglet est rechargé ou fermé.

<figure><img src="../../../../.gitbook/assets/testing-15-remote-start-fr.png" alt="Autoriser les démarrages de l'extérieur activé, avec l'ID de session"><figcaption><p>Autoriser les démarrages de l'extérieur activé, avec l'ID de session.</p></figcaption></figure>

L'éditeur d'entrée vous rappelle les trois méthodes sous **Démarrer depuis l'extérieur :** **Cette page**, **Agent MCP**,
**Playwright ou REST**.

<figure><img src="../../../../.gitbook/assets/testing-16-start-from-outside-fr.png" alt="Ligne Démarrer depuis l'extérieur dans l'éditeur d'entrée"><figcaption><p>Ligne Démarrer depuis l'extérieur dans l'éditeur d'entrée.</p></figcaption></figure>

## Partager un lien de démarrage

Un lien de démarrage ouvre la boîte de dialogue de démarrage d'un modèle, déjà remplie, afin qu'un collègue ou un pipeline CI n'ait
pas à choisir à nouveau le modèle et ses valeurs :

`https://<your-environment>/settings/testing?run=<template>&version=<version>&input=<input>&autostart=1`

| Élément | Rôle |
|---|---|
| **run** | Le modèle qui s'ouvre, identifié par sa clé (la ligne sous le nom du modèle dans la boîte de dialogue, par exemple `default-smoke-analytics`). Obligatoire. |
| **version** | Ouvre cette version enregistrée. Si ce paramètre est absent, la dernière version s'ouvre. |
| **input** | Utilise une entrée enregistrée, désignée par son nom ou son ID, pour préremplir les valeurs. Les paramètres marqués comme sensibles ne sont jamais renseignés. |
| **autostart=1** | Démarre le test dès l'ouverture de la page, mais uniquement si le modèle ne fait que lire des données. Un modèle qui écrit des données attend toujours la confirmation. |

Pour obtenir le lien, ouvrez la boîte de dialogue de démarrage d'un modèle et sélectionnez **Démarrer depuis l'extérieur**. Le bloc **Lien de démarrage**
contient le lien de ce modèle, tandis que **Playwright avec lien de démarrage** contient un extrait de code qui ouvre le lien et attend le
résultat.

<figure><img src="../../../../.gitbook/assets/testing-start-link-dialog-fr.png" alt="Boîte de dialogue de démarrage dans la vue Démarrer depuis l'extérieur avec le lien de démarrage à copier et un exemple Playwright"><figcaption><p>La boîte de dialogue de démarrage dans la vue <strong>Démarrer depuis l'extérieur</strong> : le lien de démarrage à copier et un exemple Playwright qui l'ouvre. Une session apparaît sous <strong>Session qui exécute le test</strong> dès qu'un onglet accepte les démarrages depuis l'extérieur.</p></figcaption></figure>

Ce qui se passe lorsqu'une personne ouvre le lien :

* DocBits ouvre **Paramètres → Testing**, onglet **Modèles**, avec la boîte de dialogue de démarrage du modèle. Le lien fonctionne uniquement pour
  une personne qui peut ouvrir Paramètres → Testing, car l'exécution utilise son onglet de navigateur et ses autorisations.
* Si le modèle, la version ou l'entrée est introuvable, une erreur s'affiche sous les onglets et aucun test ne démarre.
* Avec `autostart=1`, un modèle qui ne fait que lire des données démarre immédiatement. Dans tous les autres cas, le test attend que l'utilisateur sélectionne **Démarrer**, et la
  confirmation reste nécessaire pour un modèle qui écrit des données.
* Les paramètres sont supprimés de la barre d'adresse après leur lecture, de sorte que recharger la page ne démarre pas le test une
  seconde fois.

Le **?** à côté des onglets et dans la boîte de dialogue de démarrage ouvre la page correspondante de cette documentation dans la langue de votre
interface.

## Démarrer depuis un assistant IA (MCP)

Si votre assistant IA est connecté à DocBits (voir [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md)
et [Configurer DocBits avec Claude ou Codex](../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md)) :

1. Autorisez les démarrages depuis l'extérieur dans un onglet du navigateur (voir ci-dessus).
2. Demandez par exemple à l'assistant : *« Liste mes entrées de test DocBits et démarre 'Facture LT-2026-0001 prête pour la validation'
   dans mon onglet de navigateur enregistré. Donne-moi ensuite le résultat. »*
3. L'assistant demande quel onglet utiliser si plusieurs sont enregistrés, et vous interroge avant de démarrer un test qui
   modifie des données. Il lit ensuite le journal et vous communique le résultat.

## Démarrer depuis Playwright ou un autre outil (REST)

Votre automatisation de tests démarre une entrée avec un seul appel d'API, puis lit son journal. Elle a besoin de :

* un jeton d'administrateur de l'organisation (voir [Clé API](../../../settings/global-settings/integration/api-key-management.md)) ;
* l'ID de l'entrée ;
* l'ID de session d'un onglet de navigateur pour lequel **Autoriser les démarrages de l'extérieur** est activé.

L'appel et un exemple figurent sur la page [Pour les développeurs](for-developers.md).

## Environnements clients

En sandbox et en production, le badge **Environnement** est rouge. Les tests qui modifient des données nécessitent une confirmation explicite à
chaque démarrage, et les étapes d'exportation, de suppression ou d'approbation sont bloquées tant que le modèle ne déclare pas qu'il écrit des données. Exécutez
si possible les tests d'écriture dans un environnement de test.

**Comment lancer le test dans le bon onglet ?** · [Exécution des tests](../../../../practice/50-cases.md#set-8)
