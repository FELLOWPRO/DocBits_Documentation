# GiroCode (EPC069-12)

{% hint style="info" %}
Cette page est une référence des noms de champs extraits, renvoyés dans la réponse API du document. Elle est surtout utile aux partenaires d'intégration et pour le mappage de champs dans les exports et la validation.
{% endhint %}

## Vue d'ensemble

Le **GiroCode** est le QR code de paiement SEPA défini par le European Payments Council dans la spécification **EPC069-12**. Il est le standard de facto sur les factures des banques allemandes et autrichiennes (Sparkasse, VR-Banken, Deutsche Bank, Commerzbank, PSA Austria) et il est également émis aux Pays-Bas, en Belgique et en Finlande. DocBits décode les deux révisions (**v001** et **v002**) et retourne la charge utile SEPA complète dans la réponse API du document.

### Présentation de la fonctionnalité

Un GiroCode contient tout ce qu'il faut pour initier un virement SEPA : BIC et IBAN du bénéficiaire, nom du bénéficiaire, montant, motif et soit une référence créancière structurée, soit un texte libre de communication. DocBits normalise la charge utile afin d'accepter sans erreur **les montants avec `.` ou `,` comme séparateur décimal** — une déviation fréquente des générateurs allemands par rapport à la spécification.

***

### Détection

- Préfixe magique : `BCD\n001` (v001) ou `BCD\n002` (v002)
- Charge utile structurée par lignes conforme à la spécification EPC069-12
- **v002** rend le BIC optionnel lorsque l'IBAN appartient à l'Espace unique de paiements en euros

### Champs extraits

Tous les champs utilisent le préfixe `girocode_` :

| Champ | Description |
|-------|-------------|
| `girocode_bic` | BIC du bénéficiaire (obligatoire en v001, optionnel en v002 pour l'EEE) |
| `girocode_creditor_name` | Nom du bénéficiaire |
| `girocode_iban` | IBAN du bénéficiaire |
| `girocode_amount` | Montant (décimal) — `.` et `,` acceptés |
| `girocode_currency` | Devise (généralement `EUR`) |
| `girocode_purpose` | Code de motif SEPA |
| `girocode_structured_reference` | Référence créancière structurée (ISO 11649 RF) |
| `girocode_unstructured_remittance` | Communication libre |
| `girocode_version` | `001` ou `002` |

### Exemple de réponse API

Exemple avec des données fictives :

```json
{
  "girocode_bic": "TESTDEFFXXX",
  "girocode_creditor_name": "Example GmbH",
  "girocode_iban": "DE89370400440532013000",
  "girocode_amount": 227.01,
  "girocode_currency": "EUR",
  "girocode_unstructured_remittance": "38710498001705 - QR",
  "girocode_version": "002"
}
```

### Comment activer la fonctionnalité

Aucune configuration spécifique au standard n'est nécessaire. L'analyse est couverte par l'interrupteur général du module **Extraction de codes-barres / QR**. Voir [Comment activer l'extraction de codes-barres / QR](README.md#comment-activer-lextraction-de-codes-barres--qr) pour les étapes et l'[aperçu de tous les standards de QR codes de paiement](README.md#standards-de-qr-codes-de-paiement).
