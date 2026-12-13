# Historique de l’approbation

L’historique de l’approbation montre comment un document a traversé le [flux d’approbation](README.md) : qui l’a approuvé ou rejeté, quand et avec quelle note. Il répond directement dans le document à la question d’audit « qui a libéré ce document ? », sans fouiller les journaux.

## Ce que voient les utilisateurs

Lorsque l’option est activée, l’écran d’approbation et la validation des champs proposent l’historique d’approbation du document. C’est une chronologie avec une entrée par décision :

* le nom du réviseur, avec le groupe auquel le document a été attribué,
* la date et l’heure de la décision,
* un libellé **Approved** ou **Rejected** (les rejets s’affichent en rouge),
* la note saisie par le réviseur, le cas échéant.

Pour un flux avec plusieurs approbateurs, les entrées montrent la séquence des décisions. Un document sans aucune décision affiche **No approval history available**.

## Activer l’historique

1. Ouvrez **Paramètres → Traitement des documents → Types de documents**.
2. Sur la carte du type de document, par exemple **Facture**, sélectionnez l’**icône d’engrenage** pour ouvrir **Plus de paramètres**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc569-invoice-card-native-fr-20261103.png" alt="Page Types de documents avec une carte Facture et l’icône d’engrenage pour Plus de paramètres"><figcaption><p>Ouvrez Plus de paramètres sur le type de document dont vous voulez inspecter le flux d’approbation.</p></figcaption></figure>

3. Développez **Approbation et rejet** et activez **Historique de l’approbation**. L’interrupteur est distinct de **Approuver avant l’exportation**, **Deuxième approbation** et **Cachet d’approbation** ; vous pouvez donc afficher l’historique sans cachet, et inversement.

   <figure><img src="../../../../../../.gitbook/assets/dbdc562-569-approval-panel-native-fr-20261103.png" alt="Carte Approbation et rejet avec l’interrupteur Historique de l’approbation à côté des autres options d’approbation"><figcaption><p>L’interrupteur Historique de l’approbation dans la carte Approbation et rejet.</p></figcaption></figure>

Le paramètre s’applique à un type de document. Décidez qui peut voir les décisions avant de l’activer, car l’historique est visible pour les utilisateurs qui peuvent ouvrir la vue d’approbation du document.

## Vérifier le résultat

Approuvez ou rejetez un document de test de ce type, ouvrez sa vue d’approbation et comparez l’historique avec ce que vous avez fait : réviseur, heure et note. Si aucun historique n’est visible, vérifiez le type de document, l’état du flux, l’interrupteur et les autorisations de consultation.

**Qui s’est déjà prononcé ?** · [Approbation et workflow](../../../../../../practice/50-cases.md#set-5)
