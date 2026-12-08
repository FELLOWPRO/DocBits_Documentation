# Plus de paramètres

## Aperçu

**Plus de paramètres** regroupe les options qui appartiennent à un type de document, par exemple la facture. Un paramètre que vous activez ici s'applique uniquement à ce type de document. La page se compose de cartes repliables, une par thème. Ouvrez une carte pour afficher ses paramètres.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-overview-20261207-fr.png" alt="La page Plus de paramètres du type de document Facture avec onze cartes repliées : Bon de commande, Gérer les mises en page, Règles de validation personnalisées, Règles de transformation, Approbation et rejet, Vérification fiscale Vertex, Validation des factures électroniques, Extraction de table, Validation du montant total, Paramètres d’exportation et Détection des doublons"><figcaption><p>Les cartes de la page Plus de paramètres pour la Facture, toutes repliées.</p></figcaption></figure>

## Comment accéder

1. Naviguez vers **Paramètres** → **Traitement des documents** → **Types de documents**.
2. Sur la carte du type de document, sélectionnez l'**icône d'engrenage** (**Plus de paramètres**).

Le fil d'Ariane en haut de la page affiche le chemin vers **Plus de paramètres**. Les cartes affichées dépendent du type de document : **Vérification fiscale Vertex** et **Validation des factures électroniques** n'apparaissent que pour la facture, **Validation du montant total** pour la facture, la confirmation de commande, l'avoir et les commandes clients, et les interrupteurs supplémentaires de **Détection des doublons** uniquement pour la facture. Les liens **Gérer les règles de validation** et **Gérer les règles de transformation** n'apparaissent que lorsque l'interrupteur correspondant est activé. L'assistant de paramètres, à droite de la page, explique les paramètres de la carte ouverte.

| Carte | Ce que vous y définissez |
| ----- | ------------------------ |
| Bon de commande | Correspondance des BC, tolérances, exportation des lignes de BC, numéros d'articles des fournisseurs |
| Gérer les mises en page | Interrupteur pour l'aperçu Gérer les mises en page |
| Règles de validation personnalisées | Vos propres règles de validation pour ce type de document |
| Règles de transformation | Règles qui lisent une valeur, la modifient par étapes et la réécrivent |
| Approbation et rejet | Flux d'approbation et formulaires En révision et Rejet |
| [Vérification fiscale Vertex](vertex-tax-verification.md) | Concevoir le formulaire de la vérification fiscale Vertex |
| Validation des factures électroniques | Validation des factures XRechnung, ZUGFeRD et Factur-X |
| Extraction de table | Ignorer la validation des tableaux extraits |
| [Validation du montant total](total-amount-validation.md) | Tolérance pour le contrôle du montant total |
| Paramètres d'exportation | Plusieurs configurations d'exportation, format PDF, exportation alternative |
| Détection des doublons | Détecter et bloquer les documents en double |

## Bon de commande

La carte **Bon de commande** (**Appariement et validation des bons de commande**) contrôle comment les documents de ce type sont appariés aux bons de commande.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-card-20261207-fr.png" alt="La carte Bon de commande ouverte avec les interrupteurs Bon de commande, Correspondance des commandes côté serveur avec Configurer les règles de correspondance des commandes d’achat, Table PO dans le générateur de mise en page, Vérification automatique des mises à jour de l’OP, Lignes PO compatibles uniquement, Autoriser le paiement anticipé avant la réception des marchandises et les paramètres de tolérance"><figcaption><p>La carte Bon de commande avec ses options.</p></figcaption></figure>

