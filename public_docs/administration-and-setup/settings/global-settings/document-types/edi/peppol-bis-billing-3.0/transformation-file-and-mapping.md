# Fichier de transformation et mappage

## Objet

La transformation lit un fichier XML PEPPOL BIS Billing 3.0, en extrait les détails de la facture, les informations sur le fournisseur, les montants et les dates, et les enregistre dans une arborescence XML structurée. Les chemins d’extraction et l’aperçu utilisent ensuite cette arborescence. Cette page indique quel élément source aboutit où, et comment restaurer ou modifier le fichier de transformation.

## Aperçu

* **Fichier source :** l’entrée est un fichier XML PEPPOL conforme à la norme PEPPOL BIS Billing 3.0.
* **Processus d’extraction :** la transformation effectue une série d’étapes pour lire, analyser et extraire des éléments clés tels que les détails de la facture, les informations sur le fournisseur, les montants et les dates.
* **Sortie :** les données extraites sont stockées dans un format structuré, dans un autre fichier XML.

## Quand la modifier

La transformation standard couvre la facture Peppol habituelle. Ne la modifiez que si une valeur dont vous avez besoin n’est pas extraite, ou est extraite du mauvais élément. Sans modification, rien n’est à faire sur cette page.

## Ouvrir la transformation

1. Allez dans **Paramètres → Traitement des documents → Types de documents → Invoice → E-Doc**.
2. Ouvrez le format **PEPPOL BIS 3.0** et sélectionnez **Transformation**.

## Modifier ou restaurer la transformation

1. Créez un brouillon avec l’**icône en forme de crayon** sur la version active. La version active reste intacte.
2. Modifiez le brouillon, ou remplacez son contenu par le fichier standard du téléchargement ci-dessous.
3. Testez le brouillon avec le panneau de test **Aperçu** et une facture Peppol représentative. Vérifiez les champs clés (numéro de facture, montants, taxe, fournisseur).
4. Activez le brouillon avec la **coche**.

{% hint style="warning" %}
Après l’activation, la transformation s’applique à toutes les futures factures Peppol de votre organisation. Si vous renommez ou ajoutez des éléments dans la transformation, mettez à jour les chemins d’extraction et l’aperçu avec les nouveaux noms d’éléments, sinon des champs resteront vides.
{% endhint %}

## Télécharger le fichier de transformation standard

Ce fichier contient la logique de transformation XML PEPPOL pour extraire les données et les enregistrer dans un autre fichier XML. Si votre fichier actuel pose problème ou devient inutilisable, téléchargez cette version de sauvegarde et utilisez-la comme contenu d’un nouveau brouillon (voir ci-dessus) pour restaurer le comportement standard.

{% file src="../../../../../../.gitbook/assets/Transformation.xslt" %}

## Mappage

Les listes ci-dessous indiquent, pour chaque élément source, la cible dans le XML structuré et si l’élément peut apparaître plusieurs fois.

<details>

<summary>Mappage des informations de l'AccountingSupplierParty</summary>



* **Adresse électronique du fournisseur**
  * **Source** : `//AccountingSupplierParty/Party/EndpointID/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><ELECTRONIC_ADDRESS>`
  * **Peut apparaître plusieurs fois** : Non.
* **ID du schéma de l'adresse électronique du fournisseur**
  * **Source** : `//AccountingSupplierParty/Party/EndpointID/@schemeID`
  * **Mappé sur** : `<INVOICE><SUPPLIER><ELECTRONIC_ADDRESS_SCHEME_ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **Identification du fournisseur**
  * **Source** :`//AccountingSupplierParty/Party/PartyIdentification/ID/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><PARTYIDENTIFICATION><ID>`
  * **Peut apparaître plusieurs fois** : Chaque élément `<PartyIdentification>` sous `Supplier` sera extrait.
* **ID du schéma d'identification du fournisseur**
  * **Source** :`//AccountingSupplierParty/Party/PartyIdentification/ID/@schemeID`
  * **Mappé sur** : `<INVOICE><SUPPLIER><PARTYIDENTIFICATION><ID_SCHEME_ID>`
  * **Peut apparaître plusieurs fois** : Chaque élément `<PartyIdentification>` aura son ID de schéma correspondant.
