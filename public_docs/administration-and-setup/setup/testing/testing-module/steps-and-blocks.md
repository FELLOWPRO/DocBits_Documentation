# Étapes et blocs prêts à l'emploi

Cette page explique comment construire un modèle dans l'éditeur ([Templates](templates.md)) : les groupes d'étapes, les
paramètres **Advanced** d'une étape, les blocs prêts à l'emploi et comment un test transmet des valeurs d'une étape à la suivante.

## Ajouter une étape

Dans l'éditeur de modèle, sélectionnez **+ Add step**. Le menu **What should happen next?** liste les étapes. Les cinq
étapes de base sont **Open page**, **Click**, **Enter something**, **Wait until something is visible** et **Check**.
Quatre **groupes** contiennent les étapes plus spécialisées. Sélectionnez un groupe pour voir ses étapes :

| Groupe | Étapes |
|---|---|
| **Table** | **Check table row**, **Click table row**, **Check count**. Pour les listes telles que la liste des documents du Dashboard. |
| **Page** | **Check page address**, **Reload page** (voir [Recharger et reprendre](reload-and-resume.md)), **Hover over element**. |
| **Document** | **Wait for document status** : attend qu'un document atteigne un statut, par exemple *Ready for validation*. |
| **Values** | **Remember value** : conserve un texte de la page pour les étapes suivantes. |

**Ready-made blocks** ajoutent plusieurs étapes à la fois (voir ci-dessous). **More …** propose d'autres étapes : sélectionner une option, téléverser un fichier, appuyer sur une touche,
basculer un interrupteur et prendre une capture d'écran (les étapes de capture d'écran sont ignorées par l'exécuteur dans le navigateur).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups.png" alt="Add step menu with the groups Table, Page, Document and Values; the group Page is open"><figcaption><p>Menu Add step avec les groupes Table, Page, Document et Values ; le groupe Page est ouvert</p></figcaption></figure>

