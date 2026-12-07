# GiroCode (EPC069-12)

{% hint style="info" %}
Deze pagina is een naslag van de geëxtraheerde veldnamen, die in de API-respons van het document worden teruggegeven. Ze is vooral nuttig voor integratiepartners en voor het koppelen van velden in exports en validatie.
{% endhint %}

## Overzicht

De **GiroCode** is de SEPA-betalings-QR-code gedefinieerd door de European Payments Council in de specificatie **EPC069-12**. Het is de de-facto standaard op facturen van Duitse en Oostenrijkse banken (Sparkasse, VR-Banken, Deutsche Bank, Commerzbank, PSA Austria) en wordt ook uitgegeven in Nederland, België en Finland. DocBits decodeert beide revisies (**v001** en **v002**) en retourneert de volledige SEPA-betalingspayload in de API-respons van het document.

### Functieoverzicht

Een GiroCode bevat alles wat nodig is om een SEPA-overboeking te initiëren: BIC en IBAN van de begunstigde, naam begunstigde, bedrag, doel, en een gestructureerde crediteurreferentie of een vrije omschrijving. DocBits normaliseert de payload zodanig dat **bedragen met `.` of `,` als decimaalscheidingsteken** — een veelvoorkomende afwijking door Duitse QR-generatoren ten opzichte van de specificatie — foutloos worden geaccepteerd.

***

### Detectie

- Magische prefix: `BCD\n001` (v001) of `BCD\n002` (v002)
- Regel-gescheiden gestructureerde payload volgens EPC069-12
- **v002** maakt de BIC optioneel als de IBAN binnen de Single Euro Payments Area valt

### Geëxtraheerde Velden

Alle velden gebruiken de prefix `girocode_`:

| Veld | Beschrijving |
|------|--------------|
| `girocode_bic` | BIC van de begunstigde (verplicht in v001, optioneel in v002 voor EEA) |
| `girocode_creditor_name` | Naam begunstigde |
| `girocode_iban` | IBAN van de begunstigde |
| `girocode_amount` | Bedrag (decimaal) — `.` en `,` geaccepteerd |
| `girocode_currency` | Valuta (meestal `EUR`) |
| `girocode_purpose` | SEPA-doelcode |
| `girocode_structured_reference` | Gestructureerde crediteurreferentie (ISO 11649 RF) |
| `girocode_unstructured_remittance` | Vrije omschrijving |
| `girocode_version` | `001` of `002` |

### Voorbeeld API-respons

Voorbeeld met fictieve gegevens:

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

### Activeren

Er is geen standaardspecifieke configuratie nodig. Parsing wordt afgedekt door de algemene schakelaar **Barcode / QR-Code Extractie** van de module. Zie [Hoe Barcode / QR-Code Extractie in te schakelen](README.md#hoe-barcode--qr-code-extractie-in-te-schakelen) voor de stappen en het [overzicht van alle betalings-QR-codestandaarden](README.md#betalings-qr-code-standaarden).
