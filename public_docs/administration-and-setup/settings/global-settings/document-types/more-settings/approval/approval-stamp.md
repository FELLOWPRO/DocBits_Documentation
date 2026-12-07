# Cachet d’approbation

Le cachet d’approbation marque un document comme approuvé. Lorsque l’option est activée et qu’un réviseur approuve un document, DocBits place sur la page du document un cachet indiquant le nom de l’approbateur ainsi que la date et l’heure de l’approbation. Toute personne qui ouvre le document, ou le PDF du document produit par votre flux, voit qui l’a libéré et quand, sans ouvrir l’historique d’approbation.

Le cachet n’est ajouté qu’une fois par document : si le document porte déjà un cachet d’approbation, une approbation supplémentaire n’en ajoute pas un second. C’est un complément facultatif du [flux d’approbation](README.md), distinct de **Deuxième approbation** et de l’[Historique de l’approbation](approval-history.md) ; l’activation de l’un n’active pas les autres.

## Activer le cachet

1. Ouvrez **Paramètres → Traitement des documents → Types de documents**.
2. Sur la carte du type de document, par exemple **Facture**, sélectionnez l’**icône d’engrenage** pour ouvrir **Plus de paramètres**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-document-type-card-fr-20261031.png" alt="Carte du type de document Facture avec l’icône d’engrenage qui ouvre Plus de paramètres"><figcaption><p>L’icône d’engrenage sur la carte du type de document ouvre Plus de paramètres.</p></figcaption></figure>

3. Développez **Approbation et rejet** et activez **Cachet d’approbation**. L’interrupteur se trouve à côté de **Approuver avant l’exportation**, **Deuxième approbation** et **Historique de l’approbation**. Le paramètre est enregistré dès que vous changez l’interrupteur et ne s’applique qu’à ce type de document.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-approval-stamp-panel-fr-20261031.png" alt="Carte Approbation et rejet avec l’interrupteur Cachet d’approbation à côté des autres options d’approbation"><figcaption><p>La carte Approbation et rejet. Le Cachet d’approbation est affiché désactivé ici.</p></figcaption></figure>

Le cachet est placé lorsqu’un document est approuvé ; il n’apparaît donc que pour les documents qui passent par une étape d’approbation.

## Que vérifier

* Approuvez un document de test de ce type avec un compte autorisé, rouvrez-le et vérifiez que le cachet affiche le nom et la date attendus.
* Si votre processus télécharge ou exporte le document en PDF, vérifiez aussi ce fichier, car c’est le PDF utilisé par votre flux qui détermine si le cachet y est visible.
* Si le cachet est absent, vérifiez le type de document, le statut d’approbation du document et l’interrupteur.

{% hint style="info" %}
Le cachet contient le nom de l’utilisateur qui approuve. Tenez-en compte avant de partager des documents approuvés avec des tiers.
{% endhint %}
