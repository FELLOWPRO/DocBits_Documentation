# Mappings d’export pour Infor LN et CSD

Ce guide permet de contrôler le mapping lui-même. Choisissez d’abord l’API de facturation LN ou la voie ION/BOD convenue. Les exemples sont des extraits structurels incomplets, pas des fichiers prêts à charger.

## Mapping de l’API de facturation LN

L’API utilise ExternalInvoiceRegistration. Chaque champ doit figurer dans la liste de sa section et avoir une affectation. SF_ fournit une constante ; HF_ lit l’en-tête DocBits. ITF_, IRF_ et ICF_ affectent taxes, réceptions et coûts. TF_ désigne les données de la ligne préparée.

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency

InvoiceTaxFields=TaxCode,TaxCountry,TaxBaseAmount,TaxAmount
ITF_TaxCode=TF_tax_code
ITF_TaxCountry=TF_tax_country
ITF_TaxBaseAmount=TF_net_amount
ITF_TaxAmount=TF_tax_amount

InvoiceReceipt=invoice_table
InvoiceReceiptFields=Order,OrderPosition,Receipt,ReceiptLine,InvoicedQuantity
IRF_Order=TF_purchase_order
IRF_OrderPosition=TF_line_number
IRF_Receipt=TF_delivery_number
IRF_ReceiptLine=TF_delivery_line
IRF_InvoicedQuantity=TF_quantity

InvoiceCost=cost_lines
InvoiceCostFields=LedgerAccount,Amount,Dimension1
ICF_LedgerAccount=TF_ledger_account
ICF_Amount=TF_amount
ICF_Dimension1=TF_dimension_1
```

Vérifiez société financière, fournisseur, code/pays/base/montant fiscal, références complètes de commande/réception, comptes et dimensions. Confirmez le sens net/brut des montants et les avoirs. Ne recopiez pas les sociétés ou choix de montants d’une autre intégration.

Les archives peuvent contenir TaxSummaryFields/TSF_. La voie décrite utilise InvoiceTaxFields/ITF_ : traitez un ancien fichier comme une migration et contrôlez le payload fiscal obtenu. Un champ affiché ou un HF_ absent de HeaderFields ne prouve pas sa transmission.

## CSD et LN via ION/BOD

Le mapping BOD DocBits et la transformation ION destinataire sont distincts. DocBits émet Sync.CaptureDocument ; la transformation convenue génère le message accepté par l’ERP. Confirmez la voie SupplierInvoice de CSD avec l’administration Infor. Les alias ci-dessous illustrent CaptureDocument, pas le schéma de champs CSD.

```properties
Static_Fields=LogicalID
SFP_LogicalID=SyncCaptureDocumentType\\ApplicationArea\\Sender\\LogicalID
SFV_LogicalID=<DOCBITS_LOGICAL_ID>

Index_Fields=supplier_id,invoice_id,invoice_date,currency,total_amount
IF_COMMON_PATH=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField
IF_Elements=name,value
IFP_name=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField\\Name
IFP_value=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField\\Value
IF_supplier_id=SupplierID
IF_invoice_id=InvoiceNumber
IF_invoice_date=InvoiceDate
IF_currency=Currency
IF_total_amount=TotalAmount
```

### Convenir des champs destinataires

Consignez source DocBits, alias/colonne émis, XPath ou champ API destinataire exact, type, caractère obligatoire et transformation. Vérifiez le paquet ION approuvé. Par exemple :

| Source DocBits | Alias illustratif | Sens à confirmer dans le destinataire |
| --- | --- | --- |
| supplier_id | SupplierID | Fournisseur existant dans la société cible |
| invoice_id / invoice_date | InvoiceNumber / InvoiceDate | Identité de facture et format de date |
| currency / total_amount | Currency / TotalAmount | Devise et sens du montant |
| purchase_order | PurchaseOrder | Référence complète de commande |
| Lignes fiscales et comptables | Colonnes convenues | Code/pays/base/montant fiscal, comptes et dimensions |

Pour les lignes, utilisez Tables, Table_COMMON_PATH, TableColumn_MappedFields/TCP_ et `TN_<table>_TC_<column>`. La transformation destinataire définit les noms ; les alias comptables M3 ne sont pas automatiquement des champs CSD. Le guide BOD décrit les tables et lignes comptables.

L’extrait ne définit pas la facture complète ni toutes ses taxes/lignes et n’est pas une configuration client CSD prête à l’emploi. Logical ID, société, identifiants et versions doivent correspondre à l’environnement.

## Vérifier la sortie réelle

Exportez des factures autorisées hors production avec commande, sans commande si nécessaire et avec plusieurs lignes de taxes si prises en charge. Comparez DocBits, XML émis, transformations et fiche ERP ou rejet. Vérifiez IDM si utilisé. Recherchez une fiche existante avant tout nouvel envoi. Conservez identifiants et mappings clients dans les dossiers protégés ; partagez des exemples neutres.

Pour les conventions et la réception, consultez: [Exemple de mapping LN](ln/example-export-ln/README.md) · [Guide de mapping BOD](creating-a-bod-mapping-file.md) · [Liste de contrôle](integration-checklist.md).
