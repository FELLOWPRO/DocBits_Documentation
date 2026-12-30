---
description: "Cinq chapitres commentés en français sur les Advanced Workflows et les Workflow Logs, avec fichiers de sous-titres et transcriptions."
---

# Vidéos Advanced Workflow

Apprenez à construire, tester et diagnostiquer un Advanced Workflow. Chaque chapitre dispose d’une narration en français ; les durées figurent ci-dessous.

Le premier chapitre présente Alain, puis montre ses actions dans le véritable concepteur DocBits. Les deux chapitres suivants utilisent aussi de véritables brouillons de démonstration DocBits. L’aperçu de recherche d’exécution montre le traitement réel des documents et les commandes des journaux avec des résultats vides. Le chapitre de diagnostic utilise encore des schémas pédagogiques identifiés. Pour la description complète des commandes, consultez le [guide Advanced Workflows](README.md), la [barre d’outils et le canevas](toolbar-and-canvas.md), les [nœuds](nodes.md), les [variables](variables.md) et la [validation et les tests](validation-and-testing.md).

Les fichiers de sous-titres sont disponibles au format WebVTT sous chaque vidéo. Ouvrez la transcription dépliable pour lire l’explication sans regarder la vidéo.

| Chapitre | Durée |
| --- | --- |
| [1. Constructeur et canevas](#builder-and-canvas) | 3:36 |
| [2. Nœuds et chemins](#nodes-and-routes) | 1:49 |
| [3. Variables, tests et activation](#variables-tests-and-activation) | 1:56 |
| [4. Trouver l’exécution pertinente](#find-the-relevant-execution) | 1:46 |
| [5. Suivre les nœuds et diagnostiquer](#trace-nodes-and-diagnose) | 1:47 |

## Constructeur et canevas {#builder-and-canvas}

Rencontrez Alain, puis suivez ses explications directement dans la véritable interface française de DocBits. Suivez Workflow Dashboard, Workflow List et License avant qu’il n’ouvre un aperçu non enregistré dans le concepteur. Observez-le nommer un brouillon, configurer un contrôle du montant de facture et deux actions, disposer les cartes, relier les deux chemins et examiner les options de test avec un document ou Custom Data. Le compte de démonstration bloque la validation, car il ne dispose pas d’abonnement Advanced Workflow ; le workflow reste non enregistré et inactif.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4" %}

[Ouvrir la vidéo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4) · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.vtt) · [Transcription (texte)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.txt) · 3:36

| Dans cette vidéo | Début |
| --- | --- |
| Présentation de l’administrateur | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4#t=0) |
| Vérifier l’accès | [0:07](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4#t=7) |
| Nommer le workflow | [0:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4#t=34) |
| Configurer le contrôle du montant | [0:49](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4#t=49) |
| Ajouter l’action Approval | [1:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4#t=74) |
| Ajouter l’action Standard | [1:36](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4#t=96) |
| Organiser les cartes | [1:58](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4#t=118) |
| Relier les chemins | [2:13](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4#t=133) |
| Préparer les tests | [2:39](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4#t=159) |
| Valider, enregistrer et activer | [3:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/fr.mp4#t=185) |

<details>
<summary>Transcription</summary>

**Présentation de l’administrateur**

Je m’occupe de DocBits ici. Je vous montre comment je construis un contrôle de facture et relie ses deux chemins.

**Vérifier l’accès**

Je commence dans Workflow Dashboard et j’ouvre Workflow List. Ensuite, je vérifie License. Workflow et Advanced Workflow doivent tous les deux disposer d’un accès actif. Lorsque ces accès sont actifs, New Workflow propose Advanced Workflow. Ce compte de documentation n’a pas d’abonnement workflow actif, cette vidéo se poursuit donc avec un aperçu non enregistré dans le concepteur.

**Nommer le workflow**

Je travaille dans le véritable concepteur DocBits. Je donne d’abord un nom clair au brouillon. Nous vérifierons un montant de facture et utiliserons deux actions simples pour montrer les chemins possibles. Cette démonstration reste non enregistrée.

**Configurer le contrôle du montant**

J’ouvre Add et je choisis And. Sous Document Field, je sélectionne la condition Docfield. Je renseigne le champ sur le montant total. Puis je choisis Greater Than. Et je saisis mille. Utilisez votre propre identifiant de champ de document. Un montant exactement égal à mille ne satisfait pas cette comparaison.

**Ajouter l’action Approval**

J’ajoute maintenant une carte Then depuis Document Field. Cette action définit un champ du document. J’utilise la clé de démonstration approval_route, et je saisis Approval. Cela identifie le chemin. Un véritable processus d’approbation a besoin de ses propres actions métier.

**Ajouter l’action Standard**

J’ajoute une deuxième carte Then avec la même action. Cette action définit un champ du document. J’utilise la clé de démonstration approval_route. Cette fois, le champ de démonstration reçoit la valeur Standard. Les deux cartes sont configurées. Il leur faut encore des connexions pour définir quelle action s’exécute.

**Organiser les cartes**

Je fais glisser les cartes pour obtenir une disposition lisible. Les deux actions vont à droite. La condition se trouve au milieu, avec Start à gauche. Déplacer les cartes change leur position. Cela ne crée aucune connexion.

**Relier les chemins**

Je relie la sortie de Start à l’entrée de la condition. Le chemin de succès rejoint Approval par une connexion bleue. Le chemin orange de condition non satisfaite rejoint Standard. La sortie rouge d’erreur est distincte et traite les échecs d’évaluation. Ici, elle reste sans connexion. Dans un workflow de production, définissez comment traiter ces échecs.

**Préparer les tests**

Le bouton Test de la barre d’outils ouvre Select Test Document. Je peux sélectionner un document de démonstration ou préparer des Custom Data complètes. Testez des montants supérieurs, inférieurs et exactement égaux à mille. Vérifiez aussi un montant absent. Ce compte n’a pas d’abonnement Advanced Workflow. Je montre la préparation du test, pas un résultat exécuté.

**Valider, enregistrer et activer**

Je repère Validate pour vérifier les connexions et les paramètres des cartes. Ce compte bloque la validation, car l’abonnement n’est pas disponible. Dans un compte activé, j’enregistrerais explicitement sur le serveur. Vérifiez ensuite l’activation séparément. L’interrupteur est désactivé avant le premier enregistrement. L’indicateur de brouillon automatique désigne une copie locale du navigateur. Il ne signifie pas que ce workflow est enregistré ou activé.

</details>

## Nœuds et chemins {#nodes-and-routes}

Suivez un brouillon de démonstration connecté dans le véritable concepteur DocBits. Observez les chemins de succès, de condition fausse et d’erreur, puis connectez deux nœuds sources à Wait ALL, Wait ANY et OR. Les actions de l’exemple écrivent des valeurs de démonstration qui identifient les chemins.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/fr.mp4" %}

[Ouvrir la vidéo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/fr.mp4) · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/fr.vtt) · 1:49

<details>
<summary>Transcription</summary>

Start est l’entrée manuelle. When définit un déclencheur d’événement. Aucun des deux n’accepte de connexion entrante. And vérifie une condition. Then exécute une action. Les deux constructeurs partagent le catalogue de cartes. Les notes expliquent la conception sans s’exécuter.

Reliez une sortie à l’entrée suivante. Dans le concepteur, le bleu signifie succès, l’orange condition fausse et le rouge erreur. And possède trois résultats. Then possède succès et erreur. Les vues d’exécution affichent le succès en vert.

Vérifiez si une facture dépasse un seuil. Reliez le bleu à l’approbation, l’orange au traitement normal et le rouge à la gestion des erreurs. Une condition fausse peut continuer par son chemin connecté. Elle n’arrête pas toutes les branches.

Wait ALL réunit des branches. Chaque source doit avoir suivi un chemin relié à la jonction. Connectez les deux contrôles requis et l’action suivante. Un chemin non sélectionné ne peut pas fournir de résultat requis.

Wait ANY et OR réunissent les branches lorsqu’au moins une source a suivi un chemin connecté. OR exige deux nœuds sources différents. Ces jonctions ne créent pas de choix exclusifs et n’annulent pas les autres actions. Testez le graphe complet.

Gardez les nœuds de traitement accessibles depuis une entrée. Évitez les cycles et les connexions entrantes vers les nœuds d’entrée. Incluez une action Then. Validez les chemins modifiés. Les nœuds Delay importés ont besoin d’une durée positive. Le menu Add actuel ne propose pas Delay.

</details>

## Variables, tests et activation {#variables-tests-and-activation}

Suivez le workflow de facture connecté dans le véritable concepteur DocBits. Ouvrez Variables, comparez les types et la référence de document, repérez Validate, préparez des tests avec document ou Custom Data, puis identifiez Save et l’activation. Les scènes de test montrent la configuration des données d’exemple ; elles ne montrent pas de résultat exécuté.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/fr.mp4" %}

[Ouvrir la vidéo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/fr.mp4) · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/fr.vtt) · 1:56

<details>
<summary>Transcription</summary>

Ouvrez Variables avec l’icône des accolades. Choisissez Texte, Nombre, Oui ou Non, ou Document. La recherche trouve les noms de variables. Une variable Document stocke une référence définie par une action de workflow dédiée. Ce formulaire n’accepte pas de valeurs de document.

Choisissez un nom unique, un type et une valeur initiale. La création, la modification et la suppression des variables sont enregistrées immédiatement pour l’organisation. D’autres workflows peuvent partager ces valeurs. Enregistrer ou abandonner le canevas ne peut pas annuler les modifications de variables.

Sélectionnez Validate. Examinez les erreurs et les avertissements au-dessus du canevas. Cliquez sur un message pour cibler son nœud. Vérifiez les actions, les connexions d’entrée, les poignées, les cycles et les jonctions. La validation structurelle ne prouve pas que les données d’exécution sont correctes.

Le bouton de lecture de la barre d’outils ouvre Select Test Document. Choisissez un document, Custom Data ou Test Without Document pour les cartes indépendantes. Start lance directement l’exécution. Les tests utilisent le canevas actuel, y compris les modifications non enregistrées, et simulent les actions destructrices.

Préparez des tests séparés au-dessus, au-dessous et exactement à mille, ainsi que des données manquantes. Après l’exécution, examinez les messages et les durées des nœuds : vert succès, orange faux, rouge erreur, gris ignoré. Testez à nouveau les corrections ; utilisez Test Manager pour des scénarios reproductibles.

L’enregistrement automatique conserve un brouillon local du navigateur environ toutes les trente secondes après les modifications. Enregistrez explicitement sur le serveur. L’interrupteur d’activation n’est pas disponible avant le premier enregistrement. Vérifiez l’état activé dans Workflow List avant d’attendre une exécution automatique.

</details>

## Trouver l’exécution pertinente {#find-the-relevant-execution}

{% hint style="info" %}
Aperçu à tester : véritables actions de document DocBits, Document Flow, durée des étapes, Workflow Logs vides et filtres de statut et de date. Le document de démonstration ne contient aucune exécution Advanced Workflow enregistrée. Les lignes d’exécution, la pagination et le diagnostic des nœuds ne sont pas inclus dans cet aperçu.
{% endhint %}

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/fr.mp4" %}

[Ouvrir la vidéo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/fr.mp4) · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/fr.vtt) · 1:46

<details>
<summary>Transcription</summary>

**Commencer par le document**

Dans le Dashboard du document, ouvrez le menu des actions et choisissez Document flow. L’historique réel du traitement montre l’importation et l’OCR. Ouvrez une étape pour examiner les temps d’attente et de traitement. Ces étapes de traitement sont distinctes des nœuds Advanced Workflow.

**Lire les compteurs réels**

Voici les Workflow Logs du même document. Le bleu est le total, le rouge les erreurs, le jaune les conditions non remplies et le vert les réussites. Ce document de démonstration ne contient aucune exécution de workflow enregistrée. Les quatre compteurs affichent donc zéro.

**Vérifier les colonnes des exécutions**

Le tableau comporte des colonnes pour le nom du workflow, l’heure de création, la durée d’exécution et le résultat. Utilisez l’horodatage pour distinguer les exécutions répétées. Cet aperçu ne contient aucune ligne d’exécution à ouvrir. Une liste vide ne prouve pas à elle seule une erreur d’exécution.

**Ouvrir les filtres de statut**

L’icône de réglage ouvre le véritable menu de filtres. Choisissez le tri par nom ou par heure de création et sélectionnez l’ordre croissant ou décroissant. Le statut propose succès, condition non remplie et erreur. L’interface montrée ici est le véritable écran DocBits.

**Choisir les dates et effacer les filtres**

Utilisez les champs de début et de fin ou le calendrier pour choisir une période. Les dates utilisent l’année, le mois et le jour. Apply demande les résultats. Clear filters réinitialise les sélections. Effacez la recherche séparément. Dans cette version, les mois du calendrier restent en anglais.

**Aperçu : une exécution enregistrée manque encore**

Cet aperçu permet de vérifier la navigation dans le document, les détails du traitement et les commandes des journaux. Une exécution Advanced Workflow enregistrée reste nécessaire pour montrer les lignes réelles, la pagination, les chemins et les messages des nœuds. Ces résultats ne sont pas simulés dans cette vidéo.

</details>

## Suivre les nœuds et diagnostiquer {#trace-nodes-and-diagnose}

Développez une exécution avancée, sélectionnez des nœuds, distinguez les conditions fausses, les erreurs et les nœuds ignorés, examinez les résultats de jonction, puis corrigez, testez et vérifiez le workflow.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/fr.mp4" %}

[Ouvrir la vidéo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/fr.mp4) · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/fr.vtt) · 1:47

<details>
<summary>Transcription</summary>

Développez la ligne du workflow. Une exécution avancée affiche son graphe à gauche et ses messages à droite. Les workflows Standard affichent une suite de cartes. Les données d’exécution disponibles décrivent cette exécution, qui peut différer du concepteur actuel.

Déplacez ou zoomez, puis cliquez sur un nœud. Card Logs affiche ses messages. Les nœuds de contrôle, dont Wait ALL et Wait ANY, peuvent afficher des messages au niveau du nœud. Lisez le message avec le nœud sélectionné et l’horodatage de l’exécution.

Vert signifie succès, orange condition fausse, rouge erreur et gris ignoré. Un nœud ignoré n’a pas été exécuté. Avant de modifier ce nœud, vérifiez si une autre branche a été sélectionnée ou s’il manquait une entrée de jonction requise.

Suivez le chemin réel depuis l’entrée. Pour un contrôle de montant faux, examinez l’orange. Pour une erreur, lisez le message et examinez le rouge. Un traitement d’erreur peut réussir alors que l’exécution globale signale toujours l’erreur d’origine.

Pour Wait ALL, contrôlez chaque source et chaque résultat connecté. Pour ANY ou OR, trouvez une source correspondante. Deux poignées d’une même source ne constituent pas des approbations indépendantes. Un résultat orange de condition peut être intentionnel.

Notez le nom du workflow, la référence du document, l’horodatage, le nœud et le message exact. Corrigez la configuration ou les données, puis testez un scénario reproductible. Enregistrez et vérifiez l’activation. Comparez une nouvelle exécution avec l’ancienne. Les journaux antérieurs décrivent encore le comportement antérieur.

</details>

Poursuivez avec le [guide Advanced Workflows](README.md) ou les [Workflow Logs](../workflow-logs.md).
