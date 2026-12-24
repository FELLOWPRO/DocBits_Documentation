# Éléments de ligne dans l'exportation

Ce qu'il advient du tableau des éléments de ligne lorsqu'un document est approuvé et exporté dépend de la méthode d'exportation. Cette page explique quelles colonnes quittent DocBits, lesquelles sont obligatoires, et pourquoi une exportation peut contenir moins de lignes que l'écran de validation.

## Deux types d'exportation

Les noms de méthodes d'exportation du tableau sont les identifiants techniques des types d'exportation que vous configurez sous [Exportation](.). Les méthodes JSON/XML (webhook, SFTP) envoient le tableau tel quel. Les méthodes Infor envoient ce que DocBits en déduit pour l'ERP.

| Méthode d'exportation | Ce qui est envoyé pour le tableau |
|---|---|
| **webhook**, **watcher**, **sftp**, **infor_sftp** (JSON / XML) | Le tableau tel qu'il apparaît sur l'écran de validation : chaque [colonne de tableau](../../global-settings/document-types/table-columns/README.md) non masquée de chaque ligne, avec la valeur, la valeur formatée et le niveau de confiance. |
| **infor-m3-cloud**, **infor-m3-toml-cloud**, **infor-idm-***, **infor-gls840-onpremise**, **infor-m3-oc-charges-onpremise** (BOD Infor ERP / SAP) | Pas le tableau brut. DocBits en construit des **lignes de réception** et des **lignes de coût** (voir ci-dessous) et les mappe sur les champs du BOD avec le mappage configuré sous [Exportation vers INFOR](../../../../infor-integration-and-configuration/exporting-to-infor/README.md). |

## Lignes de réception et lignes de coût (exportations Infor)

Une ligne de facture ERP est soit une **ligne de réception**, qui solde une réception de bon de commande, soit une **ligne de coût**, qui impute un montant à un compte du grand livre avec des dimensions. DocBits décide pour chaque ligne de facture :

* Les **lignes de réception** proviennent de la **correspondance de bon de commande**. Chaque ligne de facture qui a été rapprochée d'une ligne de bon de commande (Tableau de bord → Correspondance de bon de commande, ou automatiquement avec la *correspondance automatique de bon de commande*) devient une ligne de réception portant le numéro de bon de commande, la ligne de bon de commande, la ligne de réception ainsi que la quantité et le montant rapprochés. Une facture sans correspondance de bon de commande n'a **aucune ligne de réception** ; l'aperçu d'exportation affiche alors `receipt_lines: []`, ce qui est correct et non un bug.
* Les **lignes de coût** proviennent de l'**enregistrement comptable** que crée l'étape de comptabilité analytique (ou la comptabilité automatique) : compte du grand livre, dimensions, montant, quantité par ligne. Une facture sans enregistrement comptable n'a pas de lignes de coût.
* Les **lignes de taxe** sont construites à partir des montants de taxe de l'en-tête, pas à partir du tableau.

Pour les exportations Infor, le tableau des éléments de ligne est donc l'*entrée* de la correspondance de bon de commande et de la comptabilité ; ce que l'ERP reçoit est le résultat de ces deux étapes. Une ligne qui n'est ni rapprochée d'un bon de commande ni comptabilisée n'atteint pas l'ERP.

{% hint style="warning" %}
Pour que la correspondance de bon de commande fonctionne, le tableau doit comporter les colonnes par défaut **item number, unit price, quantity and total amount**. Si l'une d'elles est masquée, l'écran de validation affiche *Line Item Table is missing Mandatory column for PO* et aucune ligne de réception ne peut être construite.
{% endhint %}

## Colonnes obligatoires et boîte de dialogue d'approbation

Avant qu'un document puisse être approuvé, DocBits contrôle le tableau :

