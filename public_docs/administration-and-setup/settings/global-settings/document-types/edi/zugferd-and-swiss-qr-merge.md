# Mappage des champs ZUGFeRD + Swiss QR Code

## Vue d’ensemble

De nombreuses factures suisses sont des PDF qui contiennent à la fois des données XML ZUGFeRD et un Swiss QR Code. DocBits lit les deux sources et les fusionne, de sorte que les informations de paiement telles que l’IBAN, le montant et la référence de paiement soient complètes même lorsque le XML laisse un champ vide. Les valeurs issues du XML ne sont jamais écrasées.

Utilisez cette page pour comprendre quelle source remplit quel champ, et ce qu’il faut vérifier si un champ de paiement manque ou provient d’une source inattendue.

## Prérequis

* Activez **Paramètres → Traitement des documents → Module → Extraction de codes-barres / codes QR**. Sans cela, DocBits ne lit pas le code QR et seul le XML ZUGFeRD est utilisé. Voir [Extraction de codes-barres / codes QR](../../../document-processing/module/bar-code-qr-code-extraction/README.md).
* La facture doit être un PDF avec XML ZUGFeRD intégré et un Swiss QR Bill. Pour le code QR lui-même, voir [Swiss QR Bill](../../../document-processing/module/bar-code-qr-code-extraction/swiss-qr-code.md).

## Fonctionnement

1. **Extraction du XML ZUGFeRD :** DocBits extrait d’abord les champs du XML ZUGFeRD intégré.
2. **Détection du Swiss QR Code :** le service de codes-barres détecte et analyse le Swiss QR Code.
3. **Fusion :** les champs vides sont remplis à partir des données du Swiss QR. Les champs qui ont déjà une valeur sont conservés.
4. **Traçabilité :** les données complètes du code QR sont stockées avec le document dans `qr_code_data`, ce qui permet de vérifier d’où provient une valeur.

## Tableau de mappage des champs

### Mappage des champs Swiss QR Code → DocBits

| Champ Swiss QR | Champ DocBits | Description |
| :--- | :--- | :--- |
| IBAN | `supplier_iban` | IBAN du créancier (par ex. CH9300762011...) |
| Amount | `total_amount` | Montant du paiement (par ex. 1234.56) |
| Currency | `currency` | Code de devise (CHF ou EUR) |
| Reference | `payment_reference` / `esr_reference` | Référence QR ou numéro BVR (ESR) |
| Creditor.Name | `supplier_name` | Nom de la société fournisseur |
| Creditor.AddressLine1 | `supplier_address` | Adresse (rue) |
| Creditor.PostalCode | `supplier_plz` | Code postal |
| Creditor.City | `supplier_city` | Ville |
| Creditor.Country | `supplier_country` | Code pays (CH) |
| Debtor.Name | `company_name` | Nom de la société destinataire |
| Debtor.AddressLine1 | `company_street` | Adresse (rue) du destinataire |
| Debtor.PostalCode | `company_plz` | Code postal du destinataire |
| Debtor.City | `company_city` | Ville du destinataire |

## Exemple : facture type

### Document d’entrée

*   **PDF** : facture avec XML ZUGFeRD 1.0 intégré + code-barres Swiss QR Code

### Données extraites du Swiss QR Code

<details>

<summary>Afficher les données QR extraites (technique)</summary>

```json
{
  "supplier_iban": "CH9300762011623852957",
  "amount_to_pay": 1234.56,
  "currency": "CHF",
  "esr_reference": "210000000003139471430009017",
  "supplier_name": "Sample Company GmbH",
  "supplier": {
    "name": "Sample Company GmbH",
    "address_line_1": "Musterstrasse",
    "address_line_2": "123",
    "postal_code": "8000",
    "city": "Zürich",
    "country": "CH"
  },
  "recipient": {
    "name": "Demo Customer AG",
    "address_line_1": "Beispielweg 45",
    "postal_code": "3000",
    "city": "Bern",
    "country": "CH"
  }
}
```

</details>

### Résultats de l’extraction des champs

La colonne **Méthode** indique comment chaque valeur a été obtenue (voir les codes ci-dessous).

| Champ | Valeur | Source | Méthode |
| :--- | :--- | :--- | :--- |
| `supplier_iban` | CH9300762011623852957 | XML ZUGFeRD | ED |
| `total_amount` | 1234.56 | XML ZUGFeRD | ED |
| `currency` | CHF | XML ZUGFeRD | ED |
| `supplier_name` | Sample Company GmbH | XML ZUGFeRD | ED |
| `supplier_address` | Musterstrasse 123 | XML ZUGFeRD | ED |
| `payment_reference` | 210000000003139471430009017 | Swiss QR | SWISS_QR |
| `supplier_plz` | 8000 | Swiss QR | SWISS_QR |
| `supplier_city` | Zürich | Swiss QR | SWISS_QR |

## Codes des méthodes d’extraction

Chaque champ extrait enregistre la manière dont sa valeur a été obtenue :

| Code de méthode | Description |
| :--- | :--- |
| **ED** | Document électronique : la valeur provient du XML structuré (ZUGFeRD, XRechnung, Peppol). |
| **SWISS_QR** | La valeur provient du Swiss QR Code. |
| **OCR** | La valeur a été lue sur la page imprimée par reconnaissance de texte. |
| **ML** | La valeur a été trouvée par l’extraction par apprentissage automatique. |

## Priorité de fusion

1.  Le **XML ZUGFeRD** a la priorité la plus élevée (données structurées et fiables)
2.  Le **Swiss QR Code** remplit les champs vides (précision garantie pour les données de paiement)
3.  **OCR/ML** pour les champs absents des sources électroniques

## Variantes de Swiss QR Code prises en charge

*   Format Swiss QR Bill (ISO 20022)
*   Format QR-IBAN (commence par 30, 31)
*   Format IBAN standard
*   Avec ou sans référence structurée (QRR, SCOR)