* **Nom du fournisseur**
  * **Source** : `//AccountingSupplierParty/Party/PartyName/Name/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><NAME>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ligne d'adresse du fournisseur 1**
  * **Source** :`//AccountingSupplierParty/Party/PostalAddress/StreetName/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><ADDRESS_LINE_1>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ligne d'adresse du fournisseur 2**
  * **Source** :`//AccountingSupplierParty/Party/PostalAddress/AdditionalStreetName/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><ADDRESS_LINE_2>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ligne d'adresse du fournisseur 3**
  * **Source** :`//AccountingSupplierParty/Party/PostalAddress/AddressLine/Line/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><ADDRESS_LINE_3>`
  * **Peut apparaître plusieurs fois** : Non.
* **ID de TVA du fournisseur**
  * **Source** :`//AccountingSupplierParty/Party/PartyTaxScheme/CompanyID/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><VAT_ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **Schéma fiscal du fournisseur**
  * **Source** :`//AccountingSupplierParty/Party/PartyTaxScheme/TaxScheme/ID/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><TAX_SCHEME>`
  * **Peut apparaître plusieurs fois** : Non.
* **Nom légal du fournisseur**
  * **Source** :`//AccountingSupplierParty/Party/PartyLegalEntity/RegistrationName/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><LEGAL_NAME>`
  * **Peut apparaître plusieurs fois** : Non.
* **ID légal du fournisseur**
  * **Source** :`//AccountingSupplierParty/Party/PartyLegalEntity/CompanyID/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><LEGAL_ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **ID du schéma de l'ID légal du fournisseur**
  * **Source** :`//AccountingSupplierParty/Party/PartyLegalEntity/CompanyID/@schemeID`
  * **Mappé sur** : `<INVOICE><SUPPLIER><LEGAL_ID_SCHEME_ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **Forme légale du fournisseur**
  * **Source** :`//AccountingSupplierParty/Party/PartyLegalEntity/CompanyLegalForm/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><LEGAL_FORM>`
  * **Peut apparaître plusieurs fois** : Non.
* **Code postal du fournisseur**
  * **Source** :`//AccountingSupplierParty/Party/PostalAddress/PostalZone/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><POST_CODE>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ville du fournisseur**
  * **Source** :`//AccountingSupplierParty/Party/PostalAddress/CityName/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><CITY>`
  * **Peut apparaître plusieurs fois** : Non.
* **Sous-entité pays du fournisseur**
  * **Source** : `//AccountingSupplierParty/Party/PostalAddress/CountrySubentity/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><COUNTRY_SUBENTITY>`
  * **Peut apparaître plusieurs fois** : Non.
* **Code pays du fournisseur**
  * **Source** : `//AccountingSupplierParty/Party/PostalAddress/Country/IdentificationCode/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><COUNTRY_CODE>`
  * **Peut apparaître plusieurs fois** : Non.
* **Nom du contact fournisseur**
  * **Source** : `//AccountingSupplierParty/Party/Contact/Name/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><CONTACT><NAME>`
  * **Peut apparaître plusieurs fois** : Non.
* **Téléphone du contact fournisseur**
  * **Source** : `//AccountingSupplierParty/Party/Contact/Telephone/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><CONTACT><TELEPHONE>`
  * **Peut apparaître plusieurs fois** : Non.
* **E-mail du contact fournisseur**
  * **Source** : `//AccountingSupplierParty/Party/Contact/ElectronicMail/text()`
  * **Mappé sur** : `<INVOICE><SUPPLIER><CONTACT><EMAIL>`
  * **Peut apparaître plusieurs fois** : Non.

</details>

<details>

<summary>Mappage des informations de l'AccountingCustomerParty</summary>



