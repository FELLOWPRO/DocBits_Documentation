# Zwitserse QR Bill

{% hint style="info" %}
Deze pagina is een naslag van de geëxtraheerde veldnamen, die in de API-respons van het document worden teruggegeven. Ze is vooral nuttig voor integratiepartners en voor het koppelen van velden in exports en validatie.
{% endhint %}

## Overzicht

De **Zwitserse QR Bill** is de nationale betalingsstandaard die sinds 30 juni 2020 de oranje en rode Zwitserse stortingsformulieren heeft vervangen. Elke binnenlandse Zwitserse factuur — of deze nu van een nutsbedrijf, verzekeraar of zakenpartner afkomstig is — draagt vandaag een Zwitserse QR Bill-code. DocBits decodeert deze codes automatisch en stelt elk betalingsveld beschikbaar via de API-respons.

### Functieoverzicht

Zwitserse QR Bills volgen de betalingsstandaard **ISO 20022** en worden in twee versies uitgegeven: **v1.0** (eerste uitrol) en **v2.0** (huidig). De DocBits-extractor ondersteunt beide. Herkende payloads worden gedecodeerd in een volledige set velden — crediteur, debiteur, IBAN / QR-IBAN, bedrag, valuta, referentietype (QRR, SCOR of NON), gestructureerde en vrije berichten, en alternatieve betalingsschema's.

***

### Detectie

- Magische prefix: `SPC\n0100` (v1.0) of `SPC\n0200` (v2.0)
- Conform ISO 20022
- De parser toont ook `alt-schemes` (alternatieve betalingsprocedures) indien aanwezig

### Geëxtraheerde Velden

Alle velden gebruiken de prefix `swissqr_`:

| Veld | Beschrijving |
|------|--------------|
| `swissqr_account` | IBAN of QR-IBAN van de crediteur |
| `swissqr_creditor_name` | Naam van de crediteur |
| `swissqr_creditor_street` | Straat / adresregel crediteur |
| `swissqr_creditor_city` | Woonplaats crediteur |
| `swissqr_creditor_postal_code` | Postcode crediteur |
| `swissqr_creditor_country` | Land crediteur (ISO 3166 alpha-2) |
| `swissqr_debtor_name` | Naam debiteur (indien afgedrukt) |
| `swissqr_debtor_street`, `swissqr_debtor_city`, `swissqr_debtor_postal_code`, `swissqr_debtor_country` | Debiteuradres |
| `swissqr_amount` | Bedrag (decimaal) |
| `swissqr_currency` | Valuta (ISO 4217) — meestal `CHF` of `EUR` |
| `swissqr_reference` | Gestructureerde referentie (QRR of SCOR) |
| `swissqr_reference_type` | `QRR`, `SCOR` of `NON` |
| `swissqr_unstructured_message` | Vrije tekst/omschrijving |
| `swissqr_bill_information` | Gestructureerde factuurinformatie (S1 / Swico) |
| `swissqr_alt_schemes` | Alternatieve procedures (indien aanwezig) |

### Voorbeeld API-respons

```json
{
  "swissqr_account": "CH4431999123000889012",
  "swissqr_creditor_name": "Robert Schneider AG",
  "swissqr_creditor_street": "Rue du Lac 1268",
  "swissqr_creditor_city": "Biel",
  "swissqr_creditor_postal_code": "2501",
  "swissqr_creditor_country": "CH",
  "swissqr_amount": 1949.75,
  "swissqr_currency": "CHF",
  "swissqr_reference": "210000000003139471430009017",
  "swissqr_reference_type": "QRR",
  "swissqr_unstructured_message": "Bill No. 3139 for services 2026"
}
```

### Activeren

Er is geen standaardspecifieke configuratie nodig. Parsing wordt afgedekt door de algemene schakelaar **Barcode-/QR-code-extractie** van de module. Zie [Hoe Barcode / QR-Code Extractie in te schakelen](README.md#barcode-qr-code-extractie-inschakelen) voor de stappen en het [overzicht van alle betalings-QR-codestandaarden](README.md#betalings-qr-code-standaarden).

<figure><img src="../../../../../.gitbook/assets/swiss-qr-extraction-nl-11643.png" alt="De extractie is ingeschakeld en QRCODE is geselecteerd."><figcaption><p>Controleer voor Zwitserse QR-facturen of QRCODE is geselecteerd. Laat de andere formaten die uw team gebruikt geselecteerd.</p></figcaption></figure>
