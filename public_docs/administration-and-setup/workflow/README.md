---
description: Moteur de workflow DocBits
---

# Workflow

<figure><img src="../../.gitbook/assets/docbits_workflow_3.png" alt="DocBits Workflow 3 - Constructeur de Workflow vide avec un champ de nom de Workflow, des emplacements Add Card sous When, And et Then, et un bouton Save"><figcaption></figcaption></figure>

## DocBits Workflow Engine : Simplifier l'automatisation des processus

### Comprendre et préparer les workflows <a href="#workflow-orientation" id="workflow-orientation"></a>

Découvrez le véritable compte de test DocBits : huit exécutions dans le Dashboard, deux Workflows enregistrés avec un ordre d’exécution de 100/200 et trois scénarios de test réussis. Le tutoriel présente aussi les Workflows Standard et Advanced, les licences, les modèles et le Card SDK.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4" %}

[Regarder avec les sous-titres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.html) · [Ouvrir la vidéo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4) · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.vtt) · [Transcription](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.txt) · 3:19

<details>

<summary>Chapitres et transcription</summary>

| Chapitre | Début |
| --- | --- |
| Rencontrer l’administrateur | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=0.000) |
| Organisation et accès | [0:02](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=2.042) |
| Dashboard et filtres | [0:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=14.792) |
| Workflow List | [0:54](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=54.375) |
| Ordre d’exécution | [1:09](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=69.875) |
| Standard Workflow | [1:28](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=88.000) |
| Advanced Workflow | [1:41](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=101.333) |
| Licenses | [1:59](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=119.875) |
| Modèles | [2:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=138.583) |
| Test Manager | [2:32](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=152.625) |
| Card SDK | [2:48](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=168.458) |
| Vérifier la préparation | [3:03](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/fr.mp4#t=183.417) |

**Rencontrer l’administrateur**

Je m’occupe de DocBits ici.

**Organisation et accès**

Bon, je vérifie d’abord l’organisation affichée en haut. Ces réglages de Workflow concernent l’organisation sélectionnée. Pour cette démonstration, j’utilise notre compte de test documentaire.

**Dashboard et filtres**

Le Workflow Dashboard me donne la vue d’ensemble. Pour cette vue, j’ai exécuté manuellement deux Workflows de formation huit fois sur une facture exemple. Je vois ici huit exécutions au total, dont six réussies. Lors de deux exécutions, la condition sur le montant n’était pas remplie. Le taux de réussite inclut aussi ces contrôles correctement terminés. Je filtre par nom de Workflow et je vérifie la période. Les compteurs et le graphique suivent cette sélection. À droite, je passe des Workflows enregistrés aux scénarios de test. Les exécutions du Test Manager sont comptées séparément.

**Workflow List**

Dans Workflow List, je gère chaque Workflow individuellement. Je vérifie le nom, le type Standard ou Advanced, l’ordre d’exécution, le déclencheur et les actions disponibles. La recherche m’aide à trouver un Workflow existant avant d’en créer un autre.

**Ordre d’exécution**

L’ordre d’exécution compte lorsque plusieurs Workflows traitent le même document. Je vérifie lequel doit passer en premier et quelles données le suivant attend. Ici, le contrôle de facture a l’ordre cent et le contrôle suivant deux cents. Les valeurs les plus basses passent en premier.

**Standard Workflow**

Pour une règle linéaire, je choisis Standard Workflow. **When** définit le déclencheur, **And** ajoute les conditions, puis **Then** exécute les actions. La bibliothèque de cartes fournit les blocs disponibles.

**Advanced Workflow**

Pour des chemins alternatifs, j’utilise Advanced Workflow. Cet aperçu du concepteur montre Start et des connexions explicites. Le succès, une condition non remplie et une erreur peuvent suivre des chemins différents. La position seule des cartes ne définit pas l’ordre d’exécution.

**Licenses**

Sous License, je vérifie séparément le module Workflow de base et Advanced Workflow. Ils sont tous deux inactifs ici. La boîte de dialogue du plan montre les abonnements disponibles. Je ferme cet aperçu sans modifier l’abonnement. Un aperçu du concepteur ne constitue pas un moteur de Workflow actif.

**Modèles**

Les modèles m’aident à réutiliser un point de départ. J’inspecte la bibliothèque de modèles et son option de modèle par défaut. Je vérifie quand même chaque champ, destinataire et action avant d’utiliser un modèle pour mon propre processus.

**Test Manager**

Test Manager conserve des scénarios de test enregistrés pour les Workflows Standard et Advanced. Après avoir configuré un Workflow, j’ajoute des entrées représentatives et des résultats attendus. Run All Tests m’aide à contrôler les modifications contre ces scénarios.

**Card SDK**

Card SDK sert aux extensions personnalisées. Les développeurs peuvent utiliser un modèle, téléverser un paquet ou importer depuis GitHub. Pour l’administration courante, je commence avec la bibliothèque de cartes existante.

**Vérifier la préparation**

Avant de construire, je confirme l’organisation, les accès, la licence nécessaire, les champs du document et le résultat attendu. Je décide si une règle linéaire suffit. La prochaine leçon montre comment créer un Standard Workflow pas à pas.

</details>

### Introduction

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4" %}

**Vidéo:** Termes des Workflows : qui est quoi · 1:28 · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.vtt)