Pour pointer une étape vers un élément de la page, sélectionnez-le dans la liste ou utilisez **Pick in app**
([Sélectionner un élément dans l'application](pick-in-app.md)).

## Paramètres Advanced d'une étape

Chaque étape dispose d'une ligne **Advanced**. Sélectionnez-la pour ouvrir les paramètres de cette étape. La ligne repliée indique ce que vous avez
modifié, par exemple *Advanced · 120 s* ou *Advanced · Cleanup*.

| Paramètre | Signification |
|---|---|
| **Time limit (seconds)** | Durée maximale de l'étape, jusqu'à 120 secondes. Laissez-la vide pour la valeur par défaut de 30 secondes. Les étapes qui attendent un document ont leur propre limite, plus longue. |
| **Retries** | Nombre de fois où DocBits répète l'étape en cas d'échec (0 à 3). |
| **Optional step (failure does not fail the test)** | Si l'étape échoue, le journal l'indique comme ignorée avec son erreur, et le test continue. |
| **Continue on failure** | Uniquement sur les étapes **Check** : le test continue après une vérification échouée et échoue à la fin. Contrairement à une étape optionnelle, l'échec reste visible comme écart de l'exécution. |
| **Section** | **Prepare**, **Check** ou **Cleanup**. **Check** est la valeur par défaut. |

Les étapes **Prepare** préparent le test. Les étapes **Check** sont le test lui-même. Les étapes **Cleanup** suppriment ce que le test a laissé
derrière lui, par exemple un document qu'il a téléversé. **Les étapes de nettoyage s'exécutent même lorsque le test a échoué** ou a expiré, et
une étape de nettoyage en échec ne change jamais le résultat du test. Elles doivent être les dernières étapes du modèle ; l'éditeur signale une erreur si une
étape normale suit une étape de nettoyage. Elles ne s'exécutent pas si vous arrêtez le test ou fermez l'onglet.
Un modèle comportant des étapes de nettoyage est enregistré au schéma 1.3 (voir [Pour les développeurs](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step.png" alt="Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected"><figcaption><p>Paramètres Advanced d'une étape : limite de temps, tentatives, étape optionnelle et section, avec Cleanup sélectionné</p></figcaption></figure>

**Continue on failure** n'est proposé que sur les étapes **Check**, par exemple **Check field**. Avec cette option, une
vérification échouée n'arrête ni le test ni le fichier suivant d'un modèle de régression : le journal enregistre la valeur en échec et
le test se termine en échec. Laissez-la désactivée lorsqu'une vérification échouée doit arrêter le test à cette étape.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Advanced settings of a Wait for document status step: time limit 600 seconds, Optional step and Continue on failure, Section Check"><figcaption><p>Paramètres Advanced d'une étape <strong>Wait for document status</strong> avec <strong>Continue on failure</strong>.</p></figcaption></figure>

## Blocs prêts à l'emploi

Sélectionnez **+ Add step**, puis **Ready-made blocks**. Un bloc ajoute les étapes d'une séquence courante ainsi que les
paramètres dont il a besoin. Vous pouvez modifier chaque étape par la suite.

| Bloc | Ce qu'il ajoute |
|---|---|
| **Upload a document** | Ouvre le Dashboard, ouvre la boîte de dialogue de téléversement, sélectionne le fichier de test et confirme. |
| **Check a document field** | Ouvre un document et compare un champ avec une valeur attendue. |
| **Check export status** | Ouvre un document et compare son statut. |
| **Upload document and wait until processed** | Téléverse le fichier de test, mémorise le nouveau document et attend son statut. |
| **Find row in table** | Vérifie qu'une ligne de la liste du Dashboard avec un numéro de facture donné existe et l'ouvre. |
| **Remember value** | Mémorise un texte de la page pour les étapes suivantes. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks.png" alt="Ready-made blocks in the Add step menu"><figcaption><p>Blocs prêts à l'emploi dans le menu Add step</p></figcaption></figure>

### Upload document and wait until processed

Utilisez ce bloc lorsqu'une étape ultérieure a besoin du document que le test vient de téléverser. Il reconnaît le nouveau document
par lui-même, et non par la première ligne de la liste, afin qu'un document plus ancien ne soit jamais choisi par erreur. Il lit ensuite
`document_id` dans **Field value → Validation header**, le mémorise pour la vérification du statut et attend que le
document atteigne le statut attendu (par défaut *Ready for validation*, jusqu'à 10 minutes ; il s'arrête immédiatement si le
document obtient le statut *Error*).
Il ajoute les valeurs d'entrée **fixture** (le fichier de test) et **expected_status**, et porte la durée de l'ensemble du test à au moins 15 minutes.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Steps of the block Upload document and wait until processed, with document_id read from the validation header"><figcaption><p>Étapes du bloc Upload document and wait until processed</p></figcaption></figure>

{% hint style="info" %}
**Où vont les téléversements :** si votre organisation comporte des sous-organisations et que le Dashboard les affiche toutes, la boîte de dialogue de téléversement
demande normalement à quelle sous-organisation le document appartient. Un test ne peut pas répondre à cette question. Pendant qu'un
test s'exécute dans l'onglet, le téléversement va vers la **première sous-organisation que le dialogue propose**, sans demander.
En dehors d'un test, rien ne change. Pour téléverser dans une sous-organisation particulière, lancez le test depuis la vue de cette
sous-organisation.
{% endhint %}

### Find row in table

Le bloc vérifie que la liste du Dashboard comporte une ligne avec le numéro de facture donné (la valeur d'entrée **row_value**)
et l'ouvre. Pour rechercher sur une autre colonne, modifiez la colonne et la valeur dans l'étape. Les deux étapes appartiennent au
groupe **Table** ; **Check count** compte des lignes ou tout autre élément.

## Mémoriser une valeur et l'utiliser plus tard

Un test a souvent besoin d'une valeur qui n'existe que pendant son exécution, par exemple l'ID d'un document qu'il vient de téléverser.

1. Ajoutez **Remember value** (groupe **Values**). Choisissez la provenance de la valeur : un texte de la page, l'adresse de la page
   (une partie du chemin ou un paramètre de requête) ou une cellule d'une ligne de tableau. Saisissez un nom sous **Remember as**,
   par exemple `document_id`. Activez **Treat as secret (never shown)** pour les valeurs qui ne doivent apparaître nulle part.
2. Dans une étape ultérieure, choisissez la valeur mémorisée au lieu d'en saisir une. L'étape affiche une puce comme
   *document_id · remembered*. Dans le JSON du modèle, elle est écrite `{{vars.document_id}}`.

Deux types de valeurs peuvent être utilisés dans une étape :

| Type | Écrit sous | Provient de | Exemple |
|---|---|---|---|
| **Input** | `{{params.name}}` | Le paramètre [input](inputs.md) enregistré : il est identique pour chaque exécution de ce paramètre. Créez-le avec le bouton de paramètre à côté d'une valeur. | *fixture · changes per run* |
| **Remembered value** | `{{vars.name}}` | Une étape **Remember value** antérieure de la même exécution. | *document_id · remembered* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait.png" alt="Remember value stores the document ID; the next step waits for that document"><figcaption><p>Remember value enregistre l'ID du document ; l'étape suivante attend ce document</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value.png" alt="A step that uses the input value fixture"><figcaption><p>Une étape qui utilise la valeur d'entrée fixture</p></figcaption></figure>

Une valeur mémorisée n'existe que pour l'exécution en cours et n'est jamais enregistrée dans le modèle ni dans le journal. Les valeurs
mémorisées survivent à un [rechargement de page](reload-and-resume.md) dans le test, sauf si elles sont marquées comme secrètes.
