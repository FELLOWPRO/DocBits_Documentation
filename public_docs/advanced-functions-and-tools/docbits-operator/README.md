# Opérateur DocBits

DocBits Operator exécute des tâches à partir d'instructions de l'utilisateur. Une instruction décrit les étapes, tandis que des variables fournissent les données nécessaires à une exécution donnée.

## Activer et ouvrir

1. Ouvrez **Paramètres → Traitement des documents → Module → Document Integration** (groupe **Traitement des documents** de la barre latérale).
2. Dans la carte **Document Type**, activez **DocBits Operator**. Cela nécessite un administrateur de l'organisation. Une boîte de dialogue d'abonnement s'ouvre d'abord ; l'interrupteur reste désactivé tant que vous ne confirmez pas.
3. Ouvrez **Opérateur DocBits** depuis la navigation principale de l'application.

<figure><img src="../../.gitbook/assets/site-extra-modules-document-integration-fr.png" alt="Modules d'intégration de documents : scripts, numérisation de documents, extraction de codes-barres et données de base personnalisées."><figcaption><p>Modules d'intégration de documents : scripts, numérisation de documents, extraction de codes-barres et données de base personnalisées.</p></figcaption></figure>

## Saisir une instruction

Utilisez le champ de saisie en bas de l'écran pour décrire le résultat attendu et les étapes à suivre. Écrivez les variables entre accolades, par exemple `{invoice_number}` ou `{url}`. Le bouton en forme d'engrenage ouvre la fenêtre de définition des noms et des valeurs des variables.

<figure><img src="../../.gitbook/assets/site-extra-docbits-operator-fr.png" alt="Interface d'Opérateur DocBits avec un champ d'instruction vide. Aucune tâche n'a été démarrée."><figcaption><p>Interface d'Opérateur DocBits avec un champ d'instruction vide. Aucune tâche n'a été démarrée.</p></figcaption></figure>

La flèche lance l'exécution. L'icône de téléchargement ouvre la boîte de dialogue d'enregistrement de l'invite, et l'icône de corbeille efface la conversation. L'ouverture de la boîte de dialogue d'enregistrement n'enregistre aucun modèle.

Consultez le [guide de rédaction des invites](prompt-writing-guide.md) pour des exemples.

## Enregistrer une instruction

Saisissez un **nom d'invite** dans la boîte de dialogue d'enregistrement. L'option de partage public contrôle le partage du modèle. Lorsque vous préparez un modèle partagé, utilisez des noms de variables dans l'instruction et fournissez les valeurs nécessaires à chaque exécution avant de la lancer.

<figure><img src="../../.gitbook/assets/site-extra-operator-prompt-dialog-fr.png" alt="Boîte de dialogue d'enregistrement d'invite vide. Aucune valeur n'a été saisie et le bouton d'enregistrement final n'a pas été cliqué."><figcaption><p>Boîte de dialogue d'enregistrement d'invite vide. Aucune valeur n'a été saisie et le bouton d'enregistrement final n'a pas été cliqué.</p></figcaption></figure>

Lorsqu'il est activé, le bouton de modification des variables ouvre les définitions de variables. Le bouton d'enregistrement enregistre le modèle. Utilisez la croix en haut à droite pour fermer la boîte de dialogue sans enregistrer.

Dans la version illustrée, **Annuler** ferme cette boîte de dialogue sans enregistrer. **Modifier les variables** peut être désactivé pour une invite vide ; saisissez l'instruction et les variables prévues avant de l'utiliser.

## Instructions enregistrées

Le menu en haut à droite ouvre la barre latérale des invites enregistrées. Elle comporte des sections distinctes pour les invites de l'organisation et les invites publiques, ainsi qu'une recherche par nom.

Les invites de l'organisation disposent d'icônes d'exécution, de modification et de suppression. Dans la section publique, la flèche exécute le modèle sélectionné. Fournissez ses valeurs de variables avant de l'exécuter.

## Commandes d'exécution

Pendant l'exécution, vous pouvez mettre en pause, reprendre, annuler ou prendre la main. La pause arrête les étapes suivantes pendant que vous examinez l'état actuel. La reprise poursuit le travail ; l'annulation termine l'exécution. Prendre la main permet d'interagir manuellement avec la vue du navigateur.

<figure><img src="../../.gitbook/assets/image (3) (1).png" alt="Exemple des icônes de reprise et d'arrêt."><figcaption><p>Exemple des icônes de reprise et d'arrêt.</p></figcaption></figure>

## Vue détaillée

Le bouton d'agrandissement ouvre la vue détaillée de l'exécution. Utilisez-la pour suivre les actions, l'étape en cours et les messages d'Operator, et pour accéder aux commandes d'exécution.

<figure><img src="../../.gitbook/assets/Detailed view .jpg" alt="Icône d'agrandissement de la vue détaillée."><figcaption><p>Icône d'agrandissement de la vue détaillée.</p></figcaption></figure>
