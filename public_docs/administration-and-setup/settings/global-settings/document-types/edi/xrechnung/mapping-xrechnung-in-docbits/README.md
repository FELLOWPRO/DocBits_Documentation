# Mappage de XRechnung dans DocBits

Cette page indique quels éléments XRechnung DocBits lit dans quels champs DocBits dans la configuration standard. Utilisez-la pour comprendre pourquoi une valeur est absente ou erronée sur une facture XRechnung, et pour décider si vous devez modifier le mappage. Pour l’administration E-Doc elle-même (Transformation, Preview, Extraction Paths), voir [Configuration de XRechnung](../configuration.md).

**Où le trouver :** **Paramètres → Traitement des documents → Types de documents → Facture → E-Doc**, puis ouvrez le format XRECHNUNG de votre version sous **Allemagne**. L’étape **Extraction Paths** contient ce mappage : à gauche l’ID du champ DocBits, à droite le chemin dans le XML transformé.

## Fonctionnement du mappage

XRechnung existe en deux syntaxes XML : **CII** (Cross Industry Invoice) et **UBL** (Universal Business Language). DocBits prend en charge les deux pour toutes les versions listées (voir le [guide Allemagne](../../supported-electronic-documents/germany.md)). La Transformation standard convertit le XML entrant en une structure que lisent les Extraction Paths. Après l’extraction, les valeurs passent par la validation puis, de là, vers l’export ERP (par exemple Infor ERP / SAP).

* **Types de documents :** la facture et l’avoir utilisent le même mappage ; voir ci-dessous comment DocBits les distingue.
* **ID de champs :** les noms de champs des tableaux sont les ID de champs DocBits de la configuration standard. Si vous avez renommé ou ajouté des champs, vérifiez les ID sous **Paramètres → Traitement des documents → Types de documents → Facture → Champs**.
* **Non listé signifie non rempli :** les champs DocBits qui ne figurent pas dans les tableaux ci-dessous (par exemple `due_date`, `charges`, `payment_method` ou les champs personnalisés) ne sont pas remplis à partir de XRechnung dans la configuration standard. Vous pouvez les ajouter dans un brouillon des Extraction Paths.

## Comment la facture et l’avoir sont distingués

DocBits ne lit pas `invoice_type` par une simple recherche de chemin. La Transformation par défaut remplace le code numérique UN/CEFACT 1001 de l’élément source `TypeCode` par un libellé lisible :

| `TypeCode` source | Signification UNCL 1001 | `invoice_type` DocBits |
|---|---|---|
| `381` | Avoir | **Credit Note** |
| `261` | Avoir auto-facturé | **Credit Note** |
| `380`, `383`, `384`, `386`, `389`, `325`, toute autre valeur | Facture / note de débit / proforma / etc. | **Invoice** |

La substitution s’applique à :

- **Variante CII** : `<ram:ExchangedDocument><ram:TypeCode>`
- **Variante UBL** : `<cbc:InvoiceTypeCode>` (profil facture) ou `<cbc:CreditNoteTypeCode>` (profil avoir)

`invoice_sub_type` n’est pas renseigné pour XRechnung. Pour le comportement des sous-types, voir la [vue d’ensemble ZUGFeRD](../../zugferd/README.md).

## Mappage CII : champs d’en-tête

