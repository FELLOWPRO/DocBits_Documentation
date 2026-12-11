# Exemples de Factures Électroniques

[Valider les factures électroniques avec les règles de KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

{% embed url="https://youtu.be/li8KjWO18eU" %}
DocBits Tutoriel sur la facture électronique : traiter XRechnung et ZUGFeRD/Factur-X, valider les données et automatiser les flux de travail
{% endembed %}

Cette page montre l’aspect d’une facture électronique après son traitement par DocBits et son export vers les systèmes cibles : le système de gestion documentaire (IDM), Infor ERP / SAP et Infor M3. Pour chaque format ci-dessous, vous trouverez un fichier d’exemple à télécharger et des captures d’écran du résultat. Les captures d’écran sont des exemples historiques issus des systèmes externes ; leur langue d’interface et leur mise en page peuvent différer de votre installation, et vos propres champs dépendent de votre configuration d’export. Pour la correspondance des champs des formats XRechnung CII, voir la [vue d’ensemble de XRechnung](../xrechnung/README.md).

| Format | Syntaxe | Fichier d’exemple | Captures d’écran d’export |
| :--- | :--- | :--- | :--- |
| XRechnung 1.2 | UBL | `Xrechung_1-2_example.xml` | [XRechnung 1.2](xrechnung-1.2.md) |
| XRechnung 2.0 | UBL | `INVOICE_ubl2-0.xml` | [XRechnung 2.0](xrechnung-2.0.md) |
| XRechnung 2.1 | UBL | non disponible | ci-dessous sur cette page |
| XRechnung 2.2 | UBL | `INVOICE_ubl2-2.xml` | ci-dessous sur cette page |
| XRechnung 2.3 | UBL | `INVOICE_ubl2-3.xml` | ci-dessous sur cette page |
| XRechnung 3.0 | UBL | `INVOICE_ubl3-0.xml` | ci-dessous sur cette page |
| XRechnung Cross Industry Invoice | CII | `INVOICE_uncefact.xml` | ci-dessous sur cette page |
| FacturX | CII (PDF avec XML intégré) | `extended.xml`, `Basic.xml` | ci-dessous sur cette page |

## XRechnung 1.2 et 2.0

Fichier d’exemple **XRechnung UBL 1.2** :

{% file src="../../../../../../.gitbook/assets/Xrechung_1-2_example.xml" %}

[Comment le fichier est exporté (1.2)](xrechnung-1.2.md)

Fichier d’exemple **XRechnung UBL 2.0** :

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-0.xml" %}

[Comment le fichier est exporté (2.0)](xrechnung-2.0.md)

## XRechnung 2.1

Aucun fichier d’exemple n’est disponible pour cette version.

**Exportation vers le système de gestion documentaire (IDM) :**

<figure><img src="../../../../../../.gitbook/assets/image (174).png" alt="Vue du document IDM d’Infor avec l’onglet Attributs affichant les champs de la facture, les données du fournisseur et l’aperçu PDF d’une facture d’exemple"><figcaption><p>Vue du document IDM d’Infor avec l’onglet Attributs affichant les champs de la facture, les données du fournisseur et l’aperçu PDF d’une facture d’exemple</p></figcaption></figure>

**Exporté vers Infor ERP / SAP :**

<figure><img src="../../../../../../.gitbook/assets/image2-1.png" alt="Formulaire de facture d’achat reçue d’Infor pour une facture d’exemple, avec données générales, dates, montants et un onglet des lignes de taxe"><figcaption><p>Formulaire de facture d’achat reçue d’Infor pour une facture d’exemple, avec données générales, dates, montants et un onglet des lignes de taxe</p></figcaption></figure>

**Exporté vers Infor M3 :**

<figure><img src="../../../../../../.gitbook/assets/image (172).png" alt="Liste des factures fournisseur APS450 avec la facture d’exemple exportée d’un montant de 1514,87 EUR"><figcaption><p>Liste des factures fournisseur APS450 avec la facture d’exemple exportée d’un montant de 1514,87 EUR</p></figcaption></figure>

## XRechnung 2.2

Fichier d’exemple :

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-2.xml" %}

**Exportation vers le système de gestion documentaire (IDM) :**

<figure><img src="../../../../../../.gitbook/assets/image (161).png" alt="Vue du document IDM d’Infor de la facture exportée avec l’aperçu PDF et l’onglet Attributs affichant le numéro de facture, les dates et les totaux"><figcaption><p>Vue du document IDM d’Infor de la facture exportée avec l’aperçu PDF et l’onglet Attributs affichant le numéro de facture, les dates et les totaux</p></figcaption></figure>

**Exporté vers Infor ERP / SAP :**

<figure><img src="../../../../../../.gitbook/assets/image2-2.png" alt="Facture d’achat reçue d’Infor ERP / SAP avec données de facture, montants et onglet Lignes de taxe par facture externe"><figcaption><p>Facture d’achat reçue d’Infor ERP / SAP avec données de facture, montants et onglet Lignes de taxe par facture externe</p></figcaption></figure>

**Exporté vers Infor M3 :**

<figure><img src="../../../../../../.gitbook/assets/image (178).png" alt="Ligne de la liste des factures fournisseur d’Infor M3 pour un fournisseur d’exemple, d’un montant de 357,00 EUR"><figcaption><p>Ligne de la liste des factures fournisseur d’Infor M3 pour un fournisseur d’exemple, d’un montant de 357,00 EUR</p></figcaption></figure>

## XRechnung 2.3

Fichier d’exemple :

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-3.xml" %}

**Exportation vers le système de gestion documentaire (IDM) :**

<figure><img src="../../../../../../.gitbook/assets/image (176).png" alt="Document IDM avec l’onglet Attributs affichant le numéro de facture, les dates, la commande d’achat, les montants net, de taxe et total, ainsi que le fournisseur d’exemple à côté de l’aperçu de la facture"><figcaption><p>Document IDM avec l’onglet Attributs affichant le numéro de facture, les dates, la commande d’achat, les montants net, de taxe et total, ainsi que le fournisseur d’exemple à côté de l’aperçu de la facture</p></figcaption></figure>

**Exporté vers Infor ERP / SAP :**

<figure><img src="../../../../../../.gitbook/assets/image2-3.png" alt="Facture d’achat reçue d’Infor ERP / SAP avec données de facture, dates, montants de 8.980,00 EUR et une ligne de taxe pour le code de taxe 004"><figcaption><p>Facture d’achat reçue d’Infor ERP / SAP avec données de facture, dates, montants de 8.980,00 EUR et une ligne de taxe pour le code de taxe 004</p></figcaption></figure>

**Exporté vers Infor M3 :**

<figure><img src="../../../../../../.gitbook/assets/image (179).png" alt="Ligne de la liste des factures fournisseur d’Infor M3 pour une facture d’exemple d’un fournisseur d’exemple, montant de 10686,20 EUR, type 20-Facture fournisseur"><figcaption><p>Ligne de la liste des factures fournisseur d’Infor M3 pour une facture d’exemple d’un fournisseur d’exemple, montant de 10686,20 EUR, type 20-Facture fournisseur</p></figcaption></figure>

## XRechnung 3.0

Fichier d’exemple :

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl3-0.xml" %}

**Exportation vers le système de gestion documentaire (IDM) :**

<figure><img src="../../../../../../.gitbook/assets/image (175).png" alt="Vue du document IDM avec le PDF de facture rendu et l’onglet Attributs affichant le numéro de facture, les dates, les montants et la devise"><figcaption><p>Vue du document IDM avec le PDF de facture rendu et l’onglet Attributs affichant le numéro de facture, les dates, les montants et la devise</p></figcaption></figure>

**Exporté vers Infor ERP / SAP :**

<figure><img src="../../../../../../.gitbook/assets/image (186).png" alt="Facture d’achat reçue d’Infor ERP / SAP avec données de facture, montants et une ligne de taxe pour l’Allemagne"><figcaption><p>Facture d’achat reçue d’Infor ERP / SAP avec données de facture, montants et une ligne de taxe pour l’Allemagne</p></figcaption></figure>

**Exporté vers Infor M3 :**

<figure><img src="../../../../../../.gitbook/assets/image (162).png" alt="Ligne de la liste des factures fournisseur d’Infor M3 avec numéro de facture fournisseur, bénéficiaire, nom du fournisseur, montant en EUR et dates"><figcaption><p>Ligne de la liste des factures fournisseur d’Infor M3 avec numéro de facture fournisseur, bénéficiaire, nom du fournisseur, montant en EUR et dates</p></figcaption></figure>

## XRechnung Cross Industry Invoice

Fichier d’exemple :

{% file src="../../../../../../.gitbook/assets/INVOICE_uncefact.xml" %}

**Exportation vers le système de gestion documentaire (IDM) :**

<figure><img src="../../../../../../.gitbook/assets/image (155).png" alt="Attributs de document Infor pour une facture d’exemple affichant les valeurs extraites par DocBits"><figcaption><p>Attributs de document Infor pour une facture d’exemple affichant les valeurs extraites par DocBits</p></figcaption></figure>

**Exporté vers Infor ERP / SAP :**

<figure><img src="../../../../../../.gitbook/assets/image (156).png" alt="Facture d’achat reçue d’Infor ERP / SAP avec données de facture, montants et une ligne de taxe"><figcaption><p>Facture d’achat reçue d’Infor ERP / SAP avec données de facture, montants et une ligne de taxe</p></figcaption></figure>

**Exporté vers Infor M3 :**

<figure><img src="../../../../../../.gitbook/assets/image (157).png" alt="Ligne de grille Infor pour une facture d’exemple avec montant, nom du fournisseur et ID de corrélation"><figcaption><p>Ligne de grille Infor pour une facture d’exemple avec montant, nom du fournisseur et ID de corrélation</p></figcaption></figure>

## FacturX

Fichiers d’exemple : profils Extended et Basic.

{% file src="../../../../../../.gitbook/assets/extended.xml" %}

{% file src="../../../../../../.gitbook/assets/Basic.xml" %}

### Extended

**Exportation vers le système de gestion documentaire (IDM) :**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_idm_export.png" alt="Export IDM FacturX Extended"><figcaption><p>Export IDM FacturX Extended</p></figcaption></figure>

**Exporté vers Infor ERP / SAP :**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_ln_export.png" alt="Export FacturX Extended vers Infor ERP / SAP"><figcaption><p>Export FacturX Extended vers Infor ERP / SAP</p></figcaption></figure>

**Exporté vers Infor M3 :**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_m3_export.png" alt="Export FacturX Extended vers Infor M3"><figcaption><p>Export FacturX Extended vers Infor M3</p></figcaption></figure>

### Basic

**Exportation vers le système de gestion documentaire (IDM) :**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_idm_export.png" alt="Export IDM FacturX Basic"><figcaption><p>Export IDM FacturX Basic</p></figcaption></figure>

**Exporté vers Infor ERP / SAP :**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_ln_export.png" alt="Export FacturX Basic vers Infor ERP / SAP"><figcaption><p>Export FacturX Basic vers Infor ERP / SAP</p></figcaption></figure>

**Exporté vers Infor M3 :**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_m3_export.png" alt="Export FacturX Basic vers Infor M3"><figcaption><p>Export FacturX Basic vers Infor M3</p></figcaption></figure>