* **Adresse électronique de l'acheteur**
  * **Source** : `//AccountingCustomerParty/Party/EndpointID/text()`
  * **Mappé sur** : `<INVOICE><BUYER><ELECTRONIC_ADDRESS>`
  * **Peut apparaître plusieurs fois** : Non.
* **ID du schéma de l'adresse électronique de l'acheteur**
  * **Source** : `//AccountingCustomerParty/Party/EndpointID/@schemeID`
  * **Mappé sur** : `<INVOICE><BUYER><ELECTRONIC_ADDRESS_SCHEME_ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **Identification de l'acheteur**
  * **Source** : `//AccountingCustomerParty/Party/PartyIdentification/ID/text()`
  * **Mappé sur** : `<INVOICE><BUYER><PARTYIDENTIFICATION><ID>`
  * **Peut apparaître plusieurs fois** : Chaque élément `<PartyIdentification>` sous `Buyer` sera extrait.
* **ID du schéma d'identification de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PartyIdentification/ID/@schemeID`
  * **Mappé sur** : `<INVOICE><BUYER><PARTYIDENTIFICATION><ID_SCHEME_ID>`
  * **Peut apparaître plusieurs fois** : Chaque élément `<PartyIdentification>` aura son ID de schéma correspondant.
* **Nom de l'acheteur**
  * **Source** : `//AccountingCustomerParty/Party/PartyName/Name/text()`
  * **Mappé sur** : `<INVOICE><BUYER><NAME>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ligne d'adresse de l'acheteur 1**
  * **Source** :`//AccountingCustomerParty/Party/PostalAddress/StreetName/text()`
  * **Mappé sur** : `<INVOICE><BUYER><ADDRESS_LINE_1>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ligne d'adresse de l'acheteur 2**
  * **Source** :`//AccountingCustomerParty/Party/PostalAddress/AdditionalStreetName/text()`
  * **Mappé sur** : `<INVOICE><BUYER><ADDRESS_LINE_2>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ligne d'adresse de l'acheteur 3**
  * **Source** :`//AccountingCustomerParty/Party/PostalAddress/AddressLine/Line/text()`
  * **Mappé sur** : `<INVOICE><BUYER><ADDRESS_LINE_3>`
  * **Peut apparaître plusieurs fois** : Non.
* **ID de TVA de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PartyTaxScheme/CompanyID/text()`
  * **Mappé sur** : `<INVOICE><BUYER><VAT_ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **Schéma fiscal de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PartyTaxScheme/TaxScheme/ID/text()`
  * **Mappé sur** : `<INVOICE><BUYER><TAX_SCHEME>`
  * **Peut apparaître plusieurs fois** : Non.
* **Nom légal de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PartyLegalEntity/RegistrationName/text()`
  * **Mappé sur** : `<INVOICE><BUYER><LEGAL_NAME>`
  * **Peut apparaître plusieurs fois** : Non.
* **ID légal de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PartyLegalEntity/CompanyID/text()`
  * **Mappé sur** : `<INVOICE><BUYER><LEGAL_ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **ID du schéma de l'ID légal de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PartyLegalEntity/CompanyID/@schemeID`
  * **Mappé sur** : `<INVOICE><BUYER><LEGAL_ID_SCHEME_ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **Forme légale de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PartyLegalEntity/CompanyLegalForm/text()`
  * **Mappé sur** : `<INVOICE><BUYER><LEGAL_FORM>`
  * **Peut apparaître plusieurs fois** : Non.
* **Code postal de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PostalAddress/PostalZone/text()`
  * **Mappé sur** : `<INVOICE><BUYER><POST_CODE>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ville de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PostalAddress/CityName/text()`
  * **Mappé sur** : `<INVOICE><BUYER><CITY>`
  * **Peut apparaître plusieurs fois** : Non.
* **Sous-entité pays de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PostalAddress/CountrySubentity/text()`
  * **Mappé sur** : `<INVOICE><BUYER><COUNTRY_SUBENTITY>`
  * **Peut apparaître plusieurs fois** : Non.