* [**Bon de commande**](purchase-order/purchase-order.md) : Bascule si le document doit être traité dans l'écran de correspondance des bons de commande. Vous pouvez également spécifier sur quelle quantité la correspondance doit être basée.
* [**Correspondance des commandes côté serveur**](purchase-order/purchase-order-matching-rules.md) : Effectue la correspondance avec l'ensemble de règles configurable. **Configurer les règles de correspondance des commandes d'achat** ouvre la [page des règles](purchase-order/purchase-order-matching-rules.md).
* [**Table PO dans le générateur de mise en page**](purchase-order/po-table-in-layout-builder.md) : Permet l'inclusion de tables de bon de commande dans le générateur de mise en page pour des mises en page de documents personnalisées.
* [**Vérification automatique des mises à jour de l'OP**](purchase-order/auto-check-for-po-updates.md) : Affiche un indicateur visuel dans l'écran de correspondance des bons de commande lorsqu'un bon de commande a été mis à jour, incitant les utilisateurs à actualiser.
* **Mise à jour automatique des données de la commande** : Met automatiquement à jour les données de la commande lorsque de nouvelles données sont disponibles. Cet interrupteur appartient à **Vérification automatique des mises à jour de l'OP**.
* [**Statut de la ligne de commande consommée**](purchase-order/consumed-po-line-status.md) : Applique un code couleur aux lignes de bon de commande dans l'écran de correspondance.
* [**Calculer le prix unitaire de la commande**](purchase-order/calculate-po-unit-price.md) : Calcule le prix unitaire de la commande en utilisant le montant net et la quantité, au lieu de l'extraire.
* [**Seulement les lignes de commande appariables**](purchase-order/purchase-order.md) : Ne charge que les lignes de bon de commande qui peuvent encore être appariées. Les utilisateurs peuvent afficher toutes les lignes dans l'écran de correspondance des BC. L'interrupteur apparaît lorsque **Bon de commande** et **Correspondance des commandes côté serveur** sont activés, et il n'a aucun effet tant que **Exporter les lignes de bon de commande non assorties** ou **Autoriser le paiement anticipé avant la réception des marchandises** est activé, car ceux-ci nécessitent toutes les lignes de bon de commande.
* [**Autoriser le paiement anticipé avant la réception des marchandises**](purchase-order/purchase-order.md#pre-payment-before-goods-receipt) : Apparie une facture à la quantité commandée au lieu de la quantité reçue. Il n'apparaît que pour la facture, avec **Bon de commande** activé et la quantité appariée **Quantité reçue**.
* [**Exporter la quantité dans l'unité de mesure de base**](purchase-order/export-quantity-in-base-unit-of-measure.md) : Convertit la quantité exportée et le prix unitaire des lignes appariées dans l'unité de mesure de base de la ligne de bon de commande.
* [**Exporter les lignes de bon de commande non assorties**](purchase-order/export-not-matched-po-lines.md) : Lorsqu'il est désactivé, seules les lignes appariées sont exportées. Lorsqu'il est activé, toutes les lignes de bon de commande sont exportées, même si elles ne sont pas appariées.
* **Ignorer les lignes déjà appariées** : Ignore les lignes qui ont déjà été appariées lors d'un nouveau processus de correspondance.
* [**Mettre à jour le statut du bon de commande du document**](purchase-order/update-document-purchase-order-status.md) : Met à jour la colonne État de la commande sur le tableau de bord chaque fois que le statut du bon de commande change.
* [**Autoriser l'exportation automatique pour les lignes de commande non comparables**, **Correspondance automatique et exportation visibles pour** et **Utilisez le montant net des lignes pour le total correspondant visible à**](purchase-order/auto-match-and-export-options.md) : Déterminent qui voit les raccourcis Correspondance automatique et exportation et quels documents peuvent être exportés automatiquement.

### Voir les règles de correspondance sous forme de diagramme

DocBits peut dessiner l'ensemble de règles de correspondance des BC actif sous forme d'organigramme, afin que vous voyiez dans quel ordre les règles sont essayées et où la correspondance s'arrête. Activez **Correspondance des commandes côté serveur**, cliquez sur **Configurer les règles de correspondance des commandes d'achat**, puis sur **Ensemble de règles sous forme de diagramme**. Le diagramme, ses phases et un exemple détaillé sont décrits sur la page [Règles de Correspondance des Bons de Commande](purchase-order/purchase-order-matching-rules.md#ensemble-de-regles-sous-forme-de-diagramme). Pour le chemin suivi par un seul document, voir [Touchless Intelligence : Diagnostic du rapprochement avec le BC](../../../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Paramètre de tolérance PO

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-tolerance-fr.png" alt="Le bloc Paramètre de tolérance PO avec la tolérance de quantité et de prix unitaire"><figcaption><p>Tolérance pour la quantité et le prix unitaire.</p></figcaption></figure>

Le [**Paramètre de tolérance PO**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) est un interrupteur. Lorsqu'il est activé, vous pouvez définir des niveaux de tolérance pour la quantité et le prix unitaire, afin que de petites divergences ne soient pas signalées comme des incohérences. Pour chaque valeur, vous choisissez le montant et l'unité : soit une **Valeur** absolue, soit un pourcentage (**%**). Un pourcentage doit être compris entre 1 et 100. Le bloc contient aussi le [**Paramètre de tolérance PO supplémentaire**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md#parametre-pour-configurer-les-parametres-de-tolerance-de-commande-dachat-supplementaires) pour le fret, les charges et les taxes, ainsi que les [**PO désactiver statuts**](purchase-order/purchase-order-disable-statuses.md).

{% hint style="info" %}
Lorsque l'interrupteur **Paramètre de tolérance PO** est activé, les tolérances de prix unitaire et de quantité proviennent de ces paramètres du type de document et non de l'ensemble de règles. Le diagramme des règles sur la [page des règles de correspondance des BC](purchase-order/purchase-order-matching-rules.md) affiche une remarque dans ce cas.
{% endhint %}

### Carte des numéros d'articles des fournisseurs

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-fr.png" alt="Le tableau Carte des numéros d'articles des fournisseurs"><figcaption><p>La Carte des numéros d'articles des fournisseurs.</p></figcaption></figure>

La [**Carte des numéros d'articles des fournisseurs**](purchase-order/supplier-item-number-map-admin-documentation.md) associe les numéros d'articles des fournisseurs à vos numéros d'articles internes, afin que les lignes correspondent même lorsque le fournisseur utilise ses propres numéros. Recherchez par colonne pour trouver une entrée.

## Gérer les mises en page, règles de validation personnalisées et règles de transformation

Trois cartes se trouvent directement sous la carte Bon de commande :

* **Gérer les mises en page** active l'aperçu Gérer les mises en page pour ce type de document. Voir le [Gestionnaire de mises en page](../layout-manager/README.md).
* **Règles de validation personnalisées** active vos propres règles de validation. **Gérer les règles de validation** les ouvre. Voir [Règles de validation personnalisées](../custom-validation-rules.md).
* **Règles de transformation** active les règles de transformation. **Gérer les règles de transformation** les ouvre. Voir [Règles de transformation](../transformation-rules/).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-rule-toggles-fr.png" alt="Les cartes Gérer les mises en page, Règles de validation personnalisées et Règles de transformation"><figcaption><p>Les trois cartes avec leurs interrupteurs.</p></figcaption></figure>

## Approbation et rejet

La carte **Approbation et rejet** contient le flux d'approbation et les formulaires que les utilisateurs voient lorsqu'ils examinent ou rejettent un document.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-approval-20261207-fr.png" alt="La carte Approbation et rejet ouverte avec Approuver avant l’exportation activé et les options Approuver avant l’exportation V2, Deuxième approbation avant l’exportation, Cachet d’approbation, Historique de l’approbation, Formulaire de conception en cours d’examen et Concevoir le formulaire de rejet"><figcaption><p>La carte Approbation et rejet, avec Approuver avant l’exportation activé.</p></figcaption></figure>

* **Approuver avant l'exportation** : Les documents doivent être approuvés avant de pouvoir être exportés ; d'ici là, ils attendent un réviseur. **Formulaire d'approbation de conception** ouvre le **Module de création de mise en page** pour l'écran d'approbation. Assurez-vous que les réviseurs et les autorisations existent avant de l'activer.
* **Approuver avant l'exportation V2** : Active l'Approbation V2, qui prend en charge l'utilisation de champs dynamiques à la place de champs statiques. Il n'apparaît que lorsque **Approuver avant l'exportation** est activé.
* **Deuxième approbation** : Ajoute une couche d'approbation supplémentaire.
* [**Cachet d'approbation**](approval/approval-stamp.md) : Ajoute un cachet au document lorsqu'il est approuvé.
* [**Historique de l'approbation**](approval/approval-history.md) : Affiche l'historique des approbations dans l'écran d'approbation et dans la validation des champs.
* **Formulaire de conception en cours d'examen** : Configure la mise en page du formulaire de révision avec le **Module de création de mise en page**.
* **Concevoir le formulaire de rejet** : Configure la mise en page du formulaire de rejet avec le **Module de création de mise en page**.

Pour le **Module de création de mise en page**, voir le [Gestionnaire de mises en page](../layout-manager/README.md).

## Vérification fiscale Vertex

La carte **Vérification fiscale Vertex** contient **Vérification fiscale du sommet de conception**. Elle ouvre le Module de création de mise en page pour le formulaire que les utilisateurs voient lorsque DocBits compare la taxe du fournisseur à la taxe calculée par Vertex. L'interrupteur **Vertex Tax Integration** se trouve sous **Paramètres → Third-party integrations → Vertex Tax** (la carte **Vertex Tax Integration** sous **Paramètres → Module → Order & Finance** ne fait que renvoyer vers cette page). Voir [Vérification fiscale Vertex](vertex-tax-verification.md) pour l'intégration, le déclencheur **Before Export** ou **Before Approval**, la tolérance et l'écran de résultat.

## Validation des factures électroniques

La carte **Validation des factures électroniques** active la validation des factures électroniques entrantes et vous permet de décider si le fournisseur est informé lorsqu'une facture est rejetée. Utilisez-la lorsque vous recevez des factures électroniques et souhaitez que les factures invalides soient interceptées dès leur arrivée ; l'information du fournisseur est facultative, vérifiez donc que vos fournisseurs doivent recevoir de tels messages avant de l'activer. Voir [Validation des factures électroniques](../../../document-processing/e-documents/validation-rules/README.md).

## Extraction de table

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-table-extraction-fr.png" alt="La carte Extraction de table"><figcaption><p>La carte Extraction de table.</p></figcaption></figure>

* **Ignorer la validation du tableau** : Contourne la validation standard des données de tableau. Lorsque l'interrupteur est activé, le tableau est toujours contrôlé, mais le résultat est toujours considéré comme valide ; les lignes de tableau extraites ne sont donc jamais signalées comme invalides. DocBits n'en devient pas plus rapide. Ignorer la validation réduit la protection contre les lignes mal extraites ; utilisez cette option uniquement pour les types de documents dont le contenu du tableau est contrôlé ailleurs.

## Validation du montant total

La carte **Validation du montant total** définit la rigueur avec laquelle le montant total calculé d'un document est comparé au montant extrait : une correspondance exacte, ou une tolérance sous forme de montant ou de pourcentage. La carte est affichée pour la facture, la confirmation de commande, l'avoir et les commandes clients. Voir [Validation du montant total](total-amount-validation.md).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-total-amount-20261207-fr.png" alt="La carte Validation du montant total ouverte avec l’interrupteur Autoriser une tolérance pour le montant total activé et les champs Différence maximale et Unité"><figcaption><p>La carte Validation du montant total, avec la tolérance activée.</p></figcaption></figure>

## Paramètres d'exportation

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-export-20261207-fr.png" alt="La carte Paramètres d’exportation ouverte avec Exportation multiple, Exporter au format PDF avec la liste Format du fichier d’exportation et Exportation alternative"><figcaption><p>La carte Paramètres d'exportation.</p></figcaption></figure>

* **Exportation multiple** : Autorise plus d'une configuration d'exportation pour le type de document. Désactivé par défaut ; sans lui, une seconde configuration d'exportation pour le même type de document est refusée. Utilisez-le à bon escient : plusieurs configurations qui exportent vers le même ERP peuvent créer des doubles écritures.
* **Exporter au format PDF** : **Format du fichier d'exportation** définit le format PDF utilisé lors de l'exportation des documents, par exemple **Document original**.
* [**Exportation alternative**](purchase-order/alternate-export.md) : Configure une exportation alternative pour un statut de document choisi. Sélectionnez le **Statut** et la **Configuration d'exportation** qui s'exécute pour ce statut, puis activez le paramètre.

## Détection des doublons

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-duplicate-detection-fr.png" alt="La carte Détection des doublons"><figcaption><p>La carte Détection des doublons.</p></figcaption></figure>

La carte contient **Détection des documents en double** avec les champs qui déterminent ce qui compte comme un doublon et l'intervalle dans lequel les documents sont comparés, ainsi que les options **Détection des factures en double**, **Bloquer l'exportation de documents en double** et **Ignorer la file d'attente hors taxes**. Les trois portent une étiquette **Recommandé**. **Ignorer la file d'attente hors taxes** est activé par défaut. Voir [Détection des doublons](duplicate-document-handling.md) pour savoir comment un document signalé est traité.
