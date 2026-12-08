# Extraction de codes-barres / QR

## **Vue d'ensemble**

Ce module extrait pendant le traitement les informations contenues dans **les codes-barres et les QR codes** présents dans les documents. Un seul interrupteur active l'extraction pour les deux types de codes. Les valeurs extraites peuvent servir au rapprochement, à la validation et à l'export, à l'affectation d'une valeur à un champ, ainsi qu'à la séparation de numérisations de plusieurs pages en documents distincts.

{% hint style="info" %}
**Associé :** pour lire manuellement la valeur d'un code-barres/QR pendant la validation d'un document et l'affecter à un champ, voir [Affectation par code-barres](../barcode-assignment.md).
{% endhint %}

## Comment activer l'extraction de codes-barres / QR

Pour activer la fonctionnalité Extraction de codes-barres / QR, procédez ainsi :

1. **Ouvrez les Paramètres** :
   * Depuis le tableau de bord, allez dans **Paramètres**.
   * Choisissez **Traitement des documents** (groupe **Traitement des documents** de la barre latérale), puis **Module**, et ouvrez **Document Integration**.
2. **Activez la fonctionnalité** :
   * Dans la carte **Document Type**, repérez l'option **Bar-Code/QR Code extraction**.
   *   Basculez le curseur pour l'activer. Le champ **Select** apparaît alors ; choisissez les types de codes que DocBits doit lire.\
       \


       <figure><img src="../../../../../.gitbook/assets/image (445).png" alt="Interrupteur Bar-Code/QR Code extraction avec le champ Select pour les types de codes"><figcaption></figcaption></figure>

## **Types de codes pris en charge**

DocBits prend en charge l'extraction des types de codes suivants :

* **QR-CODE**
* **EAN-2**, **EAN-5**, **EAN-8**, **EAN-13**
* **UPC-A**, **UPC-E**
* **ISBN-10**, **ISBN-13**
* **COMPOSITE**
* **I25**&#x20;
* **DATABAR**, **DATABAR-EXP**
* **CODABAR**
* **CODE-39**, **CODE-93**, **CODE-128**
* **PDF-417**
* **SQ-CODE**

## Standards de QR codes de paiement

Au-delà du décodage générique, DocBits reconnaît **sept standards distincts de QR codes de paiement** et extrait automatiquement leurs champs de paiement dans la réponse API du document. Chaque standard dispose de son propre préfixe de champ (par exemple `swissqr_*`, `girocode_*`) ; les valeurs sont ainsi disponibles pour le matching, la validation et l'export sans décodage manuel.

| # | Standard | Région | Préfixe de champ | Usage typique |
|---|----------|--------|------------------|---------------|
| 1 | [Swiss QR Bill](swiss-qr-code.md) | Suisse | `swissqr_*` | Toute facture suisse depuis 2020 |
| 2 | [GiroCode (EPC069-12)](girocode.md) | DE, AT, NL, BE, FI | `girocode_*` | Paiements SEPA |
| 3 | [SPAYD / SPD](spayd.md) | CZ, partiellement SK | `spayd_*` | Standard de l'Association bancaire tchèque |
| 4 | [PagoPA](pagopa.md) | IT (administration publique) | `pagopa_*` | Obligatoire sur les factures de la PA italienne |
| 5 | [URIs de paiement crypto](crypto-uris.md) | Mondial (crypto) | `crypto_*` | Bitcoin, Lightning, Ethereum, Zcash, Litecoin |
| 6 | [EMVCo MPM](emvco-mpm.md) | BR, IN, SG, TH, MY, ID, PH, VN, HK et plus | `emvmpm_*` | Pix, UPI, PayNow, PromptPay, QRIS, QR Ph, VietQR, FPS |
| 7 | [ZATCA Fatoora](zatca-fatoora.md) | Arabie saoudite | `zatca_*` | Obligatoire sur toute facture KSA |

**La détection est automatique.** Chaque chaîne QR décodée est inspectée pour son préfixe magique (p. ex. `SPC\n0200` pour Swiss QR Bill v2.0 ou `PAGOPA|002|` pour PagoPA) ; seuls les standards reconnus sont convertis en champs structurés.

## Affectation par code-barres

L'affectation par code-barres permet aux valideurs d'affecter, pendant la validation des champs, une valeur de code-barres extraite à un champ du document, par exemple le numéro de commande ou le numéro de facture. Elle dispose de son propre interrupteur sous **Paramètres → Traitement des documents → Module**. Voir [Affectation par code-barres](../barcode-assignment.md).

## Séparer les documents par code-barres / QR code

Vous pouvez séparer un document de plusieurs pages en documents distincts chaque fois qu'une page porte un code-barres correspondant.

1. Allez dans **Paramètres → Traitement des documents → Classification et extraction**.
2. Repérez l'option **Document Splitting**.
3. Pour **Split**, sélectionnez **Split by Barcode / QR Code**.
4. Pour **Barcode Type**, choisissez un ou plusieurs des types de codes pris en charge listés ci-dessus.
5. Pour **Barcode Pattern**, définissez le motif qui déclenche une séparation. Il peut s'agir d'une chaîne fixe ou d'une expression régulière, par exemple `^INV\d{6}$` pour reconnaître des codes-barres tels que `INV123456`.

Pendant le traitement, chaque page contenant un code-barres correspondant commence un **nouveau document**.