* **Code pays de l'acheteur**
  * **Source** :`//AccountingCustomerParty/Party/PostalAddress/Country/IdentificationCode/text()`
  * **Mappé sur** : `<INVOICE><BUYER><COUNTRY_CODE>`
  * **Peut apparaître plusieurs fois** : Non.
* **Nom du contact acheteur**
  * **Source** : `//AccountingCustomerParty/Party/Contact/Name/text()`
  * **Mappé sur** : `<INVOICE><BUYER><CONTACT><NAME>`
  * **Peut apparaître plusieurs fois** : Non.
* **Téléphone du contact acheteur**
  * **Source** : `//AccountingCustomerParty/Party/Contact/Telephone/text()`
  * **Mappé sur** : `<INVOICE><BUYER><CONTACT><TELEPHONE>`
  * **Peut apparaître plusieurs fois** : Non.
* **E-mail du contact acheteur**
  * **Source** : `//AccountingCustomerParty/Party/Contact/ElectronicMail/text()`
  * **Mappé sur** : `<INVOICE><BUYER><CONTACT><EMAIL>`
  * **Peut apparaître plusieurs fois** : Non.

</details>

<details>

<summary>Mappage des informations de la PayeeParty</summary>



1. **Identification du bénéficiaire**
   * **Source** : `//PayeeParty/PartyIdentification/ID/text()`
   * **Mappé sur** : `<INVOICE><PAYEE><PARTYIDENTIFICATION><ID>`
   * **Peut apparaître plusieurs fois** : Chaque élément `<PartyIdentification>` sous `PayeeParty` sera extrait.
2. **ID du schéma d'identification du bénéficiaire**
   * **Source** : `//PayeeParty/PartyIdentification/ID/@schemeID`
   * **Mappé sur** : `<INVOICE><PAYEE><PARTYIDENTIFICATION><ID_SCHEME_ID>`
   * **Peut apparaître plusieurs fois** : Chaque élément `<PartyIdentification>` aura son ID de schéma correspondant.
3. **Nom du bénéficiaire**
   * **Source** : `//PayeeParty/PartyName/Name/text()`
   * **Mappé sur** : `<INVOICE><PAYEE><NAME>`
   * **Peut apparaître plusieurs fois** : Non.
4. **ID légal du bénéficiaire**
   * **Source** : `//PayeeParty/PartyLegalEntity/CompanyID/text()`
   * **Mappé sur** : `<INVOICE><PAYEE><LEGAL_ID>`
   * **Peut apparaître plusieurs fois** : Non.
5. **ID du schéma de l'ID légal du bénéficiaire**
   * **Source** : `//PayeeParty/PartyLegalEntity/CompanyID/@schemeID`
   * **Mappé sur** : `<INVOICE><PAYEE><LEGAL_ID_SCHEME_ID>`
   * **Peut apparaître plusieurs fois** : Non.

</details>

<details>

<summary>Mappage des informations de la TaxRepresentativeParty</summary>



* **Nom du représentant fiscal**
  * **Source** : `//TaxRepresentativeParty/PartyName/Name/text()`
  * **Mappé sur** : `<INVOICE><TAX_REPRESENTATIVE_PARTY><NAME>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ligne d'adresse du représentant fiscal 1**
  * **Source** : `//TaxRepresentativeParty/PostalAddress/StreetName/text()`
  * **Mappé sur** : `<INVOICE><TAX_REPRESENTATIVE_PARTY><ADDRESS_LINE_1>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ligne d'adresse du représentant fiscal 2**
  * **Source** :`//TaxRepresentativeParty/PostalAddress/AdditionalStreetName/text()`
  * **Mappé sur** : `<INVOICE><TAX_REPRESENTATIVE_PARTY><ADDRESS_LINE_2>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ligne d'adresse du représentant fiscal 3**
  * **Source** :`//TaxRepresentativeParty/PostalAddress/AddressLine/Line/text()`
  * **Mappé sur** : `<INVOICE><TAX_REPRESENTATIVE_PARTY><ADDRESS_LINE_3>`
  * **Peut apparaître plusieurs fois** : Non.