| Champ DocBits | Élément XRechnung CII | Description |
| --- | --- | --- |
| `supplier_id` | `<ram:SellerTradeParty><ram:ID>` | Numéro d’identification du fournisseur. |
| `supplier_name` | `<ram:SellerTradeParty><ram:Name>` | Nom du fournisseur. |
| `supplier_address` | `<ram:SellerTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Première ligne d’adresse du fournisseur. |
| `supplier_tax_id` | `<ram:SellerTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Numéro d’identification fiscale du fournisseur. |
| `company_id` | `<ram:InvoiceeTradeParty><ram:ID>` | Numéro d’identification de l’entreprise. |
| `company_name` | `<ram:InvoiceeTradeParty><ram:Name>` | Nom de l’entreprise. |
| `company_street` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Première ligne d’adresse de l’entreprise. |
| `company_plz` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:PostcodeCode>` | Code postal de l’entreprise. |
| `company_vat` | `<ram:InvoiceeTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Numéro de TVA de l’entreprise. |
| `invoice_id` | `<rsm:ExchangedDocument><ram:ID>` | Numéro d’identification de la facture. |
| `invoice_date` | `<ram:IssueDateTime><ram:DateTimeString>` | Date d’émission de la facture. |
| `delivery_date` | `<ram:ApplicableHeaderTradeDelivery><ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime><ram:DateTimeString>` | Date de livraison effective. |
| `supplier_iban` | `<ram:PayeePartyCreditorFinancialAccount><ram:IBANID>` | IBAN du fournisseur. |
| `payment_terms` | `<ram:SpecifiedTradePaymentTerms><ram:Description>` | Description des conditions de paiement. |
| `purchase_order` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Référence à la commande. |
| `currency` | `<ram:InvoiceCurrencyCode>` | Devise utilisée dans la facture. |
| `net_amount` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Montant net avant taxe. |
| `tax_amount` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Montant de la taxe. |
| `tax_rate` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Taux de TVA appliqué. |
| `net_amount_2` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Montant net avant taxe. |
| `tax_amount_2` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Montant de la taxe. |
| `tax_rate_2` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Taux de TVA appliqué. |
| `total_net_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxBasisTotalAmount>` | Montant net total avant taxe. |
| `total_tax_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxTotalAmount>` | Montant total de la taxe. |
| `total_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:GrandTotalAmount>` | Montant total de la facture. |
| `buyer_id` | `<ram:BuyerTradeParty><ram:ID>` | Numéro d’identification de l’acheteur. |
| `buyer_name` | `<ram:BuyerTradeParty><ram:Name>` | Nom de l’acheteur. |

## Mappage CII : lignes de facture

Les champs de ligne remplissent les colonnes du tableau de la facture.

| Champ DocBits | Élément XRechnung CII | Description |
| --- | --- | --- |
| `POSITION` | `<ram:AssociatedDocumentLineDocument><ram:LineID>` | Numéro de position de la ligne dans la facture. |
| `PURCHASE_ORDER` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Référence de la commande. |
| `ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:SellerAssignedID>` | Numéro d’article attribué par le vendeur. |
| `SUPPLIER_ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:GlobalID>` | Numéro d’article global attribué par le fournisseur. |
| `DESCRIPTION` | `<ram:SpecifiedTradeProduct><ram:Name>` | Description de l’article. |
| `QUANTITY` | `<ram:SpecifiedLineTradeDelivery><ram:BilledQuantity>` | Quantité d’articles facturée. |
| `UNIT` | `<ram:BilledQuantity>unitCode` | Unité de mesure de la quantité. |
| `UNIT_PRICE` | `<ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>` | Prix unitaire de l’article. |
| `VAT` | `<ram:SpecifiedLineTradeSettlement><ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Taux de TVA appliqué à la ligne. |
| `TOTAL_AMOUNT` | `<ram:SpecifiedLineTradeSettlement><ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>` | Montant total de la ligne. |

## Mappage UBL

Les variantes UBL de XRechnung sont prises en charge pour l’aperçu, l’extraction des champs et la transformation (voir les pages de versions dans le [guide Allemagne](../../supported-electronic-documents/germany.md)). Leurs éléments diffèrent de ceux de CII ci-dessus (par exemple `cac:AccountingSupplierParty` au lieu de `ram:SellerTradeParty`). Le mappage UBL champ par champ fait partie des Extraction Paths de chaque format UBL dans E-Doc ; ouvrez-les pour voir les chemins exacts de votre version.

## Règles effectivement utilisées et activation

Si un avoir électronique apparaît comme Facture, suivez le [guide de dépannage de la classification](../../credit-note-recognized-as-invoice.md). Il couvre la source personnalisée ou par défaut effectivement utilisée, les codes de type, les Extraction Paths et l’activation en toute sécurité. Les modifications sont d’abord enregistrées comme brouillon ; testez le brouillon avec un document représentatif et activez-le avec la coche.
