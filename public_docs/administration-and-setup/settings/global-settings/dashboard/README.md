# Tableau de bord

## Aperçu

Les paramètres du tableau de bord permettent aux administrateurs de contrôler le comportement du tableau de bord DocBits pour l’organisation : quand les filtres sont réinitialisés, qui peut attribuer ou redémarrer des documents, quels filtres de statut sont proposés et combien de temps les commandes livrées restent visibles. Les modifications touchent tous les utilisateurs de l’organisation ; convenez-en donc avec les personnes qui travaillent chaque jour sur le tableau de bord.

## Accéder aux Paramètres du Tableau de bord

Pour accéder aux paramètres du tableau de bord, naviguez vers :\
**Paramètres → Système et administration → Tableau de bord**

Développez une section pour consulter ses commandes. Les réglages sont enregistrés dès qu’un commutateur, une sélection ou une valeur numérique est modifié ; **Appliquer** enregistre la sélection de statuts personnalisée.

## **Général**

* **Réinitialiser les filtres** : trois commutateurs (**Après le chargement du document**, **Après le redémarrage du document**, **Après l’exportation du document**) déterminent quand les filtres définis par un utilisateur sur le tableau de bord sont effacés. Les trois sont désactivés par défaut : les filtres restent donc tels que l’utilisateur les a laissés. Activez-en un si les utilisateurs doivent revoir la liste complète après cette étape.
* **Données du tableau de bord** :
  * **Actualisation automatique du tableau de bord lors des mises à jour de documents** : un commutateur qui détermine si le tableau de bord recharge automatiquement ses données lorsque des documents sont mis à jour. Lorsqu’il est activé, les modifications apportées aux documents — par exemple un changement de statut effectué par un autre utilisateur — sont prises en compte automatiquement, de sorte que la liste affiche toujours l’état actuel sans actualisation manuelle.
  * **Exporter les données du tableau de bord** : cette fonctionnalité ajoute un nouveau bouton **Exporter** à la barre d'outils du tableau de bord, vous permettant d'exporter la vue actuelle du tableau de bord en tant que fichier **.csv** ou **.xlsx**. Pour un guide pas à pas, voir [Exporter les données du tableau de bord](../../document-processing/module/export-dashboard-data.md).

## **Historique des exportations**

Dans l'**Historique des exportations**, vous verrez un tableau répertoriant toutes les exportations passées avec des informations clés sur chaque demande.

![Historique des exportations avec des lignes compactes et des pastilles de filtre sur une seule ligne ; adresses e-mail et identifiants d'organisation masqués](../../../../.gitbook/assets/core-6845-export-history-compact-fr.png)

Les détails suivants sont inclus :

* **E-mail** : l'adresse e-mail du destinataire enregistrée pour l'exportation.
* **Statut** : le statut actuel de l'exportation (En attente, Terminé ou Échoué).
* **Demandé le** : la date et l'heure auxquelles l'exportation a été initiée.
* **Terminé le** : la date et l'heure auxquelles l'exportation a été complétée.
* **Format** : le format de fichier utilisé pour l'exportation (CSV, XLSX).
* **Filtres utilisés** : jusqu'à trois filtres actifs apparaissent sous forme de pastilles sur une seule ligne. Si davantage de filtres ont été appliqués, une pastille **+N** indique combien il y en a en plus. Pointez la cellule des filtres pour afficher la liste complète dans une infobulle. Les filtres dont la valeur est **None** ne sont pas affichés.

{% hint style="info" %}
Pour exporter les données du tableau de bord, l'option **Exporter les données du tableau de bord** de la section [Général](./#general) doit être active.
{% endhint %}

## **Action**

* **Attribuer à** : définit qui peut attribuer des documents. La valeur par défaut est **Uniquement pour les Admin**.
  * **Uniquement pour les Admin** : seuls les utilisateurs administrateurs peuvent attribuer des documents, indépendamment des autorisations accordées aux utilisateurs non administrateurs.
  * **Tous les utilisateurs** : tous les utilisateurs qui ont reçu les [autorisations](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) nécessaires peuvent attribuer des documents.
* **Redémarrer** : définit qui peut redémarrer des documents. La valeur par défaut est **Uniquement Admin et Attribué**.
  * **Uniquement pour les Admin** : seuls les utilisateurs ayant des privilèges d'administrateur peuvent redémarrer des documents, indépendamment des autorisations accordées aux utilisateurs non administrateurs.
  * **Uniquement Admin et Attribué** : seuls les utilisateurs ayant des privilèges d'administrateur et l'utilisateur attribué peuvent redémarrer le document.
  * **Tous les utilisateurs** : tous les utilisateurs qui ont reçu les [autorisations](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) nécessaires peuvent redémarrer des documents.
  * Ce qu’un redémarrage supprime et quand l’entrée est proposée est décrit dans [Actions de ligne](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md#redemarrer).

* **En attente d'accès aux données (jours)** : définit pendant combien de jours une personne interrogée dans le flux d'activité peut ouvrir le document en lecture seule ; ensuite, le lien ne fonctionne plus. La valeur par défaut est de 14 jours, et l'accès se termine aussi dès que le document avance. Voir [Pending Input](../../../../end-user-and-partner-section/end-user-section/pending-input.md).
* **Retour à la validation (documents exportés)** : un commutateur qui permet de renvoyer les documents exportés en validation, par exemple pour corriger une valeur après l’export. Il est désactivé par défaut.
* **Verrouiller les documents terminés** : le texte d’aide explique qu’une fois verrouillés, les documents terminés peuvent uniquement être archivés ou passés à un statut d’erreur. Les workflows qui doivent se poursuivre après l’export utilisent le statut **Exporté**.
* **Conserver les exports échoués comme erreur jusqu’à répétition** (*Keep failed exports as error until repeated*) : pour une configuration d’export inactive lancée par un workflow, conserve l’**erreur d’export** jusqu’à ce que cette configuration exporte à nouveau avec succès. Le simple redémarrage de l’export n’efface pas l’échec, comme l’explique le texte d’aide du réglage.

## **Filtres**

Le **Filtre d'état Style** détermine quels filtres de statut le tableau de bord propose : **Tous**, **Statique** (une liste prédéfinie plus courte) ou **Personnalisé** (les statuts que vous choisissez et enregistrez avec **Appliquer**). Les étapes sont décrites sur la page [Filtre de statut du tableau de bord](status-filter.md).

## Tableau de bord des avis d’expédition

* **Visibilité des commandes livrées** : le nombre de jours pendant lesquels les commandes livrées restent visibles sur le tableau de bord des avis d’expédition. Saisissez un nombre entier de jours. Ce réglage n’a d’importance que si votre organisation utilise le tableau de bord des avis d’expédition.
