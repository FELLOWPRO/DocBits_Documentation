# Mappages EDI

Les pages de mappage EDI sont des tableaux de référence. Chaque ligne nomme un champ DocBits, l’élément EDI (segment et position, par exemple `BIG02`) qui fournit généralement sa valeur, et une courte description. Les lignes marquées « pas encore mappé » n’ont aucun élément source dans la référence. Utilisez les tableaux lorsque vous préparez ou révisez la transformation et les chemins d’extraction d’un type de document EDI ; voir les [paramètres EDI](../README.md) pour savoir comment l’EDI est configuré.

Pour trouver la hiérarchie des mappages dans l’application actuelle :

1. Ouvrez **Paramètres → Traitement des documents → Types de documents** et repérez le type de document que vous utilisez pour le document électronique, par exemple **Facture**.
2. Sélectionnez **E-Doc** dans la carte de ce type de document. La vue suivante regroupe les parties de mappage disponibles par format de document électronique.
3. Repérez **EDI** dans la liste des formats et développez le groupe. La hiérarchie illustrée contient **Descripteur de structure**, **Transformation**, **Aperçu** et **Chemins d’extraction**. Les colonnes indiquent le nom, le statut, le type, la version et la date de dernière modification de chaque partie.

<figure><img src="../../../../../../../.gitbook/assets/dbdc569-invoice-card-native-fr-20261103.png" alt="Carte du type de document Facture avec le lien E-Doc dans son pied"><figcaption><p>Sélectionnez E-Doc sur la carte du type de document concerné. Cet exemple utilise Facture.</p></figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/site-all-edi-list-fr.png" alt="Format EDI existant avec ses quatre attributs configurés."><figcaption><p>Le groupe EDI développé. La colonne Statut indique si un fichier est la version par défaut (Default) ou une version personnalisée (Custom) de votre organisation.</p></figcaption></figure>

Ouvrez la page correspondant au type de message avec lequel vous travaillez :

* [Mappage EDI 810 (Facture)](edi-810-invoice-mapping.md)
* [Mappage EDI 850 (Bon de commande)](edi-850-purchase-order-mapping.md)
* [Mappage EDI 855 (Accusé de réception de bon de commande)](edi-855-purchase-order-acknowledgement-mapping.md)
* [Mappage EDI 856 (Avis d'expédition)](edi-856-advance-shipment-notice-mapping.md)

Les tableaux sont indicatifs. Comparez chaque mappage au guide d’implémentation de votre partenaire et testez-le avec un fichier représentatif avant de vous y fier.