* **ID de TVA du représentant fiscal**
  * **Source** : `//TaxRepresentativeParty/PartyTaxScheme/CompanyID/text()`
  * **Mappé sur** : `<INVOICE><TAX_REPRESENTATIVE_PARTY><VAT_ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **Schéma fiscal du représentant fiscal**
  * **Source** :`//TaxRepresentativeParty/PartyTaxScheme/TaxScheme/ID/text()`
  * **Mappé sur** : `<INVOICE><TAX_REPRESENTATIVE_PARTY><TAX_SCHEME>`
  * **Peut apparaître plusieurs fois** : Non.
* **Ville du représentant fiscal**
  * **Source** : `//TaxRepresentativeParty/PostalAddress/CityName/text()`
  * **Mappé sur** : `<INVOICE><TAX_REPRESENTATIVE_PARTY><CITY>`
  * **Peut apparaître plusieurs fois** : Non.
* **Code postal du représentant fiscal**
  * **Source** : `//TaxRepresentativeParty/PostalAddress/PostalZone/text()`
  * **Mappé sur** : `<INVOICE><TAX_REPRESENTATIVE_PARTY><POST_CODE>`
  * **Peut apparaître plusieurs fois** : Non.
* **Sous-entité pays du représentant fiscal**
  * **Source** :`//TaxRepresentativeParty/PostalAddress/CountrySubentity/text()`
  * **Mappé sur** : `<INVOICE><TAX_REPRESENTATIVE_PARTY><COUNTRY_SUBENTITY>`
  * **Peut apparaître plusieurs fois** : Non.
* **Code pays du représentant fiscal**
  * **Source** :`//TaxRepresentativeParty/PostalAddress/Country/IdentificationCode/text()`
  * **Mappé sur** : `<INVOICE><TAX_REPRESENTATIVE_PARTY><COUNTRY_CODE>`
  * **Peut apparaître plusieurs fois** : Non.

</details>

<details>

<summary>Informations générales sur la facture</summary>



1. **Type de facture**
   * **Source** : `"Invoice"`
   * **Mappé sur** : `<INVOICE><INVOICE_TYPE>`
   * **Peut apparaître plusieurs fois** : Non.
2. **Sous-type de facture**
   * **Source** : `"Purchase Invoice"`
   * **Mappé sur** : `<INVOICE><INVOICE_SUB_TYPE>`
   * **Peut apparaître plusieurs fois** : Non.
3. **ID de facture**
   * **Source** : `//ID/text()`
   * **Mappé sur** : `<INVOICE><INVOICE_ID>`
   * **Peut apparaître plusieurs fois** : Non.
4. **Code de type de facture**
   * **Source** : `//InvoiceTypeCode/text()`
   * **Mappé sur** : `<INVOICE><INVOICE_TYPE_CODE>`
   * **Peut apparaître plusieurs fois** : Non.
5. **Date de facture**
   * **Source** : `normalize-space(//IssueDate/text())`
   * **Mappé sur** : `<INVOICE><INVOICE_DATE>`
   * **Peut apparaître plusieurs fois** : Non.
   * **Traitement** : Utilise le modèle `DateTimeString` pour le formatage.
6. **Date d'échéance**
   * **Source** : `normalize-space(//DueDate/text())`
   * **Mappé sur** : `<INVOICE><DUE_DATE>`
   * **Peut apparaître plusieurs fois** : Non.
   * **Traitement** : Utilise le modèle `DateTimeString` pour le formatage.
7. **Date de point fiscal**
   * **Source** : `normalize-space(//TaxPointDate/text())`
   * **Mappé sur** : `<INVOICE><TAX_POINT_DATE>`
   * **Peut apparaître plusieurs fois** : Non.
   * **Traitement** : Utilise le modèle `DateTimeString` pour le formatage.
8. **Note de facture**
   * **Source** : `//Note/text()`
   * **Mappé sur** : `<INVOICE><INVOICE_NOTE>`
   * **Peut apparaître plusieurs fois** : Non.
