# Commande d'achat

La section **Bon de commande** permet de définir, pour chaque type de document, comment DocBits le rapproche des commandes d’achat.

Pour trouver les paramètres d'une facture, par exemple :

1. Ouvrez **Paramètres → Types de Documents**.
2. Dans la fiche **Facture**, cliquez sur la roue dentée **Plus de paramètres** en haut à droite.
3. Développez **Bon de commande** pour consulter les options de rapprochement et de validation.

<figure><img src="../../../../../../.gitbook/assets/doc-type-invoice-0101-fr.png" alt="Fiche « Facture » avec la roue dentée « Plus de paramètres » en haut à droite" width="800"><figcaption><p>La roue dentée ouvre les paramètres de ce type de document.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/doc-type-po-0101-fr.png" alt="Section « Bon de commande » repliée avec le sous-titre « Appariement et validation des bons de commande »" width="800"><figcaption><p>Cliquez sur « Bon de commande » pour afficher les options de rapprochement.</p></figcaption></figure>

Commencez par les règles d'appariement et les tolérances, puis ajustez le comportement autour de l'appariement et de l'export :

* [Règles de Correspondance des Bons de Commande](purchase-order-matching-rules.md) et [Paramètres de tolérance de commande d'achat / Tolérance de commande d'achat supplémentaire](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) définissent la manière dont les lignes de facture et de commande sont comparées.
* [Options de correspondance automatique et d'exportation](auto-match-and-export-options.md), [Export des lignes de commande non appariées](export-not-matched-po-lines.md) et [Exportation alternative](alternate-export.md) couvrent ce qui se passe après un appariement.
* [Quantité exportée dans l'unité de mesure de base](export-quantity-in-base-unit-of-measure.md) convertit la quantité et le prix unitaire exportés dans l'unité de mesure de base, pour l'export vers Infor ERP / SAP.
* [Tableau PO dans le Constructeur de Mise en Page](po-table-in-layout-builder.md), [Statut de la ligne de commande PO consommée](consumed-po-line-status.md) et [Calculer le prix unitaire de la commande](calculate-po-unit-price.md) modifient ce que les utilisateurs voient dans la vue d'appariement.
* [Vérification automatique des mises à jour de CA](auto-check-for-po-updates.md), [Statuts de commande exclus du rapprochement](purchase-order-disable-statuses.md) et [Mettre à jour le statut de la commande d'achat du document](update-document-purchase-order-status.md) contrôlent la manière dont les données et les statuts de commande restent à jour.
* [Carte des Numéros d'Article Fournisseur - Documentation Administrateur](supplier-item-number-map-admin-documentation.md) et la page générale [Bon de commande](purchase-order.md) apportent un complément de contexte.

Les paramètres peuvent affecter des documents en production. Vérifiez les modifications avec un document de test avant de les enregistrer en production.

Cette vue d'ensemble indique où trouver les paramètres. Elle ne vérifie ni un appariement de commande ni un export terminé.