<details>

<summary>Transcription</summary>

**Les mots des vidéos** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4#t=0.25)

Les vidéos utilisent souvent quelques mots. Voici ce que chacun veut dire.

**Standard et Advanced** · [0:06](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4#t=6.283)

Un Workflow, c'est un ensemble de règles pour les documents, de deux types.

**Standard : une liste fixe** · [0:12](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4#t=12.183)

Un Workflow Standard est une liste fixe : cartes When, And et Then, de haut en bas.

**Advanced : un canevas** · [0:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4#t=18.15)

Un Advanced Workflow est un canevas où vous placez librement des cartes et les reliez.

**When, And, Then** · [0:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4#t=25.783)

Les cartes font le travail. Une carte When choisit les documents du Workflow, les cartes And vérifient des conditions, les cartes Then agissent, par exemple assigner ou exporter.

**Toute carte est un nœud, tout nœud n'est pas une carte** · [0:37](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4#t=37.583)

Tout sur le canevas est un nœud. Toute carte est un nœud, mais tout nœud n'est pas une carte. OR, Wait ANY et Wait ALL réunissent des chemins, les notes contiennent juste du texte.

**Une entrée, trois sorties** · [0:50](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4#t=50.983)

Une carte a une entrée et jusqu'à trois sorties : succès, condition échouée en orange, et erreur en rouge.

**Les connexions forment le chemin** · [0:59](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4#t=59.75)

Une connexion va d'une sortie à l'entrée du nœud suivant. Les connexions que suit un document forment son chemin.

**Variables** · [1:07](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4#t=67.716)

Les variables sont les valeurs des champs d'une carte. Les variables de Workflow contiennent des valeurs que les cartes suivantes peuvent lire.

**Exécution et test** · [1:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/fr.mp4#t=75.616)

Une exécution, c'est le Workflow qui traite un vrai document ; son journal montre le chemin. Un test exécute le canevas sur un document choisi, et les actions sont seulement simulées.

</details>

Dans le domaine de l'automatisation des processus, le moteur de Workflow DocBits se distingue par son approche simple et intuitive. Ce moteur simplifie la création et la gestion des Workflows grâce à une structure basée sur des règles claires et simples. Le principe fondamental de sa conception est la règle "Easy When-And-Then", qui décompose le processus d'automatisation en trois composants fondamentaux : Déclencheur, Condition et Action. Ce guide explique comment chaque composant fonctionne au sein du système et comment ils collaborent pour faciliter une automatisation fluide.

### La règle "Easy When-And-Then" expliquée

Le moteur de Workflow DocBits fonctionne sur un principe simple mais puissant qui rend l'automatisation des Workflows accessible aux utilisateurs de tous niveaux. Ce principe est résumé dans la règle "Easy When-And-Then", qui peut être décomposée comme suit :

#### [When](.#when-trigger) (Déclencheur)

* **Définition** : Le composant "When" représente le _Déclencheur_ du Workflow. Il s'agit de l'événement ou de la condition qui initie l'exécution du Workflow. Les déclencheurs peuvent être une variété d'occurrences telles que l'arrivée d'un nouvel e-mail, une date et une heure spécifiques, ou la création d'un nouveau document.
* **Exemple** : "When un nouveau formulaire client est soumis..."

#### [And](.#and-condition) (Condition)

* **Définition** : Le composant "And" introduit la _Condition_ qui doit être remplie pour que l'action puisse se poursuivre. Les conditions servent de filtres ou de critères qui affinent le déclencheur, garantissant que le Workflow n'est exécuté que dans certaines circonstances.
* **Exemple** : "...And le client appartient au segment 'Enterprise'..."

#### [Then](.#then-action) (Action)

* **Définition** : Enfin, la partie "Then" spécifie l'_Action_ à entreprendre une fois que le déclencheur se produit et que la condition est satisfaite. Les actions sont les tâches ou opérations exécutées par le Workflow, telles que l'envoi d'un e-mail, la mise à jour d'une base de données ou la création d'une tâche dans un outil de gestion de projet.
* **Exemple** : "...Then attribuer le prospect à l'équipe commerciale enterprise et envoyer un e-mail de bienvenue."

### Combiner les composants pour des automatisations puissantes

En assemblant ces trois composants—Déclencheur, Condition et Action—le moteur de Workflow DocBits permet aux utilisateurs de créer des Workflows hautement personnalisés et efficaces. Cette approche modulaire simplifie non seulement le processus de configuration des automatisations, mais offre également la flexibilité de créer des Workflows complexes capables de gérer un large éventail de tâches et de processus.

## Parcours du débutant à l’expert

[Parcours du débutant à l’expert](workflow-learning-path/README.md). Suivez les niveaux dans l’ordre. Lire ne suffit pas : chaque niveau se termine par votre configuration, une attente vérifiable et des preuves. P0 prévient les erreurs fondamentales d’exécution ; P1 approfondit données, décisions métier et intégrations.

**Quand le Workflow démarre-t-il ?** · [Approbation et Workflow](../../practice/50-cases.md#set-5) · [Valider un Workflow](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/fr/965640b7c7fad209/index.html?v=short-workflow-validate)