9. **Code devise du document**
   * **Source** : `//DocumentCurrencyCode/text()`
   * **Mappé sur** : `<INVOICE><DOCUMENT_CURRENCY_CODE>`
   * **Peut apparaître plusieurs fois** : Non.
10. **Code devise fiscale**
    * **Source** : `//TaxCurrencyCode/text()`
    * **Mappé sur** : `<INVOICE><TAX_CURRENCY_CODE>`
    * **Peut apparaître plusieurs fois** : Non.
11. **Coût comptable**
    * **Source** : `//AccountingCost/text()`
    * **Mappé sur** : `<INVOICE><ACCOUNTING_COST>`
    * **Peut apparaître plusieurs fois** : Non.
12. **Date de début de période de facture**
    * **Source** : `normalize-space(//InvoicePeriod/StartDate/text())`
    * **Mappé sur** : `<INVOICE><INVOCICE_PERIOD><START_DATE>`
    * **Peut apparaître plusieurs fois** : Non.
    * **Traitement** : Utilise le modèle `DateTimeString` pour le formatage.
13. **Date de fin de période de facture**
    * **Source** : `normalize-space(//InvoicePeriod/EndDate/text())`
    * **Mappé sur** : `<INVOICE><INVOCICE_PERIOD><END_DATE>`
    * **Peut apparaître plusieurs fois** : Non.
    * **Traitement** : Utilise le modèle `DateTimeString` pour le formatage.
14. **Code de description de période de facture**
    * **Source** : `//InvoicePeriod/DescriptionCode/text()`
    * **Mappé sur** : `<INVOICE><INVOCICE_PERIOD><DESCRIPTION_CODE>`
    * **Peut apparaître plusieurs fois** : Non.
15. **Référence de bon de commande**
    * **Source** : `//OrderReference/ID/text()`
    * **Mappé sur** : `<INVOICE><PURCHASE_ORDER>`
    * **Peut apparaître plusieurs fois** : Non.
16. **Référence de commande client**
    * **Source** : `//OrderReference/SalesOrderID/text()`
    * **Mappé sur** : `<INVOICE><SALES_ORDER>`
    * **Peut apparaître plusieurs fois** : Non.

</details>

<details>

<summary>Mappage des références de documents et détails supplémentaires du document</summary>

1. **Référence de l'acheteur**
   * **Source** : `//BuyerReference/text()`
   * **Mappé sur** : `<INVOICE><BUYER_REFERENCE>`
   * **Peut apparaître plusieurs fois** : Non.

2. **Billing Reference**

    * **Source** : `//BillingReference`
    * **Mappé sur** : `<INVOICE><BILLING_REFERENCE>`
    * **Peut apparaître plusieurs fois** : Oui. Chaque élément `<BillingReference>` de la source de données générera un élément `<BILLING_REFERENCE>`.

    **Pour chaque référence de facturation :**

    * **NUMÉRO\_FACTURE\_PRÉCÉDENTE**
      * **Source** : `InvoiceDocumentReference/ID/text()`
      * **Mappé sur** : `<INVOICE><BILLING_REFERENCE><PRECEDING_INVOCIE_NUMBER>`
      * **Peut apparaître plusieurs fois** : Non.
    * **DATE\_ÉMISSION\_FACTURE\_PRÉCÉDENTE**
      * **Source** : `InvoiceDocumentReference/IssueDate/text()`
      * **Mappé sur** : `<INVOICE><BILLING_REFERENCE><PRECEDING_INVOICE_ISSUE_DATE>`
      * **Peut apparaître plusieurs fois** : Non.

3. **Référence du document d'expédition**
   * **Source** : `//DespatchDocumentReference/ID/text()`
   * **Mappé sur** : `<INVOICE><DESPATCH_DOCUMENT_REFERENCE>`
   * **Peut apparaître plusieurs fois** : Non.

4) **Référence du document de réception**
   * **Source** : `//ReceiptDocumentReference/ID/text()`
   * **Mappé sur** : `<INVOICE><RECEIPT_DOCUMENT_REFERENCE>`
   * **Peut apparaître plusieurs fois** : Non.

