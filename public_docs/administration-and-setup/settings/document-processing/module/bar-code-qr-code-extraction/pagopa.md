# PagoPA

{% hint style="info" %}
Cette page est une référence des noms de champs extraits, renvoyés dans la réponse API du document. Elle est surtout utile aux partenaires d'intégration et pour le mappage de champs dans les exports et la validation.
{% endhint %}

## Vue d'ensemble

**PagoPA** est le standard de QR code de paiement de l'administration publique italienne. Toute facture émise par un organisme de la PA italienne (communes, universités, santé, administrations fiscales) comporte un QR code PagoPA. DocBits décode la charge utile et renvoie les quatre champs de paiement obligatoires dans la réponse API du document.

### Présentation de la fonctionnalité

Les charges utiles PagoPA sont compactes et strictement structurées : exactement **six segments séparés par un pipe** sur une seule ligne (les deux segments de préfixe `PAGOPA|002` suivis de quatre champs de données). Les montants sont encodés en **centimes** (entier) et automatiquement convertis en euros décimaux par l'extracteur. Les zéros de tête du `codice_avviso` (avis de paiement à 18 chiffres) sont préservés — il ne doit jamais être interprété comme entier, car il s'agit d'un identifiant de longueur fixe.

***

### Détection

- Préfixe magique : `PAGOPA|002|`
- Exactement **quatre champs de données** après le préfixe `PAGOPA|002|` : `PAGOPA|002|<codice_avviso>|<fiscal_code_creditor>|<amount_cents>|<auth>`
- **EUR uniquement** — aucune autre devise n'est valide selon la spécification

### Champs extraits

Tous les champs utilisent le préfixe `pagopa_` :

| Champ | Description |
|-------|-------------|
| `pagopa_codice_avviso` | Avis de paiement à 18 chiffres — zéros de tête préservés (chaîne) |
| `pagopa_fiscal_code_creditor` | Code fiscal du créancier à 11 chiffres (chaîne) |
| `pagopa_amount_cents` | Montant en centimes (entier) |
| `pagopa_amount` | Montant en euros (décimal, dérivé de `pagopa_amount_cents`) |
| `pagopa_auth` | Indicateur d'auth/version optionnel depuis la charge utile |

### Exemple de réponse API

```json
{
  "pagopa_codice_avviso": "301234567890123456",
  "pagopa_fiscal_code_creditor": "80012345678",
  "pagopa_amount_cents": 12050,
  "pagopa_amount": 120.50
}
```

### Comment activer la fonctionnalité

Aucune configuration spécifique au standard n'est nécessaire. L'analyse est couverte par l'interrupteur général du module **Extraction de codes-barres / QR**. Voir [Comment activer l'extraction de codes-barres / QR](README.md#comment-activer-lextraction-de-codes-barres--qr) pour les étapes et l'[aperçu de tous les standards de QR codes de paiement](README.md#standards-de-qr-codes-de-paiement).
