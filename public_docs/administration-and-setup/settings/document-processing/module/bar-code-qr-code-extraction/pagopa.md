# PagoPA

{% hint style="info" %}
Deze pagina is een naslag van de geëxtraheerde veldnamen, die in de API-respons van het document worden teruggegeven. Ze is vooral nuttig voor integratiepartners en voor het koppelen van velden in exports en validatie.
{% endhint %}

## Overzicht

**PagoPA** is de QR-betalingsstandaard van de Italiaanse overheid. Elke factuur uitgegeven door een Italiaans PA-orgaan (gemeenten, universiteiten, gezondheidszorg, belastingautoriteiten) draagt een PagoPA QR-code. DocBits decodeert de payload en retourneert de vier verplichte betalingsvelden in de API-respons van het document.

### Functieoverzicht

PagoPA-payloads zijn compact en strikt gestructureerd: precies **zes door pipes gescheiden segmenten** op één regel (de twee prefixsegmenten `PAGOPA|002` gevolgd door vier gegevensvelden). Bedragen worden gecodeerd in **centen** (integer) en automatisch door de extractor geconverteerd naar euro-decimalen. De voorloopnullen van de `codice_avviso` (18-cijferig betalingsbericht) blijven bewaard — deze mag nooit als integer worden geparseerd, omdat het een identificatie met vaste breedte is.

***

### Detectie

- Magische prefix: `PAGOPA|002|`
- Precies **vier gegevensvelden** na de prefix `PAGOPA|002|`: `PAGOPA|002|<codice_avviso>|<fiscal_code_creditor>|<amount_cents>|<auth>`
- **Alleen EUR** — geen andere valuta is geldig volgens de specificatie

### Geëxtraheerde Velden

Alle velden gebruiken de prefix `pagopa_`:

| Veld | Beschrijving |
|------|--------------|
| `pagopa_codice_avviso` | 18-cijferig betalingsbericht — voorloopnullen bewaard (string) |
| `pagopa_fiscal_code_creditor` | 11-cijferige fiscale code van de crediteur (string) |
| `pagopa_amount_cents` | Bedrag in centen (integer) |
| `pagopa_amount` | Bedrag in euro (decimaal, afgeleid van `pagopa_amount_cents`) |
| `pagopa_auth` | Optionele auth-/versie-indicator van de payload |

### Voorbeeld API-respons

```json
{
  "pagopa_codice_avviso": "301234567890123456",
  "pagopa_fiscal_code_creditor": "80012345678",
  "pagopa_amount_cents": 12050,
  "pagopa_amount": 120.50
}
```

### Activeren

Er is geen standaardspecifieke configuratie nodig. Parsing wordt afgedekt door de algemene schakelaar **Barcode / QR-Code Extractie** van de module. Zie [Hoe Barcode / QR-Code Extractie in te schakelen](README.md#hoe-barcode--qr-code-extractie-in-te-schakelen) voor de stappen en het [overzicht van alle betalings-QR-codestandaarden](README.md#betalings-qr-code-standaarden).