5. **Référence du document d'origine**
   1. **Source** : `//OriginatorDocumentReference/ID/text()`
   2. **Mappé sur** : `<INVOICE><ORIGINATOR_DOCUMENT_REFERENCE>`
   3. **Peut apparaître plusieurs fois** : Non.

#### Référence du document de contrat

* **Source** : `//ContractDocumentReference/ID/text()`
* **Mappé sur** : `<INVOICE><CONTRACT_DOCUMENT_REFERENCE>`
* **Peut apparaître plusieurs fois** : Non.

#### Référence du projet

* **Source** : `//ProjectReference/ID/text()`
* **Mappé sur** : `<INVOICE><PROJECT_REFERENCE>`
* **Peut apparaître plusieurs fois** : Non.

#### Référence de document supplémentaire

* **Source** : `//AdditionalDocumentReference`
* **Mappé sur** : `<INVOICE><ADDITIONAL_DOCUMENT_REFERENCE>`
* **Peut apparaître plusieurs fois** : Oui. Chaque élément `<AdditionalDocumentReference>` de la source de données générera un élément `<ADDITIONAL_DOCUMENT_REFERENCE>`.

**Pour chaque référence de document supplémentaire :**

* **ID**
  * **Source** : `ID/text()`
  * **Mappé sur** : `<INVOICE><ADDITIONAL_DOCUMENT_REFERENCE><ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **ID\_SCHÉMA**
  * **Source** : `ID/@schemeID`
  * **Mappé sur** : `<INVOICE><ADDITIONAL_DOCUMENT_REFERENCE><SCHEME_ID>`
  * **Peut apparaître plusieurs fois** : Non.
* **CODE\_TYPE\_DOCUMENT**
  * **Source** : `DocumentTypeCode/text()`
  * **Mappé sur** : `<INVOICE><ADDITIONAL_DOCUMENT_REFERENCE><DOCUMENT_TYPE_CODE>`
  * **Peut apparaître plusieurs fois** : Non.
* **DESCRIPTION\_DOCUMENT**
  * **Source** : `DocumentDescription/text()`
  * **Mappé sur** : `<INVOICE><ADDITIONAL_DOCUMENT_REFERENCE><DOCUMENT_DESCRIPTION>`
  * **Peut apparaître plusieurs fois** : Non.

**Informations sur les pièces jointes (pour chaque référence de document supplémentaire) :**

* **OBJET\_BINAIRE\_DOCUMENT\_INTÉGRÉ**
  * **Source** : `Attachment/EmbeddedDocumentBinaryObject/text()`
  * **Mappé sur** : `<INVOICE><ADDITIONAL_DOCUMENT_REFERENCE><ATTACHMENT><EMBEDDED_DOCUMENT_BINARY_OBJECT>`
  * **Peut apparaître plusieurs fois** : Non.
* **CODE\_MIME**
  * **Source** : `Attachment/EmbeddedDocumentBinaryObject/@mimeCode`
  * **Mappé sur** : `<INVOICE><ADDITIONAL_DOCUMENT_REFERENCE><ATTACHMENT><MIME_CODE>`
  * **Peut apparaître plusieurs fois** : Non.
* **NOM\_DE\_FICHIER**
  * **Source** : `Attachment/EmbeddedDocumentBinaryObject/@filename`
  * **Mappé sur** : `<INVOICE><ADDITIONAL_DOCUMENT_REFERENCE><ATTACHMENT><FILENAME>`
  * **Peut apparaître plusieurs fois** : Non.
* **URL\_RÉFÉRENCE\_EXTERNE**
  * **Source** : `Attachment/ExternalReference/URI/text()`
  * **Mappé sur** : `<INVOICE><ADDITIONAL_DOCUMENT_REFERENCE><ATTACHMENT><EXTERNAL_REFERENCE_URL>`
  * **Peut apparaître plusieurs fois** : Non.

</details>

**Guides associés** · [Peppol BIS Billing 3.0](README.md)
