# Peppol BIS Billing 3.0

Peppol BIS Billing 3.0 est le format de facturation électronique européen utilisé sur le réseau Peppol. Il s’agit d’une facture XML UBL conforme à la norme européenne EN 16931. DocBits lit une telle facture directement à partir de son XML, extrait les données de facture dans les champs DocBits et génère un aperçu PDF lisible, de sorte qu’aucune donnée n’a à être saisie ni reconnue à partir d’un scan.

Utilisez cette page pour voir quels éléments Peppol DocBits lit, et où vous pouvez les ajuster.

{% hint style="info" %}
DocBits traite le **fichier** de facture Peppol. La réception de fichiers depuis le réseau Peppol nécessite un point d’accès ou un autre moyen de remettre le XML à DocBits (par exemple par e-mail ou par téléversement) ; il s’agit d’une intégration distincte. Voir le [guide International](../supported-electronic-documents/international.md).
{% endhint %}

## Où le trouver

**Paramètres → Traitement des documents → Types de documents → Invoice → E-Doc**, puis ouvrez le format **PEPPOL BIS 3.0** (listé sous International). Le format comporte les trois étapes **Transformation**, **Chemins d’extraction** et **Aperçu** ; voir [Documents électroniques et configuration EDI](../README.md) pour comprendre comment elles fonctionnent ensemble.

* La transformation de ce format et son mappage XML sont documentés dans [Fichier de transformation et mappage](transformation-file-and-mapping.md), avec un téléchargement du fichier de transformation standard.
* Pour modifier une étape, créez un brouillon avec l’icône en forme de crayon, testez-le avec un document représentatif et activez-le avec la coche.

## Ce que DocBits lit

La configuration standard couvre les zones suivantes de la facture Peppol :

| Zone | Élément UBL | Contenu |
| --- | --- | --- |
| Fournisseur | `cac:AccountingSupplierParty` | Adresse électronique (`cbc:EndpointID`), nom, numéro d’enregistrement légal (`cbc:CompanyID`), rue, ville et code postal |
| Acheteur | `cac:AccountingCustomerParty` | Adresse électronique, nom, numéro d’enregistrement légal, rue, ville et code postal |
| Détails de la facture | `cbc:ID`, `cbc:IssueDate`, `cbc:DueDate`, `cbc:InvoiceTypeCode` | Numéro de facture, date d’émission, date d’échéance et type de facture |
| Lignes de facture | `cac:InvoiceLine` | Numéro de ligne, quantité facturée, montant de la ligne, description, nom de l’article, numéro d’article du fournisseur, prix unitaire et quantité de base |
| Instructions de paiement | `cac:PaymentMeans` | Code du mode de paiement (`cbc:PaymentMeansCode`) et identifiant de paiement (`cbc:PaymentID`) |
| Taxe | `cac:TaxTotal` | Montant total de la taxe et détails par sous-total de taxe (`cac:TaxSubtotal`) |

La transformation associe chacun de ces éléments à une arborescence XML structurée, que les chemins d’extraction affectent ensuite aux champs et aux colonnes de tableau DocBits. La liste complète des éléments figure dans [Fichier de transformation et mappage](transformation-file-and-mapping.md).

## Aperçu

DocBits génère un PDF à partir des champs importés avec une mise en page standard, afin que les utilisateurs disposent d’un document lisible à titre de référence. La mise en page est définie dans l’étape **Aperçu** du format et peut y être ajustée.
