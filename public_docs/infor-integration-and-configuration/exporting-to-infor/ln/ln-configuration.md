# Configuration LN

Choisissez d’abord l’interface convenue pour l’environnement LN. Les mappings API et BOD sont différents.

| Voie | Sélection DocBits | Fichiers |
| --- | --- | --- |
| API de facturation LN | **Infor IDM + LN** | Identifiants ION, mapping IDM et mapping LN pour `ExternalInvoiceRegistration`. |
| ION/BOD | **Infor ION** ou **Infor IDM + ION BOD** | Identifiants ION et mapping BOD ; mapping IDM si inclus. |

La voie API LN ne nécessite pas la chaîne de transformations BOD ci-dessous.

## Préparation

Confirmez environnement, sociétés financière/logistique, organisation/sous-organisation, fournisseur existant et champs requis. Obtenez l’[endpoint](../creating-an-ion-api-endpoint.md), les [identifiants ION](../creating-an-ion-api-file.md) et les mappings approuvés. Ne placez pas le fichier `.ionapi` dans Git, les exemples ou les captures partagées.

## Flux ION/BOD

1. Importez et approuvez le paquet convenu dans **ION Desk → Connect → Mappings**.
2. Créez ou sélectionnez le connection point DocBits **IMS via API Gateway**. Utilisez la Logical ID de l’environnement et, pour **ION API Client Id**, la valeur `ci` du fichier autorisé.
3. Configurez les documents sortants dans **Documents**. Le flux `Sync.CaptureDocument` exige ce document à la source.
4. Créez un **Document Flow** avec DocBits, les transformations et le connection point LN de la bonne société.
5. Vérifiez entrées, sorties et subscriptions. Un schéma documenté suit `Sync.CaptureDocument → Load.SupplierInvoice → Process.SupplierInvoice` ; les noms et étapes exacts dépendent du paquet approuvé.
6. Si `Acknowledge.SupplierInvoice` revient, configurez et testez le destinataire DocBits et la corrélation. Ne supposez pas l’existence d’un retour.
7. Validez les destinations avec l’administration Infor et activez le flux de test.

## DocBits et mapping API

Dans **Paramètres → Traitement des documents → Export**, créez ou modifiez la configuration, choisissez document/sous-organisation et **Infor** avec le type convenu. Chargez les fichiers du tableau et vérifiez environnement et société avant d’enregistrer.

L’[exemple de mapping LN](example-export-ln/README.md) décrit en-têtes, taxes, réceptions et coûts. Cet extrait est incomplet et ne doit pas être chargé comme configuration :

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency
```

Contrôlez les taxes dans les données réellement envoyées ; voir [codes fiscaux LN](export-tax-codes-to-ln.md). Appliquez la [liste de contrôle](../integration-checklist.md) avant la production. Cette configuration de factures ne crée pas de fournisseurs depuis le portail.

**Comment vérifier la configuration LN ?** · [Infor et export](../../../practice/50-cases.md#set-7)
