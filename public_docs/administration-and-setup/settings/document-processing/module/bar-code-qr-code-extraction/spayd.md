# SPAYD / Short Payment Descriptor (Tchèque)

{% hint style="info" %}
Cette page est une référence des noms de champs extraits, renvoyés dans la réponse API du document. Elle est surtout utile aux partenaires d'intégration et pour le mappage de champs dans les exports et la validation.
{% endhint %}

## Vue d'ensemble

**SPAYD** (Short Payment Descriptor), également appelé **SPD**, est le QR code de paiement standard défini par l'Association bancaire tchèque. Il est imprimé sur quasiment toutes les factures commerciales tchèques et partiellement utilisé en Slovaquie. DocBits décode les payloads SPAYD et retourne l'instruction de paiement complète — y compris les symboles tchèques spécifiques (variable, specific, constant) — dans la réponse API du document.

### Présentation de la fonctionnalité

Un payload SPAYD est une liste de paires clé:valeur séparées par des astérisques. Les valeurs sont encodées en pourcentage, de sorte que les noms de destinataires et messages en UTF-8 sont préservés. DocBits supporte la variante `ACC` courante (IBAN plus BIC optionnel, séparés par `+`), `ALT-ACC` (IBAN alternatifs, séparés par virgules), et préserve toutes les clés inconnues spécifiques à un fournisseur dans un champ dédié (`spayd_raw_pairs`), afin qu'aucune donnée ne soit perdue en aval.

***

### Détection

- Préfixe magique : `SPD*1.0*`
- Payload est une liste séparée par `*` de paires `KEY:value`, p. ex. `SPD*1.0*ACC:CZ5508000000001234567899*AM:480.55*CC:CZK`
- Les valeurs sont **encodées en pourcentage** (RFC 3986)
- `ACC` peut porter `IBAN+BIC` (séparés par `+`) ; `ALT-ACC` porte des IBAN alternatifs séparés par virgules

### Champs extraits

Tous les champs utilisent le préfixe `spayd_` :

| Champ | Description |
|-------|-------------|
| `spayd_iban` | IBAN principal (depuis `ACC`) |
| `spayd_bic` | BIC (depuis `ACC`, si présent) |
| `spayd_alt_ibans` | Liste des IBAN alternatifs (depuis `ALT-ACC`) |
| `spayd_amount` | Montant (décimal, depuis `AM`) |
| `spayd_currency` | Devise (depuis `CC`, généralement `CZK`) |
| `spayd_variable_symbol` | Symbole variable (`VS`) — numéro de facture/référence |
| `spayd_specific_symbol` | Symbole spécifique (`SS`) |
| `spayd_constant_symbol` | Symbole constant (`KS`) |
| `spayd_recipient_name` | Nom du destinataire (depuis `RN`) |
| `spayd_due_date` | Date d'échéance (depuis `DT`, `YYYYMMDD`) |
| `spayd_message` | Message libre (depuis `MSG`) |
| `spayd_raw_pairs` | Paires `KEY:value` inconnues ou spécifiques au fournisseur, préservées telles quelles |

### Exemple de réponse API

```json
{
  "spayd_iban": "CZ5508000000001234567899",
  "spayd_amount": 480.55,
  "spayd_currency": "CZK",
  "spayd_variable_symbol": "2026041720",
  "spayd_constant_symbol": "0308",
  "spayd_recipient_name": "Moje firma, s.r.o.",
  "spayd_due_date": "20260507",
  "spayd_message": "Platba za fakturu 2026041720"
}
```

### Comment activer la fonctionnalité

Aucune configuration spécifique au standard n'est nécessaire. L'analyse est couverte par l'interrupteur général du module **Extraction de codes-barres / QR**. Voir [Comment activer l'extraction de codes-barres / QR](README.md#comment-activer-lextraction-de-codes-barres--qr) pour les étapes et l'[aperçu de tous les standards de QR codes de paiement](README.md#standards-de-qr-codes-de-paiement).