1. Chaque colonne marquée **Is Required** (**Settings → Document Types → Table Columns**) doit avoir une valeur dans chaque ligne.
2. Chaque ligne doit passer le **contrôle du total de ligne** : `total = quantity × unit price + charges − discount`, dans la tolérance autorisée. Les règles de validation fournies autorisent un écart de 0,02 ; le contrôle intégré, utilisé lorsque les règles de validation sont désactivées, autorise 0,05 par défaut. Les lignes en échec sont marquées ; le message indique la valeur attendue et la valeur réelle.
3. La **somme des totaux de ligne** est comparée au montant net de l'en-tête. Un écart déclenche un avertissement, qui retient le document jusqu'à ce que vous sélectionniez **Reconnaître**.

La boîte de dialogue d'approbation liste ce qui manque encore. Avec **Ignorer la validation du tableau** (Types de documents → Plus de paramètres), un administrateur peut faire traiter le tableau d'un type de document comme valide ; les totaux de ligne et les colonnes obligatoires ne bloquent alors plus le document, mais leurs messages peuvent toujours apparaître dans les lignes. Les contrôles d'en-tête restent actifs.

Détail des messages : [Dépannage de l'extraction de table](../../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md), section « Messages sur le tableau ».

## Tableau vide

* Les **exportations JSON / XML** omettent un tableau sans lignes. Si le document n'a pas d'autre tableau, le JSON standard contient `tables: []`. Le système destinataire doit savoir traiter l'absence de tableau.
* Les **exportations Infor** sans lignes de réception ni lignes de coût n'envoient que l'en-tête et les lignes de taxe. La plupart des ERP rejettent une facture sans lignes : configurez la comptabilité automatique ou une ligne de coût par défaut pour ces types de document, ou dirigez-les vers une autre exportation.
* Un type de document **sans tableau** (aucun tableau configuré) n'envoie jamais de données de lignes ; c'est le comportement attendu pour des types de document tels que les confirmations de commande, rapprochées au niveau de l'en-tête.

## Vérifier avant d'approuver

Si l'ERP signale des lignes manquantes, vérifiez d'abord les deux données d'entrée : la ligne de facture a-t-elle été rapprochée d'une ligne de commande, ou existe-t-il un enregistrement comptable pour elle ? Le support ou votre partenaire DocBits peut aussi lire l'aperçu d'exportation du document.

Pour les partenaires disposant d'un accès API ou MCP : l'outil MCP `get_export_preview(doc_id)` renvoie un résumé. Ce n'est pas le fichier envoyé à l'ERP.

| Partie de l'aperçu | Contenu |
| --- | --- |
| `fields` | Les champs d'en-tête avec valeur et valeur formatée |
| `invoice_data` → `receipt_lines`, `line_charges`, `tax_lines` | Remplis uniquement à partir des lignes de facture rapprochées d'un bon de commande. Sans rapprochement, les trois sont vides. |
| `invoice_data` → `header_charges` | Les frais au niveau de l'en-tête issus du rapprochement avec le bon de commande |
| `invoice_data` → `cost_lines` | La clé est présente, mais toujours vide pour la facture. DocBits construit les lignes de coût à partir de l'enregistrement comptable pendant l'exportation. |
| `debit_note_data`, `credit_note_data` | La même structure pour les notes de débit et les avoirs. Ici, `cost_lines` peut être rempli avec les écarts issus du rapprochement. |

Des `cost_lines` vides dans l'aperçu ne prouvent donc pas que l'enregistrement comptable manque, et des `tax_lines` vides ne prouvent pas que l'exportation ne contient aucune ligne de taxe. L'aperçu n'a pas d'entrée `tables`. Pour les exportations JSON ou XML, lisez le tableau avec `get_extracted_tables(doc_id)`.

## Pages associées

* [Exportation](.) : configurations et méthodes d'exportation
* [Colonnes de Tableau](../../global-settings/document-types/table-columns/README.md)
* [Exportation vers INFOR](../../../../infor-integration-and-configuration/exporting-to-infor/README.md) : mappages des champs BOD pour les lignes de réception, de coût et de taxe
